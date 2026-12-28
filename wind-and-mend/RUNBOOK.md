# Wind & Mend weekly social autopilot

Every Sunday evening a scheduled task follows this runbook. Goal: keep @windandmend posting EVERY DAY (Chad, Dec 14: TikTok gets the most views, push more content) on TikTok, YouTube Shorts, Instagram Reels and Facebook Reels, using real gameplay from the **current** build, so the feed follows the game as it is built.

Owner: Chad Gilleland (Third Axis Customs LLC). Game: *Wind & Mend: Cozy Repairs*, Godot, iOS + Android, launch January 26, 2027 (confirmed by Chad Dec 27, 2026).

## Fixed facts

| Thing | Value |
|---|---|
| Game folder (owner's PC) | `C:\Users\chase\Documents\Wind and Mend\TinkerersBench` (device_bash: `$HOME/mnt/Wind and Mend/TinkerersBench`) |
| Marketing folder | `C:\Users\chase\Documents\Wind and Mend\marketing` |
| Media repo | `cgilleland76/third-axis-social-media`, folder `wind-and-mend/` (push to `main`) |
| Tools | `wind-and-mend/tools/record_job.gd`, `wind-and-mend/tools/make_clip.py`, brand image `wind-and-mend/brand/profile.png` (gear + screwdriver icon, Dec 7, 2026), profile bios `wind-and-mend/brand/profile-text.md` |
| Build snapshot + history | `wind-and-mend/state.json` |
| Content calendar | Third Axis marketing hub (since Dec 19, 2026): artifact slug `79803492-5d41-45ac-8ba6-fac959acb9c3`, https://claude.ai/artifact/G1CZcEqMqLZ4WHNtAT3Er6. `moments/wm-YYYY-MM-DD` (brand `windandmend`) + `posts/wm-YYYY-MM-DD-tiktok|-youtube|-instagram` (format in the scheduled task prompt). Never read or write the old calendar `f6043c8e-...`. Never write `approvals` or other brands. |
| Chrome | Only the browser with deviceId `8c708d7d-53fa-4c3c-88ce-e406f724984d`, whatever its display name (Chad confirmed on Dec 24, 2026 that this is his home Chrome; it replaces the old ID 2d43...57c4. The deviceId decides, names can swap). Never any other browser. |
| YouTube channel | Wind & Mend, id `UC4Adas1TJKbaZ719g9a81kw` (Google account windandmend@gmail.com). Never upload to `UCGU7jbscTJ1ynO4_YG1o66Q` (Chad's personal channel). |
| Instagram + Facebook | @windandmend and the Wind & Mend Facebook Page (page id `1416433548231321`, created Dec 19 2026), both owned by the Wind & Mend portfolio `business_id=1590833529737887` in Meta Business Suite. Ignore the empty 'Wind and Mend' portfolio (spelled out). |
| TikTok | @windandmend via TikTok Studio |
| Post slots (Central time) | Daily 7:30 PM (this supersedes the Tue/Thu/Sat slots in the scheduled task prompt), every network at the same time (Grok brief: 7-10 PM). Older posts kept their 6:30 PM / 10:30 AM times. |

## Guardrails (never break these)

- No purchases, paid boosts, promotions or ads. No changes to account, security, profile or privacy settings.
- Never edit or delete anything already published. Never reply to comments or DMs.
- Post only footage and art from the game build, captioned honestly (describe only what the clip shows; the only date claim is "out January 26, 2027" (never "spring 2027")). No fake reviews, giveaways or engagement bait that promises something.
- Never mention Pink Lily. Never touch Third Axis posts in the calendar (`brand` missing or `thirdaxis`).
- Never modify the game project files. Work on a scratch copy in the cloud container only.
- If any step hits a sign-in, password, 2-step code, CAPTCHA or a site permission prompt: stop that platform, finish the others, and tell Chad exactly what is needed.
- A post that needs Chad himself (filming a real clock, his face, his desk) is not faked: swap in a gameplay post and list the original idea under "needs you".

## Steps

### 1. Pre-flight
1. Read `RUNBOOK.md` and `tools/make_clip.py` from GitHub `main` (they win over the PC copies since Dec 24, 2026; get them with the github connector, do NOT git clone). Stage `state.json` and the recorders from `marketing\_automation` with device_stage_files. If the PC `state.json` has no `retention`, copy that key from the GitHub `state.json`; the PC copy wins for everything else. Save the GitHub `RUNBOOK.md` and `make_clip.py` over the PC copies so they match.
2. `device_list_dir` the game folder. If unreachable, tell Chad the PC/desktop app is off and stop.
3. Chrome: `tabs_context_mcp`; if asked to pick a browser, pick deviceId 8c708d7d-53fa-4c3c-88ce-e406f724984d (ignore the display name). If the extension is not connected, still do steps 2–4 and 7, then report.

### 2. Did the build change?
1. In device_bash, list `.gd .json .tscn .md .gdshader project.godot` files (skip `.godot/`) with size + mtime; read `const DEVICES` in `core/content.gd` and the README's Godot version.
2. Compare with `state.json.build` (or diff against the previous `_work/project.tgz` before overwriting it). Note: new live device (added to `DEVICES`), new variants, new or changed mechanics (`game/*.gd`, `core/*.gd`), shop/upgrades, art.
3. Build news drives content: anything new and visible gets a dev-log post in the next open slot.

### 3. Plan
1. Horizon: every Wind & Mend slot from tomorrow through **today + 14 days**.
2. For each slot, read the hub (`moments` with brand `windandmend`, then `posts` by moment + `when` date + key). Posted if postedAt set; scheduled if sched set; else draft. Keep posts already scheduled on all networks. Fill or replace drafts or missing ones. Read **every** Wind & Mend moment, not only `wm-` ones (Chad's own moments, like the tester call, use other ids). Never put two Wind & Mend posts on the same network at the same date and time, and never add a second post with the same video. If another moment already has a post on that network that day, leave that network out for the day. Never move, edit or delete posts from other moments.
3. Weekly mix (7 posts): 1 build news / dev log when there is news, 3 satisfying (screws, grime, polish, gears, it plays), 2 stories (find the fault, before/after, customer wish: like new / keep it old / outside only), 1 other (rare gilded look, collection book, question to viewers). One recording can feed 2 clips. Rotate devices and variants; avoid reusing a segment listed in `state.json.footage_used` from the last 6 weeks.

### 4. Record real gameplay
1. device_bash: `cd "$HOME/mnt/Wind and Mend" && tar czf marketing/_work/project.tgz --exclude='TinkerersBench/.godot' --exclude='TinkerersBench/.git' --exclude='TinkerersBench/android' --exclude='TinkerersBench/builds' --exclude='TinkerersBench/ai_art_trial' --exclude='TinkerersBench/store' --exclude='TinkerersBench/ios' --exclude='TinkerersBench/addons/GodotGooglePlayBilling/bin' TinkerersBench` (~170 MB; the full tree is >400 MB and too big to stage). In the scratch copy set `[editor_plugins] enabled=PackedStringArray()`.
2. `device_stage_files` that tgz, extract in the container.
3. Download the matching Godot Linux build from `https://github.com/godotengine/godot/releases/download/<ver>-stable/Godot_v<ver>-stable_linux.x86_64.zip` (version from README / `config/features`).
4. In the **container copy only**: set `window/size/window_width_override=720` and `window_height_override=1280` in `project.godot`; copy `tools/record_job.gd` to `tests/`; run `godot --headless --path . --import`.
4b. Recorders: `record_story.gd -- <item> <seed> <barn|kids_room|attic>` plays a job with a forced wear story. `record_book.gd -- <item> <seed>` plays a job then opens the collection book. `record_job.gd` plays one full-size job (sets tips_on=false, job=100). `record_guided.gd -- <seed>` records a brand-new player's first job with tip cards and hint glow.
5. Optional quick check: `godot --headless --fixed-fps 60 --path . --script res://tests/record_job.gd -- <item> <seed>` prints `REC done fixed=true finished=true`. Try seeds until faults look interesting (2–4 faults, mixed kinds).
6. Record in the background and poll every ~5 min (takes ~20–60 min; the container has 2 CPUs, run one at a time):
   `xvfb-run -a -s "-screen 0 1400x1500x24" godot --path . --rendering-driver opengl3 --fixed-fps 30 --write-movie job.avi --script res://tests/record_job.gd -- <item> <seed>`
7. Convert: `ffmpeg -i job.avi -c:v libx264 -crf 16 -pix_fmt yuv420p -c:a aac job.mp4`. Build contact sheets (1 frame / 3 s, then 1 / s around chosen moments) and **look at them** before choosing segments and writing captions.
8. If recording fails, cut from earlier recordings or the screenshots in the Wind and Mend folder; never post a broken clip.

### 5. Cut clips (Grok brief, Dec 14: 0-2 s hook zoomed on the worst damage with bold text via segment `crop`; real game sounds; payoff held 1-2 s; `endtext` 'Fixed.' / 'Ready again.' / 'What should I restore next?'; short captions; say it's from the game; rotate #restoration #oddlysatisfying #asmr #gadgetrepair #musicbox #beforeandafter #satisfying #fixit #windandmend)
**Opening rules (Dec 24, 2026; these win over the brief above).** Every post checked lost most viewers by 0:02-0:03, and 12 of 13 December clips were a nearly still picture for those 2 s. Still watching at 0:02 (small samples, 72-201 views each): Dec 12 43%, Dec 17 41%, Dec 20 52%, all still openings; Dec 23 61%, the only one that opened on movement.
- **0-2 s: something big moves in the middle of the screen, starting within 0.5 s.** A part lifting off, a screwdriver turning, grime coming off, hands spinning. Never open on the job just sitting on the bench, the ticket, or taps in the parts tray.
- Find the moment with `python3 tools/make_clip.py --find-hooks job.mp4`, then look at the frames. The best moment can come from the middle or end of the job; show it first, then tell the story.
- Use `crop` on the hook so the object fills the frame and the ticket, price, Shop button and tool bar are out of shot.
- Hook text: one line, 6 words or fewer, a question or a tension that the clip answers. It must be true of the clip.
- After the hook, change the picture at least every 1.5 s. Speed up or cut anything slower. Use `"text": ""` where no caption is needed.
- Length 10-16 s. End card 1.5 s at most.
- Do not add a zoom or shake just to pass the check.
- `make_clip.py` rejects a clip with a still opening (exit 2, no `-720.mp4`). Recut it with another window. If 3 recuts fail, record another job. Only for a post that must be a still image (a poll), set `"force_opening": "<reason>"` and name it in the summary to Chad.
- Clips made before Dec 24 that are not uploaded yet (`tiktok_pending`) must pass `--check` too; recut the ones that fail before uploading. Never edit or delete posts already scheduled.
- Every run, in the summary to Chad: % still watching at 0:02 for each TikTok since the last run (TikTok Studio > Analytics > the post > Retention rate), next to the Dec 12-20 still openings (41-52%). Record it in `state.json` `retention` {date: {views, pct_2s, pct_3s, hook}}. Repeat the kinds of hook that hold best.

1. Write a spec per post and run `python3 tools/make_clip.py spec.json` (needs ffmpeg + Pillow; makes `<out>.mp4` at 1080×1920 and `<out>-720.mp4` under 3.8 MB).
2. Captions: top banner, 1–2 short lines, plain ASCII. 10–16 s per clip. Keep game audio at real speed; sped-up parts are silent (add platform music).
3. Look at a frame from each clip before posting.
4. Save both files to the marketing folder (`device_commit_files`) and to the repo under `wind-and-mend/<week-start YYYY-MM-DD>/`.

### 6. Schedule (browser uploads only accept files staged under `/mnt/user-data/uploads`, ≤ 3.8 MB: stage the `-720.mp4` from the marketing folder first)

**YouTube Shorts** (any date)
1. Open `https://studio.youtube.com/channel/UC4Adas1TJKbaZ719g9a81kw/videos/upload?d=ud` (no `authuser`: in the home Chrome `authuser=1` is another account, checked Dec 24, 2026). If it says "you don't have permission", add `&authuser=0`, then 2, then 3, and use the one that shows the Wind & Mend channel. If the URL or avatar shows Chad's channel, switch account to Wind & Mend first (youtube.com avatar menu → Switch account).
2. `file_upload` to the dialog's hidden file-input. Title (≤ 100 chars, ends `#shorts`), description (caption + "Wind & Mend: Cozy Repairs. Take apart broken old gadgets, find the fault, fix them and make them shine. Out on iOS and Android January 26, 2027." + 5 hashtags), "No, it's not made for kids".
3. Next ×3 → expand **Schedule** → date picker → time listbox option (e.g. "6:30 PM"; timezone shows GMT-0600) → Schedule. Confirm the "Video scheduled" dialog.

**TikTok** (only posts within 10 days; record others in `tiktok_pending`)
1. `https://www.tiktok.com/tiktokstudio/upload` → `file_upload` to the hidden file-input.
2. Description: click inside the text box by coordinate, Ctrl+A, Delete, type caption, then each hashtag with a trailing space, then Escape. Verify with a zoom.
3. When to post → Schedule (Allow the saving dialog). Date picker, time picker (hour and minute columns; click visible numbers to scroll). Silent clips: Sounds → search "cozy lofi" → add a track → Save.
4. Wait until Checks > Content check lite says "No issues found" (about 10 min) before clicking Schedule. If a "Continue to post?" dialog appears, the check is still running: Cancel and wait. Confirming it mid-check silently dropped the post (Dec 3 run).
5. Scheduled TikToks DO show in `tiktokstudio/content` with the date and '(GMT-6) Chicago' (refresh once). Re-uploading a file TikTok already received returns status_code 0 but is silently dropped (Dec 15/17 old clips) - always upload a fresh file and confirm the row. Also capture the `tiktok/web/project/post/v1` response (hook window.fetch/XHR, persist to sessionStorage) and record the item_id in state.json `tiktok_scheduled` {date: item_id}; never schedule a date that already has a row. If 'Continue to post?' appears, Cancel and wait.

**Instagram + Facebook Reels** (Meta Business Suite, up to 75 days ahead; one Reel goes to both)
0. If this URL lands in the Third Axis portfolio or Wind & Mend is missing from the switcher, skip Meta and tell Chad; never post Wind & Mend from Third Axis.
1. `https://business.facebook.com/latest/reels_composer?asset_id=1416433548231321&business_id=1590833529737887`
1b. In the composer, make sure BOTH the Wind & Mend Facebook Page and @windandmend Instagram are selected as destinations.
2. Run this in the page first (stops the native file picker so the upload field stays):
   `if(!window.__claudePatched){const o=HTMLInputElement.prototype.click;HTMLInputElement.prototype.click=function(){if(this.type==='file'){if(!this.isConnected){this.style.display='none';document.body.appendChild(this);}return;}return o.call(this);};window.__claudePatched=true;}`
3. Click **Add Video**, `find` the file-input, `file_upload` the `-720.mp4`.
4. Click the caption textbox **by ref**, type caption, Escape; verify with JS (`[contenteditable=true]` innerText). If empty, go back and retype.
4b. Date textbox is dd/mm/yyyy, time is 24 h (click hour, type HH, Tab, MM); set both the Facebook and the Instagram row.
5. Next → Edit: silent clips get audio (search "cozy lofi", e.g. "Bookstore Vibes: Cozy Cafe Lofi Study Beats"); wait until the preview says "safe to publish". Next → Share → **Schedule** → date textbox `mm/dd/yyyy` + Enter → click the hour, type `hh`, Tab, `mm`, Tab, `A`/`P` → Schedule.
6. Confirm in Content → Scheduled (or Planner, Month view).

### 7. Record keeping
1. Hub: one `moments/wm-YYYY-MM-DD` per topic and one `posts/wm-YYYY-MM-DD-<network>` per network (sched "the network" once scheduled, info = links/item ids/files/pending). Read a doc's version first and pass if_version when it exists.
   - **Attach the video to every post you create (added Dec 27, 2026: 21 posts went up without one).** Upload the full-size `.mp4` from `/mnt/user-data/uploads` with the artifact `upload_asset` tool, write `assets/wm-YYYY-MM-DD` = {at, blob: <opaque_id>, moment, name, type: "video/mp4"}, and set `asset: "wm-YYYY-MM-DD"` on each post of that moment. A post without an asset shows as missing in the hub and can't be approved. Check every post you wrote has an asset before you finish.
2. Update `state.json`: `last_run`, `build`, append to `footage_used`, update `tiktok_pending`. Commit and push to `main` with a clear message.
3. Send Chad one short summary (push notification): posts scheduled this run (date · topic · networks), build changes noticed and how they were featured, anything that needs him.
