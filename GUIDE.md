# How to make one "What If" Short

## Look and voice (the user's rules, set 28 December 2026)
- **Stick figures.** The main character is always the stick figure with the teal scarf, from `kit/stick.py`. Do not use `hero()` from `draw.py` or the orange-suit character. Give side characters a different scarf colour and hat.
- **It has to look good and appeal to all ages.** Hand-drawn wobbly lines (`rline`, `rcirc`, `rshape`), full-colour backgrounds with several layers, one clear focus per shot. Draw the stick figure big: s = 1.5 to 2 in most shots. Never a bare figure on an empty background.
- **Make it act.** Change its pose and face on nearly every line, and give it something to do with a prop. Add a small background gag in at least three shots.
- **The narrator is `am_michael`, chosen by the user, and he must sound like a person talking.** Use `voice.py` as it is: full-size model, a slightly different pace on every line, warm tone, small room. Set the pace by hand with `(text, speed)` where the meaning calls for it: slow down for the big fact (0.92), move quicker through a joke or a list (1.04). Vary the pauses in `gap` between 0.15 and 0.6 seconds, with the longest one before the biggest fact. Never use the int8 model or any distortion. Keep music and effects clearly under him.
- **Write for the ear, the way someone tells a friend a surprising fact.** Now and then use a natural opener ("Okay, so...", "Well,", "And the tides?"), a comma where he would pause, and a follow-up like "and I mean really dark". Not on every line. No slang. Full, natural sentences with contractions, 6 to 16 words each. One- and two-word fragments make the voice sound odd. Spell out numbers and abbreviations the way they are spoken. Aim for 60 to 70 words, because this voice is slower; the video may run to 32 seconds.

Format: one "what if" question, 24 to 32 seconds, 1080x1920, 30 fps, narrated, real science, funny visuals.

1. Pick a topic that is not in EPISODES.md. It must have a surprising, checkable answer and be easy to draw.
2. Check every number against at least two good sources. Cut anything you cannot confirm. Simplify, but never state something false.
3. Copy `kit/` to a new folder outside the repository. Run `bash setup.sh`.
4. Write `script.py`: 7 to 9 lines, about 60 to 70 words. Line 1 is the hook and starts inside the action. No greeting, no "did you know". The last line must run straight back into line 1 so the video loops.
5. `python3 voice.py`, then `python3 tl.py` for the timings.
6. Rewrite `scene.py` and the effects in `audio.py` for this topic. `scene.py` as supplied is the finished "Earth stops spinning" episode: use it as the pattern, not as content. `stick.py` has the characters: read the notes at the top for poses and faces. `draw.py` has shared parts: penguin, bear, globe, pills, text, captions. `examples/stick-look/demo.py` shows the current style. `examples/earth-fall/` is an older episode with the old character and old voice settings: use it only for ideas on pacing.
7. Every line needs its own picture. Do not reuse whole scenes from earlier episodes: new settings, props and gags each time, or the channel looks mass-produced.
8. `python3 scene.py stills a.jpg 0 1.5 3 ...` and look at the picture. Fix overlaps, cut-off text and anything unclear. Captions sit at y 1440; keep other text between y 200 and 1300.
9. `bash make.sh the-video-name`, then look at `sheet.jpg` from start to end.
10. Never show gore, real people, brands or known characters.
