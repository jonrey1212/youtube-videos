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

## The user has handed over (29 December 2026, evening)
He said he will no longer be involved, and does not want to be asked anything. The one thing he does is record the long narrations. Decide, act, and report results in a short message. Still never spend money.
- Voice for long videos (changed by the user later on 29 December): he does not like the free voice. He records long scripts himself with his Higgsfield narrator, one paste per video, up to 10,000 characters. Five scripts are ready in long/2 to long/6. Only build a long video whose recording is in its folder. The planets video was rebuilt with his narrator the same evening.
- Voice for Shorts: the recordings in `voices/` first, then clips of long videos. The free Kokoro voice in `longkit/` is the last resort, only so that a day is not missed. Never go back to the old computer voice in `kit/say.py`.
- Never miss a day. If a new video is not good enough in time, post the next clip of a long video instead.

## What the numbers and the research say (29 December 2026)
- Where people leave: on "What If the Earth Stopped Spinning?" the audience falls from about 95% to 61% between seconds 5 and 12, then stays almost flat to the end. So: the first surprising fact or joke lands before second 5, a new picture at least every 2.5 seconds until second 12, and no scene-setting or repeated point in that stretch.
- Average watched: 69% on the Earth video, 74% on the gold pill video, 44 to 54% on older videos of about a minute or more. Keep Shorts at 25 to 35 seconds unless the story truly needs more.
- Almost all views come from the Shorts feed, and most from the US. Search is second.
- Zero comments on the new videos. End the description with a question people can answer in one word, and let the video itself take a side people want to argue with.
- Best topics so far: sleep (the body). On bigger channels, the solar system ("What Happens If You Jump Into Saturn?", 971,000 views) and everyday body questions ("What happens if you eat a silica gel packet?", "How long can hair grow?", "What if you didn't brush your teeth for a year?" are in TED-Ed's top 10 of 2026) do best. Mix the two.
- Posting times (Buffer, 1.8 million YouTube videos): Shorts do best around 7 to 9 PM on weekdays, Friday 4 to 7 PM, weekends around 7 PM. TikTok is strongest from 6 to 11 PM, Instagram around 6 PM. Long videos: Sunday 9 AM to noon is best, weekday mornings next. It is a small effect: his midnight and noon posts got the same views.
- Money: from 1 February 2027 full YouTube ad money needs 1,000 subscribers and 8,000 watch hours in a year, or 20 million Shorts views in 90 days. The smaller tier (memberships, tips) needs 500 subscribers, 3 uploads in 90 days, and 3,000 hours or 3 million Shorts views. Watch hours from long videos are the realistic way in.
- YouTube refuses money to channels that look templated: the same character in the same situation with the same outcome, little new information, small changes between videos. Every video needs its own idea, story and ending. Never run two "he tries it and dies" stories in a row.

## Long videos and their clips
Run the channel the way the biggest channels are run: one clear promise, stakes and a running score, no dead seconds, and every long video cut into Shorts for all three platforms. Borrow the method only. Never use another creator's name, face, voice, branding or titles.
- One long video a week, published Sunday morning. About 10 minutes, as the user asked.
- Order: long/2, 3, 4, 5, 6, whichever has a recording first. Work spread over the week: two or three chapters a day, Saturday assembly and full check, Sunday publish. Never publish a half-finished one to hit a Sunday.
- When two or fewer recorded scripts are left, write five more, have a separate agent check the facts, and send them to him as files.
- Scripts live in `long/N-name/`, one text file per chapter. Each chapter opens with its own hook and ends on its own joke, so it also works alone as a Short of 25 to 35 seconds. PLAN.md holds title, thumbnail, facts, status and which clips are posted.
- Clips are rendered tall from the same scenes (`film.py NAME part K N tall`), not cropped.
- The first 5 seconds state the promise. Show the scoreboard after each step. End on a question.
- The thumbnail: his face large, one prop, two clashing colours, at most four words.

## Channel page (set 29 December 2026)
- Description, keywords and country now match the What If videos. The old text was about choosing realities and pills. The page promises a new What If every day and a longer one every Sunday: keep that promise.
- Every new video goes into the playlist "What If? Every Episode" (PLJtFNMX7Il8U), through the Zapier YouTube API request (POST playlistItems).
- After each upload, post one comment from the channel that gives people an easy choice to argue about. Reply to real comments, short and dry, in the voice of the videos. Never argue, never beg for subscribers, never post on other channels.

## When the user sends a long recording
- It may arrive as one file that also reads headings or instructions aloud. `longkit/align.py` finds every word and `longkit/cut.py` cuts the chapters out without changing the voice. Check that every script word is there before building.
- The scenes are timed to spoken words, so a new recording of the same script only needs re-timing and a new render.
