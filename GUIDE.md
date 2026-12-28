# How to make one "What If" Short

The user approved this exact style and voice on 28 December 2026, after rejecting two earlier ones. Match `what-if-the-moon-vanished.mp4`. Everything in `old/` was rejected: do not use it.

## Voice (do not change)
- `kit/say.py` as it is: Supertonic voice 8 at speed 1.08. It reads the whole script in ONE take. Never record line by line, slow it down, or add pauses or breaths: the user said that sounded like someone learning to read.
- Write the way a person talks: contractions, flowing sentences joined with "and", "so", "then", "like". One dry joke. 55 to 75 words, about 20 to 27 seconds. Start with "So what if..." or straight inside the action. End on a line that runs back into the start.
- Every fact checked against two good sources. If a claim is only roughly true, reword it until it is true.

## Look
- Main character: `guy()` in `kit/guy.py`, the stick figure in the teal hoodie and red shoes. His face, look, hands and tilt change on every line, his mouth moves with `talk(t)`, and he reacts to what happens. Never leave him standing still.
- 5 to 7 shots, each 1.5 to 4 seconds, each a different place, distance and camera move. If a shot runs over 4 seconds, add a push-in or a new event half way.
- Every shot has at least three depth layers, one light source with `glow()`, shading on round things, `vignette()`, and one clear event timed to a spoken word (`at('word')`), with a sound effect on that moment.
- Include one side character or prop gag as strong as the crying crab. Use `spring()` and `ease()` for movement: nothing moves at constant speed or just appears.
- New places, props, colours and gags every episode. Do not reuse the boat, the light switch, the crabs or the pole scene. Vary the time of day: not every video is at night.
- Captions sit at y 1560. Keep faces and key objects clear of them and between y 200 and 1450. No gore, real people, brands or known characters.

## Steps
1. Pick a topic that is not in EPISODES.md, with a surprising answer that is easy to show.
2. Copy `kit/` to a new folder outside the repository. Run `bash setup.sh`.
3. Write `script.txt`, run `python3 say.py`. The "heard" line must match the script. If a word is misheard, reword it.
4. Rewrite the shots in `episode.py`. The notes at its top say what to keep.
5. `python3 episode.py NAME voice.wav stills` and look at the sheet closely. Fix overlaps, cropped faces, wrong order, dull shots. Repeat until it looks as good as the Moon episode.
6. `python3 episode.py NAME voice.wav`, then make a contact sheet at 2 frames per second and look at all of it: right picture for every line, no empty or broken frames.
7. If it is clearly worse than the Moon episode and you cannot fix it, do not post it. Say so.
