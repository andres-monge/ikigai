"""Original 114 BPM sampled score, speech ducking, and picture-synced Foley.

Requires macOS, Swift, NumPy and FFmpeg. The sampled instruments ship with macOS;
the YouTube reference soundtrack is not used in the film.
"""
from pathlib import Path
import json, math, subprocess, wave, re
import numpy as np

here=Path(__file__).resolve().parent
project=here.parents[1]
dest=project/'assets/audio/score'
timing=json.loads((project/'source/voice/timing.json').read_text())
duration=timing[-1]['window'][1]
sr=48000
bpm=114
beat=60/bpm
rng=np.random.default_rng(20261217)
events=[]

def note(instrument,at,pitch,length,velocity):
    if at<0 or at>=duration-1.6:return
    events.extend([dict(time=round(at,6),instrument=instrument,note=pitch,velocity=int(velocity),on=True),
                   dict(time=round(min(duration-.25,at+length),6),instrument=instrument,note=pitch,velocity=0,on=False)])

# D6/9, Bm9, Em9 and A13: a light, syncopated eight-bar cycle.
chords=[([54,59,64,69],38),([54,59,61,66],35),([55,59,62,66],40),([55,61,66,71],45)]
bars=math.ceil(duration/(beat*4))
for bar in range(bars):
    at=bar*4*beat
    pitches,root=chords[(bar//2)%4]
    # Give the first logo beat and the final thought breathing room.
    density=.7 if at<6.3 or at>timing[-1]['window'][0] else 1
    for off,strength in [(0,67),(1.5,53),(2.75,60),(3.5,47)]:
        if density<1 and off in (1.5,3.5):continue
        for finger,pitch in enumerate(pitches):
            note(0,at+off*beat+finger*.009,pitch,beat*(.48 if off else .9),strength+rng.integers(-4,5))
    for off,pitch,held,v in [(0,root,.67,82),(1.5,root+12,.35,64),(2,root+7,.56,73),(3.25,root+12,.33,63),(3.75,root+7,.18,51)]:
        note(1,at+off*beat,pitch,held*beat,v*density)
    for off,v in [(0,72),(2,66),(2.75,42)]:note(2,at+off*beat,36,.12,v*density)
    for off in (1,3):
        note(2,at+off*beat+.009,38,.12,50*density)
        note(2,at+off*beat+.014,37,.1,37*density)
    for eighth in range(8):
        swing=.019 if eighth%2 else 0
        note(2,at+eighth*.5*beat+swing,42,.065,(41 if eighth%2==0 else 28)*density+rng.integers(-3,4))
    if bar%2==1:
        note(2,at+3.5*beat,54,.12,23*density)
    # A short answering phrase every other bar; no competing continuous lead.
    if bar%4==0:
        for off,pitch,v in [(.5,74,55),(1.25,76,45),(2.5,69,50)]:note(3,at+off*beat,pitch,.48*beat,v)
    elif bar%4==2:
        for off,pitch,v in [(.5,71,48),(1.25,69,43),(2.5,66,49)]:note(3,at+off*beat,pitch,.6*beat,v)

# Resolve to D at the closing line rather than cutting a repeating groove.
for i,pitch in enumerate([50,57,62,64,69]):note(0,duration-2.0+i*.013,pitch,1.7,53)
events.sort(key=lambda e:(e['time'],e['on']))
score=here/'upbeat-notes.json'
score.write_text(json.dumps({'bpm':bpm,'duration':duration,'events':events},indent=2)+'\n')
raw=dest/'upbeat-raw.wav'
subprocess.run(['swift',str(here/'render-midi.swift'),str(score),str(raw)],check=True)

def float_audio(path,filters=None):
    cmd=['ffmpeg','-v','error','-i',str(path)]
    if filters:cmd+=['-af',filters]
    return np.frombuffer(subprocess.run(cmd+['-ac','2','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout,dtype='<f4').reshape(-1,2).copy()

def write(path,audio):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','2','-i','-',
                    '-c:a','pcm_s24le',str(path)],input=audio.astype('<f4').tobytes(),check=True)

music=float_audio(raw,'highpass=f=45,equalizer=f=1900:t=q:w=0.7:g=-2.5,loudnorm=I=-26:LRA=9:TP=-5')
samples=len(music)
t=np.arange(samples)/sr
envelope=np.ones(samples,np.float32)*.85
for entry in timing:
    # Keep one stable bed under each phrase; release into the reading pauses.
    a=entry['words'][0]['start']-.16;b=entry['words'][-1]['end']+.1
    dip=np.ones(samples,np.float32)*.85
    inside=(t>=a)&(t<=b);dip[inside]=.40
    attack=(t>a-.16)&(t<a);dip[attack]=.85-.45*(t[attack]-(a-.16))/.16
    release=(t>b)&(t<b+.45);dip[release]=.40+.45*(t[release]-b)/.45
    envelope=np.minimum(envelope,dip)
music*=envelope[:,None]
music*=np.minimum(1,t/.35)[:,None]
music*=np.minimum(1,np.maximum(0,(duration-t)/1.35))[:,None]
write(dest/'upbeat-music.wav',music)
raw.unlink()

foley=np.zeros((round(duration*sr),2),np.float32)
ledger=[]
def layer(at,sound,gain,pan,kind):
    start=round(at*sr);n=min(len(sound),len(foley)-start)
    if start<0 or n<=0:return
    theta=(pan+1)*math.pi/4
    foley[start:start+n,0]+=sound[:n]*gain*math.cos(theta)
    foley[start:start+n,1]+=sound[:n]*gain*math.sin(theta)
    ledger.append({'time':round(at,4),'kind':kind,'gain':gain})
def tap(at,gain=.052):
    x=np.arange(round(.07*sr))/sr
    noise=rng.standard_normal(len(x));noise=np.convolve(noise,np.ones(5)/5,'same')
    pitch=rng.uniform(520,790)
    s=(noise*.65+np.sin(2*np.pi*pitch*x)*.4)*np.exp(-x/.008)*(1-np.exp(-x/.0005))
    s+=.15*np.sin(2*np.pi*pitch*1.6*np.maximum(0,x-.018))*np.exp(-np.maximum(0,x-.018)/.004)*(x>.018)
    layer(at,s,gain,rng.uniform(-.13,.13),'keystroke')
def click(at):
    x=np.arange(round(.09*sr))/sr
    s=(np.sin(2*np.pi*720*x)+.45*np.sin(2*np.pi*1350*x))*np.exp(-x/.005)*(1-np.exp(-x/.0004))
    layer(at,s,.085,.12,'send click')
def arrive(at,kind='message arrival'):
    x=np.arange(round(.12*sr))/sr
    s=np.sin(2*np.pi*(380*x+22*.014*(1-np.exp(-x/.014))))*np.exp(-x/.024)*(1-np.exp(-x/.003))
    layer(at,s,.025,0,kind)
def swish(at):
    x=np.arange(round(.24*sr))/sr
    noise=rng.standard_normal(len(x));noise=np.convolve(noise,np.ones(21)/21,'same')
    s=noise*np.sin(np.pi*x/.24)**2
    layer(at,s,.022,0,'camera/card movement')

# Match scene-2's weighted character timing exactly, including its two bursts.
scene=next(e for e in timing if e['scene']==2)
scale=scene['duration']/10;start=scene['window'][0]
question='Could we use this beginner walkthrough?'
split=len(' '.join(question.split(' ')[:3]))+1
for letters,a,b in [(question[:split],4.19,5.25),(question[split:],5.57,7.15)]:
    weights=[1.32 if c==' ' else .78 if c in 'ilt.,' else 1.07 for c in letters]
    elapsed=0
    for c,w in zip(letters,weights):
        elapsed+=w
        if c!=' ':tap(start+(a+(b-a)*elapsed/sum(weights))*scale,rng.uniform(.035,.058))
tap(start+7.3*scale,.06) # pasted link
click(start+7.91*scale)
for e in timing:
    n=e['scene'];at=e['window'][0];s=e['duration']/e['baseDuration']
    if n==1:swish(at+1.05*s)
    if n==2:swish(at+3.24*s);arrive(at+8.1*s)
    if n==3:arrive(at+.92*s);swish(at+5.57*s);arrive(at+5.72*s,'learning card')
    if n==4:
        for v in (.8,4.2,9,13):arrive(at+v*s)
        swish(at+3.8*s)
    if n==5:
        for v in (.7,3.2):arrive(at+v*s)
        swish(at+5.2*s);arrive(at+5.9*s,'next project card')
    if n==7:swish(at+.06*s)
write(dest/'upbeat-foley.wav',foley)
(here/'upbeat-events.json').write_text(json.dumps({'bpm':bpm,'duration':duration,'foley':ledger},indent=2)+'\n')
print(f'Original upbeat music and {len(ledger)} synchronized Foley events rendered.')
