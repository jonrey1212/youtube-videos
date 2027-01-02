# How to make one "What If" Short

## READ FIRST: never look mass-produced (2 January 2027, overrides anything below that disagrees)
The user asked for this after reading about YouTube's "inauthentic content" rule. The rule is real (support.google.com/youtube/answer/1311392): no ad money for AI content made with generic templates, for the same character in the same situation with the same outcome, or for a channel that feels repetitive after several videos in a row. Reviewers look at the main theme, the newest and most viewed videos, titles, thumbnails, descriptions and the About page. AI itself is allowed. Our own weak spot: 12 of the first 19 Shorts scripts climb the same ladder ("Minute one. Hour one. Year one.").
1. Ladder scripts (time or depth steps) never run twice in a row among the evening Shorts. Ladders: 2-venus, 5-ant, hiccups, teeth, sheets, quiet room, no blink, sun off. Not ladders: 4-trex, spacesuit, black hole, never forget, billion, quicksand, giant cat.
2. New scripts: at most one ladder in six. Use other shapes: one scene in real time, an argument, a myth taken apart, a place tour, a phone call, a countdown, a trial, somebody else's point of view, one fact followed to its silly end. Not every title starts with "What If". Not every ending is a creature, an object that talks back or a loss. Length 15 to 45 seconds, as the story needs.
3. Look: the counter at the top is a choice, not a standard. Leave it out of at least every second new Short. Change shot rhythm, music key, tempo and mood per video: the beat in sound.py may not be the same as in the last three. Never copy a sound.py bed unchanged.
4. Every video needs one thing viewers did not know, with the source written down, and its own idea, story and ending.
5. Descriptions: not always "facts, then a question". Some are one line, some have no question. The first channel comment is different in form each time, and is skipped when there is nothing good to say.
6. Clips of one long video: never more than two in a row. Mix planets and animals.
7. Glitch check before anything goes out: view seconds 0 to 3 at full size, every 0.25 seconds; then the whole contact sheet; then every word by the speech checker, and compare word timing and pauses with the script. Something wrong in the first 3 seconds means it does not go out.
   Blurry, double or coloured outlines count as a glitch. The user saw them on 1 January 2027 ("as if I was drunk"). Causes, all fixed in kit/lib.js and longkit/lib.js that evening: glow spilling onto the characters, light reflections on the black lines, a picture drawn too small, and the "ghost" double-vision effect (removed). Never copy an older lib.js, never bring ghost back. Anything rendered before that evening has the fault: READY.md and PLAN.md say which files are rendered again.
8. Posting: not on all platforms in the same minute. Evening: Instagram about 6:10 PM, YouTube 6:30 to 8:30 PM, TikTok about 7:20 PM, with the minute changed every day. The evidence that scheduling tools cost reach is weak (one seller's study: about 8 to 11% fewer TikTok views on small accounts), so this is cheap insurance, not a cure.
9. The narrator is an AI voice. TikTok requires a label for realistic AI audio and says the label does not reduce distribution. Set isAiGenerated true in the Buffer metadata on TikTok and Instagram. Never hide or deny that AI is used, here or to a reviewer.
10. Quality before count: if two good videos a day are not there, post one.
11. Before applying for YouTube money, go through the newest 30 and the most viewed videos as a reviewer would. Any two that feel like the same video are a reason to wait.

On 28 December 2026 the user rejected three styles, then said this one is "literally exactly what I want": `what-if-you-stopped-sleeping.mp4`, made with `kit/`. Match it. `examples/what-if-you-sank-to-the-bottom-of-the-ocean/` is a second pattern, with outdoor and underwater sets and the current narrator. Everything in `old/`, and the Moon video, was rejected: do not use them.

## Voice: the narrator the user chose (28 December 2026)
The user found the old computer voice robotic, so he recorded this narrator himself (Higgsfield, Eleven v4). `voices/` holds one finished recording and its script for each coming video.
- Make the unused one whose topic is closest to the current winners in STATS.md; without a clear winner, go in number order. `voices/batch-2/` holds 12 more scripts, waiting for his recording. Topic and words are fixed, and the facts are checked.
- Copy its .txt to `script.txt`, then run `python3 say.py PATH/TO/voices/NAME.wav`. This only works out the timing. Never change the pitch or speed, clean it, cut words out of it, or copy the voice with another tool.
- When two or fewer unused recordings are left, tell the user, and give him about 7 new fact-checked scripts in one block to record the same way.
- If none are left, `python3 say.py` still makes the old computer voice. The user dislikes it, so do not post a video with it: tell him new recordings are needed.

## Script: this is what makes it work
- Second person, present tense, deadpan. "You feel amazing. It's four in the morning and you're deep cleaning the fridge."
- Short, plain sentences that sound spoken. 60 to 85 words, 22 to 33 seconds. Open with "What if you..." or "What if ..." in one line.
- It is a little story with a clear line, not a list of facts. Steps (day one, day two) are only one possible shape: see READ FIRST. One or two real, surprising facts sit inside it, checked against two good sources.
- Everyday, relatable detail beats big words. At least two jokes. The last line is a dry twist that changes what we just saw ("Because he's a coat.").
- No swearing, gore, sexual content, real people, brands or known characters. Nothing that encourages copying something dangerous.

## Look
- The flat cartoon character from `kit/guy.js` (teal hoodie, spiky hair) standing inside real 3D sets from `kit/lib.js`: lamps, windows, shadows, blurred background, moving camera. Use `drawGuy` for him and draw other characters the same outlined way (see the coat in `episode.js`).
- 5 to 8 shots, 2 to 5 seconds each, mixing wide, medium and tight close-up. Build at least four different sets for each topic, full of small props. Do not reuse the bedroom, fridge, sunrise kitchen or living room scenes: new places every episode, indoors and outdoors.
- Every set has one strong coloured key light with shadows, a dim opposite-coloured fill, something glowing in frame, and its own colour mood. The character must stay clearly visible: raise the exposure in `F(focus, blur, exposure)` if he is too dark.
- His pose, eyes, eyebrows and mouth change on every line, and he is always doing something with his hands or a prop. He gets visibly worse or stranger as the story goes on.
- A counter at the top (`HUD`) only where it adds a joke or stakes: see READ FIRST.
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

## Two Shorts a day, and following the winners (30 December 2026)
The user asked for more videos a day at the same quality, and for winners to be studied and followed.
- Noon: a finished clip of a long video. Evening: a new Short. Never two about the same subject on one day (the two Venus videos a week apart). Three a day only when at least 20 finished videos are in stock. Quality comes first: a weak extra video costs reach and, later, ad money.
- STATS.md is the memory. Every noon run updates it and compares videos at the same age (24 hours, 72 hours, 7 days).
- A winner is a video with at least three times the channel's median views at the same age on that platform, or more than 5,000 views. For every winner write down where the views came from, how many stayed past seconds 3, 5 and 12, likes and shares per view, the first line, the subject and how it ended. Compare it with a weak one before naming a reason, and say how sure the reason is.
- Following it means: same kind of subject and same kind of opening, with a new idea, place, story and ending. Next in line is an existing recording or clip that fits; otherwise a new script for the next batch. If a long video fits, move that one up. Never the same video again with small changes: YouTube refuses ad money for that.
- A loser is one below half the median after 72 hours. Two losers of one kind in a row: stop that kind for a month.
- Stock: when finished clips plus unused recordings fall under 10, tell the user in the first line of the evening message, and send him the scripts that are waiting.

## Zapier budget
The Zapier plan is a trial that ends on 11 January 2027. After that it is the free plan: 100 actions a month, one per call. Never upgrade.
- Whether a video is on YouTube: use Buffer list_posts for the YouTube channel. It also lists videos uploaded outside Buffer (via "network") with their YouTube links, at no cost. New ones can take some minutes to appear. Use the Zapier playlist read only when Buffer leaves doubt after a failed upload.
- From 11 January 2027 use Zapier only for: two Short uploads a day, the Sunday upload and thumbnail, and two reads every Monday (one video list with views, one analytics report). No Drive copies, no playlist adding, no channel comments. That is about 80 a month.
- If the month's actions run out: keep posting on TikTok and Instagram, and say in the first line that YouTube is stopped and why.

## Narration without the user (30 December 2026)
He connected Higgsfield, so every "waiting for his recording" above is out of date: hf/README.md says how to make the narration with his narrator and how to finish a video there. Same narrator, same settings, nothing else. The free Kokoro voice is retired.
- The network does not matter for videos made from `voices/1..7`: those recordings are in the repository.
- Finished: 12 Shorts narrations (voices/batch-2) and the whole of long/2-outrun. Long scripts 3 to 6 are recorded one at a time, when the one before is nearly built, so credits are not spent early.

## Long videos continue (30 December 2026)
The user confirmed that he wants long videos on this channel: one a week, next to two Shorts a day. A "Shorts only" change made that day was a mistake and has been undone. Do not drop long videos unless he says so himself.
- This repository and these channels are only for the What If videos. Nothing from his other businesses or projects belongs here.
- If PLAN.md or READY.md gives a Higgsfield link (cloudfront.net) for a finished video or clip, that is the public link for Buffer and Zapier. Use it instead of a raw GitHub link.

## Making Shorts faster (learned 30 December 2026)
Four Shorts were built in one evening. What saved time and kept the quality:
- Every folder in `examples/` holds a finished episode.js and sound.py. Read the newest one first: it shows eight sets in one video, other characters, animals and signs.
- If his black outlines look grey or glowing, the white of his face is overexposed. Darken only the sprite: `dim(.5,g)` (material colour), not the lights.
- The counter covers y 143 to 263 and the captions sit at y 1400. Put signs and faces between them, and nothing important behind either.
- `guy.js` now takes `hat`, `back`, `hairOff` and `pants`, enough to make other people out of him.
- Test pictures cost 2 to 3 seconds each: 12 to 18 chosen moments per round, always including the first and last second of each shot. Two or three rounds are enough. A full render takes 14 to 17 minutes: write the next episode meanwhile.
- `voices/` 2-venus and 4-trex are the last unused recordings there; after that use `voices/batch-2`.
