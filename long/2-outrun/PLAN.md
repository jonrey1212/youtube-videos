# Can You Outrun Every Animal on Earth?
Status: RECORDED on 30 December 2026 (10:43, his narrator, every word checked). timing.json and chapters.json are here; hf/README.md says how to build. Chapters built: see the list below. Aim: publish Sunday 3 January 2027 if every chapter is good; otherwise Wednesday 6 January.
- Length: about 10 minutes, one recording of the whole script.txt.
- Thumbnail idea: his face mid-scream, a hippo in the air behind him, text 19 MPH.
- Running counter: Wins and losses after every race.
- Build it chapter by chapter with longkit/, one scene file per chapter, scoreboard or counter between them. New sets for every chapter. Spread the work over several runs and commit each finished chapter.
- Each chapter should also work as a Short. Pick the best 6 to 8.

## Sources for the description
- https://www.guinnessworldrecords.com/world-records/70393-fastest-snail-racing
- https://www.livescience.com/43559-black-mamba.html
- https://pmc.ncbi.nlm.nih.gov/articles/PMC5518979/
- https://www.colorado.edu/today/2003/04/01/can-elephants-really-run-yes-and-no-say-researchers
- https://peerj.com/articles/17675/
- https://tpwd.texas.gov/publications/nonpwdpubs/young_naturalist/animals/animal_speeds/
- https://nationalzoo.si.edu/animals/news/how-fast-ostrich-and-more-fun-facts
- https://www.nationalgeographic.com/animals/article/130612-cheetah-speed-hunting-big-cats-animal-science
- https://www.discovermagazine.com/fossils-show-pronghorn-speed-predates-the-american-cheetah-by-5-million-years-48644
- https://news.harvard.edu/gazette/story/2007/04/humans-hot-sweaty-natural-born-runners/
- https://en.wikipedia.org/wiki/Man_versus_Horse_Marathon
- https://en.wikipedia.org/wiki/Iditarod

## How the chapters are built (30 December 2026)
Set up a folder outside the repository: `longkit/lib.js guy.js kit2.js` plus everything in `scenes/`, three.js in node_modules (kit/setup.sh), and the chapter timings from `python3 hf/split.py long/2-outrun/timing.json long/2-outrun/chapters.json FOLDER`. One scene file per chapter, `cN.js` for chapter N. `python3 film.py NAME stills [times]` for test pictures, `bash render.sh NAME ...` for the silent MP4 (about 10 minutes each; never change its settings, chapters are joined without re-encoding). Then copy NAME.mp4 and NAME_info.json to `build/`, add NAME to `build/order.txt` (in chapter order), and add its effects to `build/sound.py`.
- `scenes/race.js` is shared: the win/loss counter (`score`), `raceSign`, and drawings of the dog, snail, chicken, hippo, cheetah, T. rex and ostrich. Use those drawings again in their own chapters so they match the intro.
- THE DOG IS IN EVERY CHAPTER, sitting or running next to him, and nobody mentions him. The last chapter depends on it ("He's been right next to you since the snail").
- He wears jeans (`pants:'#4a78b8'`) all the way through; the headband is only for the stadium.
- Counter: 1-0 after the snail, 2-0 after the sloth, 5-0 after the T. rex. The cat is a tie: neither number moves.
- `ph('...')` drops hyphens: "three-toed" is `threetoed`.
- New sets so far: stadium at dusk (intro), English village lane, pub and portrait room (snail), rainforest (sloth). Do not use them again, except the stadium for chapters 13 and 16.
- [x] 0-intro
- [x] 1-snail
- [ ] 2-sloth (scene and sound finished, render running at the end of the evening run)
- [ ] 3-chicken
- [ ] 4-mamba
- [ ] 5-trex
- [ ] 6-elephant
- [ ] 7-hippo
- [ ] 8-cat
- [ ] 9-bear
- [ ] 10-ostrich
- [ ] 11-cheetah
- [ ] 12-pronghorn
- [ ] 13-turn
- [ ] 14-antelope
- [ ] 15-hunters
- [ ] 16-answer
- [ ] 17-last
