"""Master the rendered mix and mux selectable captions without transcoding picture."""
from pathlib import Path
import argparse
import json
import re
import subprocess
from tempfile import TemporaryDirectory

def boxes(movie, start, end):
    """Yield the direct children of an ISO base media file box."""
    pos = start
    while pos + 8 <= end:
        movie.seek(pos)
        size = int.from_bytes(movie.read(4), "big")
        kind = movie.read(4)
        header = 8
        if size == 1:
            size = int.from_bytes(movie.read(8), "big")
            header = 16
        if size == 0:
            size = end - pos
        if size < header or pos + size > end:
            raise ValueError(f"Invalid MP4 box {kind!r} at byte {pos}")
        yield kind, pos + header, pos + size
        pos += size


def set_captions_off_by_default(path):
    # The MOV muxer enables the first track of each type, even with subtitle
    # disposition 0. Clear the track_enabled flag on the selectable text track.
    with path.open("r+b") as movie:
        top = {kind: (start, end) for kind, start, end in boxes(movie, 0, path.stat().st_size)}
        for kind, start, end in boxes(movie, *top[b"moov"]):
            if kind != b"trak":
                continue
            track = {k: (a, b) for k, a, b in boxes(movie, start, end)}
            media = {k: (a, b) for k, a, b in boxes(movie, *track[b"mdia"])}
            movie.seek(media[b"hdlr"][0] + 8)
            if movie.read(4) in (b"sbtl", b"text", b"subt"):
                offset = track[b"tkhd"][0] + 1
                movie.seek(offset)
                flags = int.from_bytes(movie.read(3), "big")
                movie.seek(offset)
                movie.write((flags & ~1).to_bytes(3, "big"))
                return
    raise ValueError("No selectable text track in the finished MP4")


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("render", type=Path)
parser.add_argument("destination", type=Path)
args = parser.parse_args()
captions = Path(__file__).resolve().parents[1] / "voice/captions.srt"
measure = subprocess.run(
    ["ffmpeg", "-hide_banner", "-nostats", "-i", str(args.render), "-vn",
     "-af", "loudnorm=I=-16:LRA=11:TP=-1.4:print_format=json", "-f", "null", "-"],
    check=True, capture_output=True, text=True,
)
stats = json.loads(re.search(r'\{\s*"input_i".*?\}', measure.stderr, re.S).group())
normalization = (
    "loudnorm=I=-16:LRA=11:TP=-1.6:"
    f"measured_I={stats['input_i']}:measured_LRA={stats['input_lra']}:"
    f"measured_TP={stats['input_tp']}:measured_thresh={stats['input_thresh']}:"
    f"offset={stats['target_offset']}:linear=true:print_format=json"
)
print(f"Two-pass master to −16 LUFS. Source {stats['input_i']} LUFS, {stats['input_tp']} dBTP.")
args.destination.parent.mkdir(parents=True, exist_ok=True)
with TemporaryDirectory(dir=args.destination.parent) as temp:
    master = Path(temp) / "master.mp4"
    subprocess.run([
        "ffmpeg", "-v", "error", "-i", str(args.render), "-i", str(captions),
        "-map", "0:v:0", "-map", "0:a:0", "-map", "1:s:0", "-c:v", "copy",
        "-af", normalization, "-c:a", "aac", "-b:a", "320k", "-ar", "48000",
        "-c:s", "mov_text", "-metadata:s:s:0", "language=eng",
        "-metadata:s:s:0", "handler_name=English", "-disposition:s:0", "0",
        "-metadata", "title=Nami | Chase your curiosity", "-movflags", "+faststart",
        str(master),
    ], check=True)
    set_captions_off_by_default(master)
    master.replace(args.destination)
