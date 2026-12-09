"""Compose and render the original Nami score at 90 BPM. Python 3, NumPy, FFmpeg."""
from pathlib import Path
import csv
import json
import math
import re
import subprocess
import wave
import numpy as np

HERE = Path(__file__).resolve().parent
DEST = HERE.parents[1] / "assets" / "audio" / "score"
SR = 48000
DURATION = 60
SAMPLES = SR * DURATION
BEAT = 60.0 / 90
TAU = 2 * math.pi
rng = np.random.default_rng(907)
tracks = {name: np.zeros((SAMPLES, 2), np.float32)
          for name in ("keys", "bass", "brushes", "foley")}
ledger = []


def timebase(duration):
    return np.arange(math.ceil(duration * SR)) / SR


def adsr(t, held, attack, decay, release):
    gate = -np.expm1(-t / attack)
    return gate * np.exp(-t / decay) * np.exp(-np.maximum(0, t - held) / release)


def soften(noise, samples):
    kernel = np.hanning(samples + 2)[1:-1]
    return np.convolve(noise, kernel / kernel.sum(), mode="same")


def layer(track, at, mono, gain, pan, name, pitch="", length=""):
    start = round(at * SR)
    count = min(len(mono), SAMPLES - start)
    if count <= 0:
        return
    theta = (1 + pan) * math.pi / 4
    tracks[track][start:start+count, 0] += gain * math.cos(theta) * mono[:count]
    tracks[track][start:start+count, 1] += gain * math.sin(theta) * mono[:count]
    ledger.append((round(at, 4), track, name, pitch, length, round(gain, 4), round(pan, 3)))


def keys(beat, pitch, length, velocity, pan, role):
    hz = 440 * 2 ** ((pitch - 69) / 12)
    held = length * BEAT
    t = timebase(held + 1.4)
    ph = TAU * hz * t
    # Bell partial on the attack, mellower reed while the key stays down.
    tine = (0.32 + velocity * 0.46) * np.exp(-t / .115) * np.sin(2.003 * ph)
    reed = np.sin(ph + tine) + .13 * np.sin(2.001 * ph + .2)
    reed += .075 * np.sin(3.013 * ph) * np.exp(-t / .67)
    reed += .077 * np.sin(.9987 * ph + .39)
    tremolo = 1.0 + .045 * np.sin(TAU * 3.08 * (t + beat * BEAT))
    contact = soften(rng.standard_normal(len(t)), 9) * np.exp(-t / .007) * .03
    sound = ((reed * tremolo) + contact) * adsr(t, held, .007, 2.8, .19)
    layer("keys", beat * BEAT, sound, velocity * .38, pan, role, pitch, length)


def bass(beat, pitch, length, intensity=.8):
    hz = 440 * 2 ** ((pitch - 69) / 12)
    held = length * BEAT
    t = timebase(held + .8)
    # A muted plucked bass, with a higher partial audible on laptop speakers.
    ph = TAU * hz * t + .13 * (1 - np.exp(-t / .025))
    sound = (.82 * np.sin(ph) + .28 * np.sin(2 * ph) * np.exp(-t / .53)
             + .095 * np.sin(3 * ph) * np.exp(-t / .29))
    sound *= adsr(t, held, .012, 2.2, .11)
    layer("bass", beat * BEAT, sound, intensity * .44, 0, "muted bass", pitch, length)


# Harmonic rhythm is written in quarter notes. The return section leaves longer
# chord decays and skips both the walking pickup and the percussion pattern.
# (start beat, held beats, chord, keys low to high, bass note, attack intensity)
changes = [
    (0, 3.0, "Dmaj9", (54, 61, 64, 69), 38, .82),
    (4, 3.2, "Gmaj9/D", (55, 59, 66, 69), 38, .77),
    (8, 2.4, "D6/F#", (57, 59, 62, 66), 42, .78),
    (12, 3.2, "Em9", (55, 59, 62, 66), 40, .88),
    (16, 2.1, "A13sus", (55, 59, 62, 66), 45, .73),
    (20, 2.75, "Dmaj9", (54, 61, 64, 69), 38, .82),
    (24, 1.8, "Bm9", (54, 57, 61, 62), 35, .76),
    (27, 3.1, "Gmaj9", (54, 57, 59, 62), 43, .95),
    (31, 2.5, "Em9", (55, 59, 62, 66), 40, .77),
    (34, 1.5, "Aadd9", (57, 59, 61, 64), 45, .76),
    (36, 3.2, "Dmaj9/F#", (57, 61, 62, 64), 42, .96),
    (40, 2.2, "G6/9", (55, 59, 62, 64), 43, .75),
    (45, 4.7, "Bm7(add11)", (54, 57, 62, 64), 35, .66),
    (52.5, 6.0, "Gmaj9", (54, 57, 59, 62), 43, .64),
    (60, 4.3, "Dmaj9/F#", (57, 61, 62, 64), 42, .65),
    (66, 2.3, "Asus2", (57, 59, 64), 45, .61),
    (69, 3.0, "Gmaj9", (54, 57, 59, 62), 43, .91),
    (73, 2.4, "Em9", (55, 59, 62, 66), 40, .77),
    (77, 2.8, "A13sus", (55, 59, 62, 66), 45, .76),
    (81, 5.2, "D6/9", (54, 59, 62, 64, 69), 38, .84),
]

for beat, held, name, pitches, bass_note, strength in changes:
    for finger, pitch in enumerate(pitches):
        velocity = strength * (.69 if finger == 0 else .59) * rng.uniform(.93, 1.04)
        offset = finger * rng.uniform(.012, .023)
        pan = (pitch - 61) * .024
        keys(beat + offset, pitch, held, velocity, pan, name)
    bass(beat, bass_note, held * .72, strength * (.72 if 43.5 < beat < 69 else 1))

# The opening fifth-to-root pickup recurs in inversion at the brief and returns
# in its original shape for the app proposal. Long gaps belong to the narration.
melody = [
    (0.12, 69, .66, .8), (.89, 74, 1.48, .85),
    (4.62, 71, .63, .63), (5.38, 69, 1.04, .56),
    (8.53, 66, .6, .59), (9.30, 69, 1.1, .61),
    (12.10, 71, 1.2, .72), (13.58, 69, .58, .54), (14.33, 66, 1.1, .59),
    (21.05, 69, 1.46, .62), (23.31, 66, .49, .49),
    (27.08, 74, 1.44, .75), (29.03, 71, 1.15, .55),
    (31.77, 69, .56, .57), (32.53, 66, 1.02, .54),
    (36.12, 69, .72, .68), (37.00, 74, 1.25, .71),
    (40.68, 71, .77, .54), (41.65, 69, 1.05, .49),
    (45.75, 66, 2.45, .52), (49.0, 64, 1.50, .41),
    (54.25, 62, 2.25, .48), (57.60, 66, 1.75, .40),
    (61.50, 64, 1.85, .46), (65.05, 61, 1.68, .43),
    (69.12, 69, .66, .81), (69.89, 74, 1.32, .81),
    (73.50, 71, .72, .59), (74.30, 69, 1.10, .58),
    (77.40, 66, .83, .55), (78.37, 64, 1.30, .56),
    (81.12, 69, .89, .64), (82.33, 66, 1.31, .55),
    (84.48, 62, 2.62, .53),
]
for beat, pitch, length, velocity in melody:
    keys(beat, pitch, length, velocity, .155, "opening figure and variations")

for beat, pitch, length in [
    (7.55, 45, .35), (11.54, 39, .32), (18.54, 40, .55),
    (23.52, 37, .31), (26.45, 42, .35), (30.55, 42, .30),
    (33.54, 44, .28), (35.50, 45, .27), (39.51, 42, .28),
    (72.50, 42, .38), (76.50, 44, .35), (80.40, 45, .39)
]:
    bass(beat, pitch, length, .40)


def pulse(beat, velocity):
    t = timebase(.25)
    phase = TAU * (65 * t + 38 * .036 * -np.expm1(-t / .036))
    sound = np.sin(phase) * np.exp(-t / .058) * -np.expm1(-t / .005)
    layer("brushes", beat * BEAT, sound, velocity * .34, -.045, "felt kick")


def brush(beat, velocity, side, ghost=False):
    t = timebase(.22 if not ghost else .12)
    noise = rng.standard_normal(len(t))
    noise = soften(noise, 11) - soften(noise, 39)
    texture = np.sin(TAU * 168 * t) * np.exp(-t / .036)
    env = -np.expm1(-t / .003) * np.exp(-t / (.028 if ghost else .054))
    sound = (1.3 * noise + .12 * texture) * env
    layer("brushes", beat * BEAT, sound, velocity * .39, side, "brush on skin")


def shaker(beat, velocity):
    t = timebase(.094)
    noise = rng.standard_normal(len(t))
    grains = (soften(noise, 4) - soften(noise, 9))
    env = -np.expm1(-t / .007) * np.exp(-t / .019)
    layer("brushes", beat * BEAT, grains * env, .18 * velocity,
          rng.uniform(.15, .33), "short seed shake")


for start in (8, 12, 16, 20, 24, 28, 32, 36, 40, 69, 73, 77):
    for offset, strength in ((0, .85), (2.51, .41)):
        at = start + offset
        if at <= 42.6:
            pulse(at, strength)
        elif start >= 69:
            pulse(at, strength * .76)
    for offset, strength in ((1.02, .72), (3.027, .55)):
        at = start + offset
        if at < 42.5 or 69 <= at < 80.5:
            brush(at, strength, -.22)
    for offset in (.53, 1.55, 2.55, 3.54):
        at = start + offset + rng.uniform(-.015,.014)
        if at < 42.5 or 69 <= at < 80.5:
            shaker(at, rng.uniform(.48, .74))
for beat in (11.79, 19.82, 26.77, 35.82, 72.79):
    brush(beat, .28, -.16, True)
pulse(27,.82)
pulse(81,.6)


def close_room(track, wet):
    # Signed, decorrelated early reflections with a short, dark diffuse tail.
    dry = tracks[track]
    reverb = np.zeros_like(dry)
    for delay, gain, swap in ((.021,.18,0),(.033,.13,1),(.051,.12,0),
                              (.078,.08,1),(.114,.077,0),(.159,.06,1),
                              (.201,.05,0),(.263,.036,1),(.324,.024,0),
                              (.403,.016,1),(.497,.008,0)):
        samples = round(delay * SR)
        for channel in (0,1):
            offset = samples + channel * 74
            reverb[offset:,channel] += dry[:-offset,channel ^ swap] * gain
    tracks[track] = dry + wet * reverb


close_room("keys", .43)
close_room("brushes", .22)


def keytap(at, velocity, pan):
    t = timebase(.074)
    shell = rng.uniform(430, 580)
    noise = rng.standard_normal(len(t))
    noise = soften(noise, 7) - soften(noise, 27)
    # Physical key bottom and lighter return, with an invariant short key travel.
    travel = np.maximum(0, t - .019)
    shock = (.40 * np.sin(TAU * shell * t) + .64 * noise) * np.exp(-t/.0085)
    lift = (t > .019) * .19 * np.sin(TAU * (shell * 1.68) * travel) * np.exp(-travel/.0058)
    sound = shock * -np.expm1(-t/.0008) + lift
    layer("foley", at, sound, velocity, pan, "composer key")


for at, velocity, pan in [
    (12.21,.68,-.10), (12.37,.35,-.18), (12.68,.56,.05), (12.97,.45,.12),
    (13.17,.54,-.12), (13.61,.62,-.09), (13.86,.42,.13), (14.13,.53,.04),
    (14.54,.42,-.13), (14.76,.46,.10), (15.08,.56,.06)
]:
    keytap(at, velocity, pan)

t = timebase(.11)
button = -.5*np.sin(TAU*305*t)*np.exp(-t/.014) + .26*np.sin(TAU*705*t)*np.exp(-t/.009)
button += soften(rng.standard_normal(len(t)), 7) * .22 * np.exp(-t/.004)
layer("foley", 16.0, button * -np.expm1(-t/.0008), .8, .07, "send button")


def write_pcm24(path, data):
    values = np.rint(np.clip(data, -1, 1 - 2**-23) * 2**23).astype("<i4")
    packed = values.view(np.uint8).reshape(-1,4)[:,:3].copy().tobytes()
    with wave.open(str(path), "wb") as file:
        file.setnchannels(2)
        file.setsampwidth(3)
        file.setframerate(SR)
        file.writeframes(packed)


def measure(path):
    report = subprocess.run(["ffmpeg","-hide_banner","-nostats","-i",str(path),
                             "-af","ebur128=peak=true","-f","null","-"],
                            capture_output=True, text=True, check=True).stderr
    summary = report.rsplit("Summary:", 1)[1]
    integrated = float(re.search(r"I:\s+(-?[\d.]+) LUFS",summary)[1])
    peak = float(re.search(r"Peak:\s+(-?[\d.]+) dBFS",summary)[1])
    return {"integrated_lufs": integrated, "true_peak_dbtp": peak}


def main():
    (DEST / "stems").mkdir(parents=True, exist_ok=True)
    master = sum(tracks[name] for name in ("keys","bass","brushes"))
    # Measure a known-safe audition gain, then apply ONE constant gain to all
    # music stems; stems sum back to music.wav at unity without a limiter.
    safety = .50 / float(np.max(np.abs(master)))
    mix_path = DEST / "music.wav"
    write_pcm24(mix_path, master * safety)
    adjust = safety * 10 ** ((-32.5 - measure(mix_path)["integrated_lufs"]) / 20)
    write_pcm24(mix_path, master * adjust)
    for name in ("keys","bass","brushes"):
        write_pcm24(DEST / "stems" / f"{name}.wav", tracks[name] * adjust)
    foley_scale = 10 ** (-27.0/20) / np.max(np.abs(tracks["foley"]))
    write_pcm24(DEST / "foley.wav", tracks["foley"] * foley_scale)
    with (HERE / "events.csv").open("w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["seconds","stem","gesture","midi_pitch","held_beats","gain_before_bus","pan"])
        writer.writerows(sorted(ledger))
    stats = {str(path.relative_to(DEST)): measure(path) for path in sorted(DEST.rglob("*.wav"))}
    (HERE/"levels.json").write_text(json.dumps(stats, indent=2)+"\n")
    print(json.dumps(stats, indent=2))


if __name__ == "__main__":
    main()
