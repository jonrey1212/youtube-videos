# How to make one "What If" Short

On 28 December 2026 the user rejected three styles, then said this one is "literally exactly what I want": `what-if-you-stopped-sleeping.mp4`, made with `kit/`. Match it. `examples/what-if-you-sank-to-the-bottom-of-the-ocean/` is a second pattern, with outdoor and underwater sets and the current narrator. Everything in `old/`, and the Moon video, was rejected: do not use them.

## Voice: the narrator the user chose (28 December 2026)
The user found the old computer voice robotic, so he recorded this narrator himself (Higgsfield, Eleven v4). `voices/` holds one finished recording and its script for each coming video.
- Make the first one, in number order, that is not in EPISODES.md or already posted. Its topic and words are fixed, and its facts were checked on 28 December 2026.
- Copy its .txt to `script.txt`, then run `python3 say.py PATH/TO/voices/NAME.wav`. This only works out the timing. Never change the pitch or speed, clean it, cut words out of it, or copy the voice with another tool.
- When two or fewer unused recordings are left, tell the user, and give him about 7 new fact-checked scripts in one block to record the same way.
- If none are left, `python3 say.py` still makes the old computer voice. The user dislikes it, so do not post a video with it: tell him new recordings are needed.

## Script: this is what makes it work
- Second person, present tense, deadpan. "You feel amazing. It's four in the morning and you're deep cleaning the fridge."
- Short, plain sentences that sound spoken. 60 to 85 words, 22 to 33 seconds. Open with "What if you..." or "What if ..." in one line.
- It is a little story that gets worse in clear steps (day one, day two / one minute, one hour / ten feet, a mile), not a list of facts. One or two real, surprising facts sit inside it, checked against two good sources.
- Everyday, relatable detail beats big words. At least two jokes. The last line is a dry twist that changes what we just saw ("Because he's a coat.").
- No swearing, gore, sexual content, real people, brands or known characters. Nothing that encourages copying something dangerous.

## Look
- The flat cartoon character from `kit/guy.js` (teal hoodie, spiky hair) standing inside real 3D sets from `kit/lib.js`: lamps, windows, shadows, blurred background, moving camera. Use `drawGuy` for him and draw other characters the same outlined way (see the coat in `episode.js`).
- 5 to 8 shots, 2 to 5 seconds each, mixing wide, medium and tight close-up. Build at least four different sets for each topic, full of small props. Do not reuse the bedroom, fridge, sunrise kitchen or living room scenes: new places every episode, indoors and outdoors.
- Every set has one strong coloured key light with shadows, a dim opposite-coloured fill, something glowing in frame, and its own colour mood. The character must stay clearly visible: raise the exposure in `F(focus, blur, exposure)` if he is too dark.
- His pose, eyes, eyebrows and mouth change on every line, and he is always doing something with his hands or a prop. He gets visibly worse or stranger as the story goes on.
- A counter at the top (`HUD`) that climbs with the story, turning red near the end.
- Captions, colours and fonts come from `lib.js`. Keep faces above y 1300 of 1920. Mark 1 key word per caption in `HOT`.
- Sound: soft beat, one effect for each action, tension drop before the last line, and a click or sting on the twist.

## Steps
1. Take the next recording from `voices/` (see Voice).
2. Copy `kit/` to a new folder outside the repository. Run `bash setup.sh`.
3. Copy the recording's .txt to `script.txt`, run `python3 say.py PATH/TO/voices/NAME.wav`. "heard" must match the script, apart from numbers written as digits.
4. Write the new sets and shots in `episode.js`. Keep `lib.js`, `guy.js`, `film.py` and `say.py`. Extend `guy.js` only by adding options.
5. `python3 film.py voice stills`, look at `voice_s.jpg` closely, fix, repeat. Expect three or more rounds. Check: is he visible, is each line shown, does each shot look different, is anything cropped, floating or covered?
6. Rewrite the effects in `sound.py`.
7. `nohup bash render.sh NAME > r.log 2>&1 &`, wait for DONE (about 10 minutes), then look at all of `sheet.jpg`.
8. Put it next to a contact sheet of `what-if-you-stopped-sleeping.mp4`. If it is clearly worse and you cannot fix it, do not post it. Say so.

## Motivational videos: only when the user asks
On 29 December 2026 the user asked for a motivational video, saw "What If This Is It?" (now in `old/`) and called it mid. He is making his own in Higgsfield.
- The daily video is always a regular educational "What If" one, as described above. Never make or post a motivational one unless he asks for it.
- When he does ask, model it on the video he made himself, if he was happy with it. If it isn't in this repository or on his channels, ask him for it first. Do not reuse the rejected draft.

## Long videos and their clips (the user asked for this on 29 December 2026)
He wants the channel run the way the biggest YouTube channels are run: one clear promise per video, stakes and a running score, no dead seconds, and every long video cut into Shorts for all three platforms. Borrow the method only. Never use another creator's name, face, voice, branding or titles.
What the numbers said on 29 December 2026: 7 subscribers. The educational "What If" videos get about 1,200 to 1,750 views each on YouTube and Instagram, against about 150 to 800 for most older posts. Nobody comments. The sleep video did best on TikTok (763 views, 78 likes).
- Order of work for each long video: title and thumbnail idea, script, recordings, build, publish, clips.
- Scripts live in `long/N-name/`, one text file per chapter. Each chapter opens with its own hook and ends on its own joke, so it also works as a Short of 25 to 40 seconds. PLAN.md holds title, thumbnail, facts and status.
- Only the user's narrator is used. He records each chapter as its own file. Never use the computer voice.
- Build each chapter once, then render it twice: 1920x1080 for the long video and 1080x1920 for the clip. `kit/lib.js` is fixed at 9:16, so add a landscape size option and frame each shot for both. Same quality bar as the Shorts.
- Render chapters over several daily runs and commit each finished one with a line in PLAN.md (under 40 MB per clip, under 95 MB for the long file).
- Make sure the first 5 seconds state the promise. Show the leaderboard after each planet or step.
- Publish the long video in place of that day's YouTube Short, then post one clip a day on all three platforms, best one first. Point the clip descriptions on YouTube to the long video.
- While one long video is being built, daily Shorts keep going from `voices/`. When its clips start, write the next long script and send it to the user in one message to record.
