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
"text": "" gives a segment with no banner.

OPENING CHECK (Dec 24, 2026): most viewers left in the first 2 s, and most clips were a still picture
for those 2 s. So a clip must show real movement in the middle of the screen in its first 2 s. If it
does not, this script stops with exit code 2 and does NOT write the -720 upload file.
  python3 make_clip.py --find-hooks job.mp4     lists the busiest 2 s windows to open on
  python3 make_clip.py --check clip.mp4         checks a finished clip
  "force_opening": "<reason>" in the spec       writes the upload file anyway and prints the reason

Also writes <out>-720.mp4 (720x1280, < 3.8 MB) for browser uploads.
Needs ffmpeg and Pillow. Captions: plain ASCII words (Poppins has no arrows).
"""
import json, os, subprocess, sys, glob
from PIL import Image, ImageChops, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920


def font_path():
    for p in ["/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf",
              *glob.glob("/usr/share/fonts/**/*Bold*.ttf", recursive=True)]:
        if os.path.exists(p):
            return p
    raise SystemExit("no bold font found")


FP = font_path()

# Opening check. Compared on small grey frames, 4 per second, middle of the screen only (below the
# banner and ticket, above the tools), so taps in the parts tray at the bottom do not count for much.
FPS, SW, SH, TOP, BOTTOM = 4, 270, 480, 86, 384
ACTIVE_PCT = 1.5      # a step counts as movement when this % of the area changed
OPEN_STEPS = 8        # 8 steps of 0.25 s = the first 2 s
NEED = 5              # Dec 23 clip (61% still watching at 0:02) had 6; the 12 others 0-2


def motion(path, seconds=None):
    """% of the middle area that changed in each 0.25 s step."""
    cmd = ["ffmpeg", "-v", "error", "-i", path] + (["-t", str(seconds)] if seconds else [])
    raw = subprocess.run(cmd + ["-an", "-vf", f"fps={FPS}:round=down,scale={SW}:{SH}:flags=area,format=gray",
                                "-f", "rawvideo", "-"], check=True, stdout=subprocess.PIPE).stdout
    n = SW * SH
    fr = [Image.frombytes("L", (SW, SH), raw[k:k + n]).crop((0, TOP, SW, BOTTOM)) for k in range(0, len(raw) - n + 1, n)]
    area = SW * (BOTTOM - TOP)
    return [100.0 * sum(ImageChops.difference(a, b).histogram()[19:]) / area for a, b in zip(fr, fr[1:])]


def check_opening(path):
    m = motion(path, 2.5)[:OPEN_STEPS]
    active = sum(x >= ACTIVE_PCT for x in m)
    return {"opening_ok": active >= NEED, "moving_steps": f"{active}/{OPEN_STEPS}", "needed": NEED,
            "change_pct": [round(x, 1) for x in m]}


def find_hooks(path, top=8):
    m = motion(path)
    cand = sorted(((sum(x >= ACTIVE_PCT for x in m[i:i + OPEN_STEPS]), sum(min(x, 20) for x in m[i:i + OPEN_STEPS]), i)
                   for i in range(max(0, len(m) - OPEN_STEPS + 1))), reverse=True)
    out = []
    for active, _, i in cand:
        if all(abs(i - j) >= OPEN_STEPS for _, j in out):
            out.append((active, i))
        if len(out) == top:
            break
    return [{"start": i / FPS, "end": (i + OPEN_STEPS) / FPS, "moving_steps": f"{a}/{OPEN_STEPS}"} for a, i in out]


def banner(txt, out):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if not txt.strip():
        im.save(out); return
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
    b = f"{tmp}/b{i}.png"; banner(s.get("text", ""), b); out = f"{tmp}/s{i}.mp4"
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
    s = "Solo dev. Out January 26, 2027."; size = 52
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
    opening = check_opening(out); forced = spec.get("force_opening")
    if not opening["opening_ok"] and not forced:
        if os.path.exists(small):
            os.remove(small)     # never leave an older upload file that looks approved
        print(json.dumps({"out": out, "REJECTED": "first 2 s are too still, no upload file written", **opening}))
        print("Open on a moving close-up. Try: make_clip.py --find-hooks " + spec["source"], file=sys.stderr)
        raise SystemExit(2)
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out]))
    vb = max(300, min(900, int(3.3e6 * 8 / dur / 1000) - 96))
    run(["ffmpeg", "-v", "error", "-y", "-i", out, "-vf", "scale=720:1280:flags=lanczos", "-c:v", "libx264", "-preset", "slow",
         "-b:v", f"{vb}k", "-maxrate", f"{int(vb*1.4)}k", "-bufsize", f"{vb*3}k", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", small])
    print(json.dumps({"out": out, "small": small, "seconds": round(dur, 1),
                      "small_bytes": os.path.getsize(small), **opening,
                      **({"forced": forced} if forced else {})}))


if __name__ == "__main__":
    if sys.argv[1] == "--find-hooks":
        print(json.dumps(find_hooks(sys.argv[2]), indent=1))
    elif sys.argv[1] == "--check":
        res = check_opening(sys.argv[2]); print(json.dumps(res)); sys.exit(0 if res["opening_ok"] else 2)
    else:
        main(sys.argv[1])
