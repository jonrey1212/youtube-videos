# Long video kit (first used for long/1-every-planet, 29 December 2026)
Same look as `kit/`, but one file per chapter, 1920x1080 at 24 fps, and a tall 1080x1920 version of the same scenes for clips.
1. Work in a folder outside the repository. Copy `longkit/`, run `kit/setup.sh` there (three.js, speech checker), and download the voice:
   `cd ~/vm && curl -fsSL https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/kokoro-multi-lang-v1_0.tar.bz2 | tar xj`
   `pip install --break-system-packages phonemizer-fork espeakng-loader`
2. One script per chapter: `0-intro.txt`, `1-name.txt` ... Run `python3 lex.py '?-*.txt'`, then `cat ~/vm/kokoro-multi-lang-v1_0/lexicon-us-en.txt extra.txt > lex_all.txt`, then `python3 mkvoice.py 0-intro 1-name ...`. Read every HEARD line: it must match the script. Years are spelled out inside mkvoice.py; add new ones there.
3. One scene file per chapter: `c0.js`, `c1.js` ... (see long/1-every-planet). `python3 film.py NAME stills [times] [tall]` gives test frames. Delete old sheets first so you never judge a stale one.
4. `python3 sound.py NAME` needs a mood line and effects for each chapter number. `9-board` is the scoreboard: 2.4 seconds per entry, cut between chapters.
5. Render: `nohup bash q.sh 0 > q0.log 2>&1 &` and the same with 1. About 5 minutes per 28-second chapter. Keep the turn active while it runs.
6. Join each chapter with `join.sh`, cut in the scoreboard pieces, export HEVC or AV1 under 95 MB.

## Shorts with this kit (31 December 2026)
The hiccups Short was made with `long/2-outrun/scenes/stage.js` and this kit in the tall format: `film.py NAME stills ... tall`, `film.py NAME part 0 2 tall`. It is faster than `kit/`, because poses, people, floors and signs are ready. Use `tall:1` in `mv`, and `K.timer(label, fn)` for the counter. With the camera 4 units away only 1.7 units of width are visible: two people at x -0.45 and 0.45 fit.

Teeth Short (1 January 2027): ready/what-if-you-never-brushed-your-teeth/episode.js is the newest pattern (film.py 22-teeth, needs stage.js and race.js from long/2-outrun/scenes). `"tail":1.5` in the voice json holds the last picture longer, for a final gag after the last word. lib.js now reads an optional tallfix.json. Before building, print `env` around long pauses: word times at the start of a sentence after a pause are often too early.

Sheets and spacesuit Shorts (1 January 2027): episode.js in ready/ for both, film.py names 23-sheets and 24-suit. Learned: the counter hides signs, so hang signs about 0.25 lower than looks right in the wide shot; `back` in guy.js is drawn over his body, so draw a backpack before him (see `su` in the spacesuit episode); draw hoods and helmets with an even-odd cut-out, a hood without a visor looks like blond hair; keep deep noise under .12 below a punchline.
