# How to make one "What If" Short

Format: one "what if" question, 24 to 30 seconds, 1080x1920, 30 fps, narrated, real science, funny visuals.

1. Pick a topic that is not in EPISODES.md. It must have a surprising, checkable answer and be easy to draw.
2. Check every number against at least two good sources. Cut anything you cannot confirm. Simplify, but never state something false.
3. Copy `kit/` to a new folder outside the repository. Run `bash setup.sh`.
4. Write `script.py`: 8 to 10 short lines, about 70 to 80 words. Line 1 is the hook and starts inside the action. No greeting, no "did you know". The last line must run straight back into line 1 so the video loops.
5. `python3 voice.py am_fenrir`, then `python3 tl.py` for the timings.
6. Rewrite `scene.py` and the effects in `audio.py` for this topic. `scene.py` as supplied is the finished "Earth stops spinning" episode: use it as the pattern, not as content. `draw.py` has the shared parts: hero (orange suit, teal scarf), penguin, bear, globe, walls, pills, text, captions. `examples/earth-fall/` is a second finished episode.
7. Every line needs its own picture. Do not reuse whole scenes from earlier episodes: new settings, props and gags each time, or the channel looks mass-produced.
8. `python3 scene.py stills a.jpg 0 1.5 3 ...` and look at the picture. Fix overlaps, cut-off text and anything unclear. Captions sit at y 1440; keep other text between y 200 and 1300.
9. `bash make.sh the-video-name`, then look at `sheet.jpg` from start to end.
10. Never show gore, real people, brands or known characters.
