"""Fit the edited demo to the six locally recorded voiceover takes.

Run once after editing the scenes, passing the recorder's directory. Raw audio
remains in that directory. Run against an unretimed project to revise timings.
"""
from pathlib import Path
import argparse
import json
import math
import re
import subprocess
import textwrap
import wave
import numpy as np

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('recordings',type=Path)
args=parser.parse_args()
project=Path(__file__).resolve().parents[2]
source=project/'source/voice'
dest=project/'assets/audio/narration'
ready=json.loads((args.recordings/'READY.json').read_text())
transcripts=json.loads((args.recordings/'transcription.json').read_text())
configs=[('scene-01',1,8,6.3),('scene-02',2,10,8.4),('scene-03',3,11,11.6),
         ('scene-04a',4,19,16.8),('scene-04b',5,12,10.5),('scene-07',7,6,12.6)]
sr=48000
bpm=114
beat=60/bpm
entries=[]
cursor=0

def pcm(path,data):
    with wave.open(str(path),'wb') as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(sr)
        f.writeframes(np.rint(np.clip(data,-1,1)*32767).astype('<i2').tobytes())

for key,n,base,minimum in configs:
    record=transcripts[key]
    if record['file']!=ready['takes'][key]['file']:
        raise ValueError(f'Transcribe the selected final take again: {key}')
    words=record['words']
    trim=max(0,words[0]['start']-.18)
    end=words[-1]['end']+.2
    audio=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',str(args.recordings/(key+'-processed.wav')),
        '-f','f32le','-ac','1','-ar',str(sr),'-'],capture_output=True,check=True).stdout,dtype=np.float32)
    audio=audio[round(trim*sr):min(round(end*sr),len(audio))].copy()
    # Short edge fades remove discontinuities without touching speech.
    fade=min(round(.008*sr),len(audio)//2)
    audio[:fade]*=np.linspace(0,1,fade);audio[-fade:]*=np.linspace(1,0,fade)
    takepath=dest/('human-'+key+'.wav')
    pcm(takepath,audio)
    duration=math.ceil(max(minimum,len(audio)/sr+.8)/beat)*beat
    duration=round(math.ceil(duration*30)/30,6)
    start=round(cursor+.24,6)
    for w in words:
        w['start']=round(start+w['start']-trim,3)
        w['end']=round(start+w['end']-trim,3)
        if w['word'].strip().lower()=='nami':w['word']=' Nami'
        if w['word'].strip().lower()=='adopted':w['word']=' adapted'
    text=''.join(w['word'] for w in words).strip()
    entries.append({'scene':n,'recording':key,'window':[round(cursor,6),round(cursor+duration,6)],
        'text':text,'voice':'founder recording','take':str(takepath.relative_to(project)),
        'takeStart':start,'takeEnd':round(start+len(audio)/sr,6),'trimStart':trim,'words':words,
        'baseDuration':base,'duration':duration})
    cursor+=duration

total=round(cursor,6)
mix=np.zeros(round(total*sr),np.float32)
for entry in entries:
    data=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',str(project/entry['take']),'-f','f32le','-'],capture_output=True,check=True).stdout,dtype=np.float32)
    offset=round(entry['takeStart']*sr)
    mix[offset:offset+len(data)]+=data
    path=project/f"compositions/scene-{entry['scene']}.html"
    s=path.read_text()
    old=entry['baseDuration'];new=entry['duration'];scale=new/old
    assert f'data-duration="{old}"' in s, 'Use an unretimed composition.'
    s=s.replace(f'data-duration="{old}"',f'data-duration="{new}"')
    s=re.sub(r'^\s*const set =.*?;\s*$',f'      const sceneScale = {scale:.9f};\n      const set = (selector, values, time=0) => tl.set(el(selector), values, time*sceneScale);',s,flags=re.M)
    s=re.sub(r'^\s*const move =.*?;\s*$',r'      const move = (selector, values, time) => tl.to(el(selector), {...values, duration: values.duration*sceneScale}, time*sceneScale);',s,flags=re.M)
    s=re.sub(r'tl.set\(\{\}, \{\}, '+str(old)+r'\)',f'tl.set({{}}, {{}}, {new})',s)
    if entry['scene']==7:
        final=next(w['start']-entry['window'][0] for w in entry['words'] if w['word'].strip().lower()=='find')
        s=s.replace('}, 3.0);',f'}}, {(final-.45)/scale:.5f});').replace('}, 3.5);',f'}}, {(final-.05)/scale:.5f});')
    path.write_text(s)

pcm(dest/'voice.wav',mix)
(source/'script.txt').write_text('\n\n'.join(e['text'] for e in entries)+'\n')
(source/'timing.json').write_text(json.dumps(entries,indent=2)+'\n')

def stamp(seconds):
    ms=round(seconds*1000);h,ms=divmod(ms,3600000);m,ms=divmod(ms,60000);s,ms=divmod(ms,1000)
    return f'{h:02}:{m:02}:{s:02},{ms:03}'
cues=[]
for entry in entries:
    group=[]
    for w in entry['words']:
        group.append(w)
        text=''.join(x['word'] for x in group).strip()
        if (len(text)>45 and w['word'].endswith(('.',',','?'))) or len(text)>67 or w is entry['words'][-1]:
            cues.append((group[0]['start'],group[-1]['end'],'\n'.join(textwrap.wrap(text,40))))
            group=[]
(source/'captions.srt').write_text('\n\n'.join(f'{i}\n{stamp(a)} --> {stamp(b)}\n{text}' for i,(a,b,text) in enumerate(cues,1))+'\n')

index=project/'index.html'
s=index.read_text()
s=re.sub(r'    <div id="scene-6"[^\n]*\n','',s)
for entry in entries:
    n=entry['scene'];start,end=entry['window'];duration=entry['duration']
    s=re.sub(r'(<div id="scene-'+str(n)+r'"[^>]*data-start=")[^"]+(" data-duration=")[^"]+',lambda m:m[1]+str(start)+m[2]+str(duration),s)
s=s.replace('data-duration="60"',f'data-duration="{total}"').replace('.set({}, {}, 60)',f'.set({{}}, {{}}, {total})')
s=re.sub(r' data-automation=\'.*?\'','',s)
s=s.replace('src="assets/audio/score/music.wav"','src="assets/audio/score/upbeat-music.wav"').replace('src="assets/audio/score/foley.wav"','src="assets/audio/score/upbeat-foley.wav"')
s=s.replace('data-volume="0.75"','data-volume="1"').replace('data-volume="0.88"','data-volume="1"')
index.write_text(s)
print(json.dumps({'duration':total,'scenes':[{k:e[k] for k in ('scene','window','takeStart','takeEnd','text')} for e in entries]},indent=2))
