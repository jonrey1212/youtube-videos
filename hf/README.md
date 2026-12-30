# Narration and finishing in Higgsfield (30 December 2026)
The user connected his full Higgsfield account and said to go. Narrations no longer need him.

**The narrator** is the preset voice "Ian": model `elevenlabs_v4`, voice_type `preset`, voice_id `472a562a-4c33-5114-8210-d6ffa1e4e2c5`, stability 0.5, similarity_boost 0.75. Same settings as his own recordings. Never another voice, never changed afterwards.

**Credits**: about 0.6 per 100 characters. A Short is about 3. Spend only on narration. At most 40 a week. Check `balance` first: under 100 credits, stop and tell the user. Never buy credits or upgrade. On a rate limit (6 at once), wait and send only the refused one again. Never send a job twice because an answer was slow: look at show_generations first.

**Where things run**: this workspace cannot open Higgsfield's file links (its network settings block them), and files must not be passed across as text. So: pictures are made here, sound is joined there, in `sandbox_exec`, which can read this public repository. Only timings (text) come back here. If `curl -I https://d8j0ntlcm91z4.cloudfront.net` works one day, download the recording here and use the normal kit instead: simpler.

## A Short
1. `voices/batch-2/N-name.json` already has word times and mouth movement, in the format the kit wants as `voice.json`, and `job` = the recording's job ID. `jobs_wait` with that ID gives its link. All 12 were checked word for word against the scripts.
2. Build the picture as GUIDE.md says, with that file copied to `voice.json` (skip say.py). Write sound.py for the episode; test it here with a silent voice.wav of the same length.
3. Join the picture halves without sound -> `silent.mp4` (h264, yuv420p, faststart, under 40 MB). Commit it with `voice_info.json`, `sound.py`, `episode.js` to `ready/NAME/` and push.
4. `media_upload` (filename NAME.mp4, video/mp4), then in sandbox_exec: `curl` hf/finish.sh from the raw link and run `bash finish.sh ready/NAME AUDIO_LINK 'UPLOAD_URL'`. It must print matching lengths, upload 200 and FINISHED. Then `media_confirm` (type video). The `url` from media_upload is the public link that Buffer and Zapier take.
5. Check the finished file there: `listen.py final.mp4 script.txt x.json` must still hear every word, and look at a few frames with image_paths. Put the contact sheet of the picture in the folder as sheet.jpg.
6. Add to READY.md: title | public link | description | tags | folder.

## Chapters of long/2-outrun as Shorts (and long videos, if the user ever wants them again)
For one chapter as a Short: split.py gives its word times here and its .wav in the sandbox; build it like any Short. finish.sh takes a link as sound, so for a chapter run its commands by hand with that .wav.
1. `long/N-name/timing.json` (whole recording) and `chapters.json` (cut times, which paragraphs belong together). `python3 hf/split.py timing.json chapters.json OUT` gives NAME.json per chapter for longkit's film.py.
2. Every finished chapter goes to `long/N-name/build/` as NAME.mp4 (silent, about 10 Mbit/s, same settings each time) + NAME_info.json, with one shared sound.py and order.txt. longkit/sound.py picks mood and effects by the first character of the name: change it to the full chapter name.
3. When all are there: `finish_long.sh`, same way as above. It prints the chapter times. Vertical clips: finish.sh, one folder each.

## A new recording
Put the script in the repository, make `{"requests":[...]}` in the sandbox (params: model, use_case voiceover, prompt, dialogue [{text, voice_type, voice_id}], stability, similarity_boost), send it with generate_audio_batch and `{"ref":"sandbox:~/yt/x.json#/requests"}`. Then `python3 listen.py AUDIO SCRIPT OUT.json` there: "bad" may only hold numbers written as digits. Anything else: listen to that spot again with a shorter cut before making it again. Print words and env, and write them here as in batch-2.
