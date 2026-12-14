#!/usr/bin/env python3
"""Cut captioned vertical clips for Wind & Mend from a gameplay recording.

usage: python3 make_clip.py spec.json
spec = {
  "source": "job.mp4",                 # recording (any size, portrait)
  "out": "2026-12-29-radio.mp4",       # full quality 1080x1920
  "profile": "profile.png",            # brand image for the end card
  "segments": [ {"start": 0, "end": 10.5, "speed": 1.25, "text": "Line one\\nLine two", "audio": true}, ... ],
  "endcard": true
}
Also writes <out>-720.mp4 (720x1280, < 3.8 MB) for browser uploads.
Needs ffmpeg and Pillow. Captions: plain ASCII words (Poppins has no arrows).
"""
import json, os, subprocess, sys, glob
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920


def font_path():
    for p in ["/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf",
              *glob.glob("/usr/share/fonts/**/*Bold*.ttf", recursive=True)]:
        if os.path.exists(p):
            return p
    raise SystemExit("no bold font found")


FP = font_path()


def banner(txt, out):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    lines = txt.split("\n"); size = 70
    while max(d.textlength(l, font=ImageFont.truetype(FP, size)) for l in lines) > 900:
        size -= 2
    F = ImageFont.truetype(FP, size); lh = int(size * 1.25); h = lh * len(lines) + 44; y = 60
    d.rounded_rectangle((50, y, W - 50, y + h), 30, fill=(22, 16, 10, 215))
    for j, l in enumerate(lines):
        w = d.textlength(l, font=F); d.text(((W - w) / 2, y + 18 + j * lh), l, font=F, fill=(255, 236, 200))
    im.save(out)


def run(cmd):
    subprocess.run(cmd, check=True)


def seg(src, i, s, tmp):
    b = f"{tmp}/b{i}.png"; banner(s["text"], b); out = f"{tmp}/s{i}.mp4"
    st, en, sp = s["start"], s["end"], s.get("speed", 1.0)
    a = (f"[0:a]atrim={st}:{en},asetpts=PTS-STARTPTS,atempo={sp},volume=1.6[a]" if s.get("audio", True) and sp <= 2.0
         else f"anullsrc=r=48000:cl=stereo,atrim=0:{(en - st) / sp}[a]")
    cr = s.get("crop")
    cf = f"crop={cr[2]}:{cr[3]}:{cr[0]}:{cr[1]}," if cr else ""
    fc = (f"[0:v]trim={st}:{en},setpts=(PTS-STARTPTS)/{sp},fps=30,{cf}scale={W}:{H}:flags=lanczos,format=rgba[v0];"
          f"[v0][1:v]overlay=0:0,format=yuv420p,setsar=1[v];" + a)
    run(["ffmpeg", "-v", "error", "-y", "-i", src, "-i", b, "-filter_complex", fc, "-map", "[v]", "-map", "[a]",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "160k", out])
    return out


def endcard(profile, tmp, secs=2, top=None):
    img = f"{tmp}/end.png"
    p = Image.open(profile).convert("RGB")
    bg = p.resize((W, H)).filter(ImageFilter.GaussianBlur(40))
    bg.paste(p.resize((760, 760)), (160, 420))
    d = ImageDraw.Draw(bg, "RGBA"); F = ImageFont.truetype(FP, 78); F2 = ImageFont.truetype(FP, 52)
    d.rounded_rectangle((60, 1230, W - 60, 1460), 28, fill=(22, 16, 10, 215))
    for j, l in enumerate(["Wind & Mend", "Cozy Repairs"]):
        w = d.textlength(l, font=F); d.text(((W - w) / 2, 1250 + j * 98), l, font=F, fill=(255, 236, 200))
    s = "Solo dev. Coming spring 2027."; size = 52
    while d.textlength(s, font=ImageFont.truetype(FP, size)) > 900:
        size -= 2
    F2 = ImageFont.truetype(FP, size); w = d.textlength(s, font=F2)
    d.rounded_rectangle(((W - w) / 2 - 24, 1500, (W + w) / 2 + 24, 1500 + size + 40), 22, fill=(22, 16, 10, 215))
    d.text(((W - w) / 2, 1516), s, font=F2, fill=(255, 236, 200))
    if top:
        Ft = ImageFont.truetype(FP, 96)
        words = top.split(); lines = [""]
        for wd in words:
            t = (lines[-1] + " " + wd).strip()
            if d.textlength(t, font=Ft) > 880 and lines[-1]: lines.append(wd)
            else: lines[-1] = t
        lh = 118; y0 = 170; w = max(d.textlength(l, font=Ft) for l in lines)
        d.rounded_rectangle(((W - w) / 2 - 40, y0, (W + w) / 2 + 40, y0 + 40 + lh * len(lines)), 30, fill=(22, 16, 10, 225))
        for j, l in enumerate(lines):
            lw = d.textlength(l, font=Ft); d.text(((W - lw) / 2, y0 + 18 + j * lh), l, font=Ft, fill=(255, 236, 200))
    bg.save(img)
    out = f"{tmp}/end.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-i", img, "-f", "lavfi", "-i",
         "anullsrc=r=48000:cl=stereo", "-t", str(secs), "-vf", "format=yuv420p,setsar=1", "-c:v", "libx264",
         "-preset", "veryfast", "-crf", "19", "-c:a", "aac", "-ar", "48000", "-ac", "2", out])
    return out


def main(spec_path):
    spec = json.load(open(spec_path))
    tmp = os.path.splitext(spec["out"])[0] + "_tmp"; os.makedirs(tmp, exist_ok=True)
    parts = [seg(spec["source"], i, s, tmp) for i, s in enumerate(spec["segments"])]
    if spec.get("endcard", True):
        parts.append(endcard(spec["profile"], tmp, spec.get("endcard_seconds", 2), spec.get("endtext")))
    lst = f"{tmp}/list.txt"; open(lst, "w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in parts))
    out = spec["out"]
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c:v", "libx264", "-preset", "veryfast",
         "-crf", "19", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out])
    small = os.path.splitext(out)[0] + "-720.mp4"
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out]))
    vb = max(300, min(900, int(3.3e6 * 8 / dur / 1000) - 96))
    run(["ffmpeg", "-v", "error", "-y", "-i", out, "-vf", "scale=720:1280:flags=lanczos", "-c:v", "libx264", "-preset", "slow",
         "-b:v", f"{vb}k", "-maxrate", f"{int(vb*1.4)}k", "-bufsize", f"{vb*3}k", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", small])
    print(json.dumps({"out": out, "small": small, "seconds": round(dur, 1),
                      "small_bytes": os.path.getsize(small)}))


if __name__ == "__main__":
    main(sys.argv[1])
