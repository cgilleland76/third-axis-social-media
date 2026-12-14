# Wind & Mend weekly social autopilot

Every Sunday evening a scheduled task follows this runbook. Goal: keep @windandmend posting EVERY DAY (Chad, Dec 14: TikTok gets the most views, push more content) on TikTok, YouTube Shorts and Instagram Reels, using real gameplay from the **current** build, so the feed follows the game as it is built.

Owner: Chad Gilleland (Third Axis Customs LLC). Game: *Wind & Mend: Cozy Repairs*, Godot, iOS + Android, launch spring 2027.

## Fixed facts

| Thing | Value |
|---|---|
| Game folder (owner's PC) | `C:\Users\chase\Documents\Wind and Mend\TinkerersBench` (device_bash: `$HOME/mnt/Wind and Mend/TinkerersBench`) |
| Marketing folder | `C:\Users\chase\Documents\Wind and Mend\marketing` |
| Media repo | `cgilleland76/third-axis-social-media`, folder `wind-and-mend/` (push to `main`) |
| Tools | `wind-and-mend/tools/record_job.gd`, `wind-and-mend/tools/make_clip.py`, brand image `wind-and-mend/brand/profile.png` (gear + screwdriver icon, Dec 7, 2026), profile bios `wind-and-mend/brand/profile-text.md` |
| Build snapshot + history | `wind-and-mend/state.json` |
| Content calendar | artifact slug `f6043c8e-7ba4-4c95-baa8-20520a719d16`, collection `posts`, doc id `wm-YYYY-MM-DD`, `brand: "windandmend"` |
| Chrome | Only the browser with deviceId `2d437c45-754c-4527-9894-00f150d157c4`, whatever its display name (names swapped on Dec 5, 2026; Chad confirmed the deviceId decides). Never any other browser. |
| YouTube channel | Wind & Mend, id `UC4Adas1TJKbaZ719g9a81kw` (Google account windandmend@gmail.com). Never upload to `UCGU7jbscTJ1ynO4_YG1o66Q` (Chad's personal channel). |
| Instagram | @windandmend via Meta Business Suite, `asset_id=1413448431861014`, `business_id=1590833529737887` |
| TikTok | @windandmend via TikTok Studio |
| Post slots (Central time) | Daily 7:30 PM, every network at the same time (Grok brief: 7-10 PM). Older posts kept their 6:30 PM / 10:30 AM times. |

## Guardrails (never break these)

- No purchases, paid boosts, promotions or ads. No changes to account, security, profile or privacy settings.
- Never edit or delete anything already published. Never reply to comments or DMs.
- Post only footage and art from the game build, captioned honestly (describe only what the clip shows; the only date claim is "coming spring 2027"). No fake reviews, giveaways or engagement bait that promises something.
- Never mention Pink Lily. Never touch Third Axis posts in the calendar (`brand` missing or `thirdaxis`).
- Never modify the game project files. Work on a scratch copy in the cloud container only.
- If any step hits a sign-in, password, 2-step code, CAPTCHA or a site permission prompt: stop that platform, finish the others, and tell Chad exactly what is needed.
- A post that needs Chad himself (filming a real clock, his face, his desk) is not faked: swap in a gameplay post and list the original idea under "needs you".

## Steps

### 1. Pre-flight
1. Clone the repo, read this file and `state.json`.
2. `device_list_dir` the game folder. If unreachable, tell Chad the PC/desktop app is off and stop.
3. Chrome: `tabs_context_mcp`; if asked to pick a browser, pick deviceId 2d437c45-754c-4527-9894-00f150d157c4 (ignore the display name). If the extension is not connected, still do steps 2–4 and 7, then report.

### 2. Did the build change?
1. In device_bash, list `.gd .json .tscn .md .gdshader project.godot` files (skip `.godot/`) with size + mtime; read `const DEVICES` in `core/content.gd` and the README's Godot version.
2. Compare with `state.json.build` (or diff against the previous `_work/project.tgz` before overwriting it). Note: new live device (added to `DEVICES`), new variants, new or changed mechanics (`game/*.gd`, `core/*.gd`), shop/upgrades, art.
3. Build news drives content: anything new and visible gets a dev-log post in the next open slot.

### 3. Plan
1. Horizon: every Wind & Mend slot from tomorrow through **today + 14 days**.
2. For each slot, read the calendar doc (`db_list posts`, filter `brand == windandmend`). Keep posts already `scheduled` on all three networks. Fill or replace posts that are `needs details`/`draft` or missing.
3. Weekly mix (7 posts): 1 build news / dev log when there is news, 3 satisfying (screws, grime, polish, gears, it plays), 2 stories (find the fault, before/after, customer wish: like new / keep it old / outside only), 1 other (rare gilded look, collection book, question to viewers). One recording can feed 2 clips. Rotate devices and variants; avoid reusing a segment listed in `state.json.footage_used` from the last 6 weeks.

### 4. Record real gameplay
1. device_bash: `cd "$HOME/mnt/Wind and Mend" && mkdir -p marketing/_work && tar czf marketing/_work/project.tgz --exclude='.godot' TinkerersBench` (overwrite each week; deletes are not allowed).
2. `device_stage_files` that tgz, extract in the container.
3. Download the matching Godot Linux build from `https://github.com/godotengine/godot/releases/download/<ver>-stable/Godot_v<ver>-stable_linux.x86_64.zip` (version from README / `config/features`).
4. In the **container copy only**: set `window/size/window_width_override=720` and `window_height_override=1280` in `project.godot`; copy `tools/record_job.gd` to `tests/`; run `godot --headless --path . --import`.
4b. Recorders: `record_book.gd -- <item> <seed>` plays a job then opens the collection book. `record_job.gd` plays one full-size job (sets tips_on=false, job=100). `record_guided.gd -- <seed>` records a brand-new player's first job with tip cards and hint glow.
5. Optional quick check: `godot --headless --fixed-fps 60 --path . --script res://tests/record_job.gd -- <item> <seed>` prints `REC done fixed=true finished=true`. Try seeds until faults look interesting (2–4 faults, mixed kinds).
6. Record in the background and poll every ~5 min (takes ~20–60 min; the container has 2 CPUs, run one at a time):
   `xvfb-run -a -s "-screen 0 1400x1500x24" godot --path . --rendering-driver opengl3 --fixed-fps 30 --write-movie job.avi --script res://tests/record_job.gd -- <item> <seed>`
7. Convert: `ffmpeg -i job.avi -c:v libx264 -crf 16 -pix_fmt yuv420p -c:a aac job.mp4`. Build contact sheets (1 frame / 3 s, then 1 / s around chosen moments) and **look at them** before choosing segments and writing captions.
8. If recording fails, cut from earlier recordings or the screenshots in the Wind and Mend folder; never post a broken clip.

### 5. Cut clips (Grok brief, Dec 14: 12-22 s ideal; 0-2 s hook zoomed on the worst damage with bold text via segment `crop`; real game sounds; payoff held 1-2 s; `endtext` 'Fixed.' / 'Ready again.' / 'What should I restore next?'; short captions; say it's from the game; rotate #restoration #oddlysatisfying #asmr #gadgetrepair #musicbox #beforeandafter #satisfying #fixit #windandmend)
1. Write a spec per post and run `python3 tools/make_clip.py spec.json` (needs ffmpeg + Pillow; makes `<out>.mp4` at 1080×1920 and `<out>-720.mp4` under 3.8 MB).
2. Captions: top banner, 1–2 short lines, plain ASCII. 12–40 s per clip. Keep game audio at real speed; sped-up parts are silent (add platform music).
3. Look at a frame from each clip before posting.
4. Save both files to the marketing folder (`device_commit_files`) and to the repo under `wind-and-mend/<week-start YYYY-MM-DD>/`.

### 6. Schedule (browser uploads only accept files staged under `/mnt/user-data/uploads`, ≤ 3.8 MB: stage the `-720.mp4` from the marketing folder first)

**YouTube Shorts** (any date)
1. Open `https://studio.youtube.com/channel/UC4Adas1TJKbaZ719g9a81kw/videos/upload?d=ud&authuser=1`. If the URL or avatar shows Chad's channel, switch account to Wind & Mend first (youtube.com avatar menu → Switch account).
2. `file_upload` to the dialog's hidden file-input. Title (≤ 100 chars, ends `#shorts`), description (caption + "Wind & Mend: Cozy Repairs. Take apart broken old gadgets, find the fault, fix them and make them shine. Coming to iOS and Android in spring 2027." + 5 hashtags), "No, it's not made for kids".
3. Next ×3 → expand **Schedule** → date picker → time listbox option (e.g. "6:30 PM"; timezone shows GMT-0600) → Schedule. Confirm the "Video scheduled" dialog.

**TikTok** (only posts within 10 days; record others in `tiktok_pending`)
1. `https://www.tiktok.com/tiktokstudio/upload` → `file_upload` to the hidden file-input.
2. Description: click inside the text box by coordinate, Ctrl+A, Delete, type caption, then each hashtag with a trailing space, then Escape. Verify with a zoom.
3. When to post → Schedule (Allow the saving dialog). Date picker, time picker (hour and minute columns; click visible numbers to scroll). Silent clips: Sounds → search "cozy lofi" → add a track → Save.
4. Wait until Checks > Content check lite says "No issues found" (about 10 min) before clicking Schedule. If a "Continue to post?" dialog appears, the check is still running: Cancel and wait. Confirming it mid-check silently dropped the post (Dec 3 run).
5. Scheduled TikToks DO show in `tiktokstudio/content` with the date and '(GMT-6) Chicago' (refresh once). Re-uploading a file TikTok already received returns status_code 0 but is silently dropped (Dec 15/17 old clips) - always upload a fresh file and confirm the row. Also capture the `tiktok/web/project/post/v1` response (hook window.fetch/XHR, persist to sessionStorage) and record the item_id in state.json `tiktok_scheduled` {date: item_id}; never schedule a date that already has a row. If 'Continue to post?' appears, Cancel and wait.

**Instagram Reels** (Meta Business Suite, up to 75 days ahead)
0. Dec 13: this URL redirected to the Third Axis portfolio and Wind & Mend was missing from the switcher. If so, skip Instagram and tell Chad; never post Wind & Mend from Third Axis.
1. `https://business.facebook.com/latest/reels_composer?asset_id=1413448431861014&business_id=1590833529737887`
2. Run this in the page first (stops the native file picker so the upload field stays):
   `if(!window.__claudePatched){const o=HTMLInputElement.prototype.click;HTMLInputElement.prototype.click=function(){if(this.type==='file'){if(!this.isConnected){this.style.display='none';document.body.appendChild(this);}return;}return o.call(this);};window.__claudePatched=true;}`
3. Click **Add Video**, `find` the file-input, `file_upload` the `-720.mp4`.
4. Click the caption textbox **by ref**, type caption, Escape; verify with JS (`[contenteditable=true]` innerText). If empty, go back and retype.
5. Next → Edit: silent clips get audio (search "cozy lofi", e.g. "Bookstore Vibes: Cozy Cafe Lofi Study Beats"); wait until the preview says "safe to publish". Next → Share → **Schedule** → date textbox `mm/dd/yyyy` + Enter → click the hour, type `hh`, Tab, `mm`, Tab, `A`/`P` → Schedule.
6. Confirm in Content → Scheduled (or Planner, Month view).

### 7. Record keeping
1. Calendar: for each post `db_get` then `db_write update` with `ifVersion`: `topic`, `caption`, `status` (`scheduled` when all three are set, else `draft`), `via: "native"`, `notes` (which networks are scheduled, what is pending, file paths).
2. Update `state.json`: `last_run`, `build`, append to `footage_used`, update `tiktok_pending`. Commit and push to `main` with a clear message.
3. Send Chad one short summary (push notification): posts scheduled this run (date · topic · networks), build changes noticed and how they were featured, anything that needs him.
