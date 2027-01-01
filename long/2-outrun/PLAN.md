# Can You Outrun Every Animal on Earth?
Status: READY TO PUBLISH on Sunday 3 January 2027, morning. Joined and checked on 1 January 2027: every word heard in the finished file, the whole contact sheet looked at, sound -17.5 dB, peak -1.3 dB, 10:55, 1920x1080.

## READY TO PUBLISH
- File (277 MB, HEVC, full quality): https://d2ol7oe51mr4n9.cloudfront.net/user_3JKKG8B5Xowpl3QIkOqsdiTvj9i/f4f8a10a-eedc-40b6-b949-46de42cd741f.mp4
- Smaller copy of the same file (116 MB, a little softer), only if the big one is refused or times out: https://d2ol7oe51mr4n9.cloudfront.net/user_3JKKG8B5Xowpl3QIkOqsdiTvj9i/41461c24-d4dc-4f3b-86ec-b861402f5a5b.mp4
- Thumbnail: https://raw.githubusercontent.com/jonrey1212/youtube-videos/uploads/long/2-outrun/thumbnail.jpg
- Title: Can You Outrun Every Animal on Earth?
- Tags: what if, can you outrun, animals, animal facts, fastest animals, speed, running, hippo, cheetah, t rex, pronghorn, persistence hunting, science, funny, animation
- After publishing: playlist PLJtFNMX7Il8U, one comment ("You lost to a couch. Which loss hurt the most: hippo, cat or ostrich?"), put the YouTube link into the clip descriptions below.
- Description (everything between the lines):
---
You, in jeans, against every animal on Earth, from a garden snail to the fastest thing in North America. You win a few. You lose to a couch. And there is one race almost nothing can beat you at.

Which loss hurt the most: the hippo, the cat or the ostrich?

0:00 The rules
0:32 Race 1: the snail
1:05 Race 2: the sloth
1:32 Race 3: the chicken
1:52 Race 4: the black mamba
2:25 Race 5: T. rex
3:10 Race 6: the elephant
3:51 Race 7: the hippo
4:18 Race 8: the house cat
4:56 Race 9: the bear
5:37 Race 10: the ostrich
6:06 Race 11: the cheetah
6:42 Race 12: the pronghorn
7:27 The wrong race
7:54 The long one
8:57 People against horses
9:53 The answer
10:07 One last racer

Animal speeds are estimates and sources disagree, above all on T. rex, the chicken and the house cat. If you ever meet a real bear, listen to the park rangers, not to a cartoon.

Sources:
https://www.guinnessworldrecords.com/world-records/70393-fastest-snail-racing
https://www.livescience.com/43559-black-mamba.html
https://pmc.ncbi.nlm.nih.gov/articles/PMC5518979/
https://www.colorado.edu/today/2003/04/01/can-elephants-really-run-yes-and-no-say-researchers
https://peerj.com/articles/17675/
https://tpwd.texas.gov/publications/nonpwdpubs/young_naturalist/animals/animal_speeds/
https://nationalzoo.si.edu/animals/news/how-fast-ostrich-and-more-fun-facts
https://www.nationalgeographic.com/animals/article/130612-cheetah-speed-hunting-big-cats-animal-science
https://www.discovermagazine.com/fossils-show-pronghorn-speed-predates-the-american-cheetah-by-5-million-years-48644
https://news.harvard.edu/gazette/story/2007/04/humans-hot-sweaty-natural-born-runners/
https://en.wikipedia.org/wiki/Man_versus_Horse_Marathon
https://en.wikipedia.org/wiki/Iditarod
---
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
- Counter so far: 5-1 elephant, 5-2 hippo, 5-2 cat (tie), 6-2 bear, 6-3 ostrich, 6-4 cheetah, 6-5 pronghorn. Chapters 13 to 16 stay at 6-5. In chapter 17 the dog adds three losses (sprint, marathon, everything), so the final score is 6-8 and "You lost" is true.
- `scenes/stage.js` (31 December) holds the poses `me`, `run`, `walk`, the dog (`mkdog`, then `.go`), hats for other people, floors, signs, cars, trees, confetti. Import it instead of race.js. `scenes/beasts.js` holds the earlier animals with moving legs (sloth, mamba, hippo, cat, ostrich, cheetah, T. rex), `scenes/stadium.js` the intro stadium. Chapter 17 loads the four `dog_*.jpg` pictures (frames of chapters 1, 3, 5 and 9): copy them next to the scenes. Read c9.js or c12.js first as a pattern. `rex.js` is the T. rex with moving legs.
- Sets used, do not use again: stadium at dusk (intro; may come back in 13 and 16), village lane, pub, portrait room, rainforest, farm, savanna at noon, campfire, racecourse, garden shed, coast road at sunset, volcano jungle, cinema, lab, mall, trophy room, plain under a snow mountain, debate stage, pink river, couch shop, video room, clouds, cat flat, insurance desk, hallway, podium arena, desk, suburban street, autumn forest, ski slope, lake, ranger station, red dunes, two-legged podium, airport gate, runway, vet, night drag strip, car showroom, phone shop, green storm plain, sagebrush country, private school, detective board, ice age, museum, press conference, photo studio, boxing ring, city park, toy shelf, white salt pan, control room, giant arm, award gala, red horror wood, cave wall, Welsh town, pub window in the rain, trophy shelf, newsstand, photo finish print, desert road, arctic, map table, cork board, evening meadow.
- Pitfalls: a wide side view shows the end of a flat sky, so use the cylinder sky of c8.js when the camera turns more than about 25 degrees. `ph('words',n)` finds the n-th match: look at the printed cut times, they must rise. Every shot must set `visible` for everything it uses, because the picture is rendered in two halves.
- Sound of chapters 3 to 12 was tested with the narration on 31 December: levels match, every word is heard. `python3 finish_long.sh long/2-outrun LINK '' 'names'` in the sandbox does that test for a few chapters. The recording's job is `job` in timing.json.
- ALL 18 CHAPTERS ARE BUILT (31 December, evening). 10 min 55 s together. Chapters 13 to 17 were mixed with the narration in the sandbox: every word is heard, levels match the rest.
- Done on 1 January: joined, checked, uploaded. Higgsfield's upload refuses files of 557 MB (error 413); 277 MB went through. Make a big file smaller with `libx265 -preset fast -crf 21 -tag:v hvc1` in sandbox_exec with size xl (about 10 minutes). The upload also wants the header `If-None-Match: *`. thumbnail.jpg is ready (scenes/c50.js, `python3 shot.py 50-thumb 2.03`; needs a small 50-thumb.json).
- Clips: `film.py NAME part 0 2 tall`. Look at `tall` stills first: openings with two animals side by side are cropped. Fix them in the scene with `K.TALL` (see c7.js), which leaves the wide picture alone. Silent clips go to clips/NAME_silent.mp4; in the sandbox run finish_long.sh for that one chapter and put its NAME_mix.wav on the silent clip.
- Clips: see the list at the end. Not 11-cheetah: half its shots are cropped in the tall format and it ends on a teaser ("about to matter"). Do not post one before the long video is public.
- [x] 0-intro
- [x] 1-snail
- [x] 2-sloth
- [x] 3-chicken
- [x] 4-mamba
- [x] 5-trex
- [x] 6-elephant
- [x] 7-hippo
- [x] 8-cat
- [x] 9-bear
- [x] 10-ostrich
- [x] 11-cheetah
- [x] 12-pronghorn
- [x] 13-turn
- [x] 14-antelope
- [x] 15-hunters
- [x] 16-answer
- [x] 17-last

## Clips, in posting order. Post only after the long video is public, with its title and link in the YouTube description. Tick when posted on all three.
Title | link | description. Tags for all: what if, can you outrun, animals, animal facts, speed, science, funny, animation, plus the animal.
- [ ] 7-hippo | Can You Outrun a Hippo? | https://d2ol7oe51mr4n9.cloudfront.net/user_3JKKG8B5Xowpl3QIkOqsdiTvj9i/8802c841-fbd0-4891-81e1-f3ebbcc4ab35.mp4 | He's shaped like a couch and he spends all day in the water. Then scientists went through the videos, and at top speed all four of his feet leave the ground. Would you race him?
- [ ] 8-cat | Can You Outrun Your Own Cat? | https://d2ol7oe51mr4n9.cloudfront.net/user_3JKKG8B5Xowpl3QIkOqsdiTvj9i/8dbcb6e3-5ee4-40b7-ad0b-656097f3a511.mp4 | He can supposedly run faster than any human who ever lived, and he chooses to lie on your keyboard. You line up next to him. He goes back to sleep. Who won?
- [ ] 9-bear | Can You Outrun a Bear? | https://d2ol7oe51mr4n9.cloudfront.net/user_3JKKG8B5Xowpl3QIkOqsdiTvj9i/4cd47314-fff0-4f16-a95c-4846393f5293.mp4 | People will tell you to run downhill. Every park ranger will tell you something else. This is the only race you win by standing still. What would you say to him?
- [ ] 5-trex | Could You Outrun a T. Rex? | https://d2ol7oe51mr4n9.cloudfront.net/user_3JKKG8B5Xowpl3QIkOqsdiTvj9i/0ed8fdf3-4548-4577-a81f-1bbefdbc05df.mp4 | Scientists built computer models of his legs and found a problem. He can't really run without breaking something. So he power walks. Would you have made it?
- [ ] 10-ostrich | Can You Outrun an Ostrich? | https://d2ol7oe51mr4n9.cloudfront.net/user_3JKKG8B5Xowpl3QIkOqsdiTvj9i/a443606f-abc5-4a20-8abe-d9ec559eeb75.mp4 | More than forty miles an hour on two legs, and one step covers ten feet. She has no idea why she's racing you. Would you still line up?
- [ ] 4-mamba | Can You Outrun a Black Mamba? | https://d2ol7oe51mr4n9.cloudfront.net/user_3JKKG8B5Xowpl3QIkOqsdiTvj9i/c6cdb5f1-1829-4801-9028-6fae841494a8.mp4 | People say it can outrun a horse. It can't. You're even a little faster, which helps exactly nobody who ever met one. How far would you keep running?
- [ ] 2-sloth | Can You Outrun a Sloth? | https://d2ol7oe51mr4n9.cloudfront.net/user_3JKKG8B5Xowpl3QIkOqsdiTvj9i/603d3618-81f6-47d9-844e-ab0139330acd.mp4 | He's so slow that algae grows on his fur. Once a week he risks his life to go to the bathroom, and nobody knows why. Would you climb down?
- [ ] 3-chicken | Can You Outrun a Chicken? | https://d2ol7oe51mr4n9.cloudfront.net/user_3JKKG8B5Xowpl3QIkOqsdiTvj9i/d1ffb836-9ffe-432a-96ee-7aa44ef641ca.mp4 | Don't laugh. For the first three seconds, you are losing to dinner. Were you scared?

Clips of 14-antelope (63 s, weak first line on its own) and 17-last (gives away the ending of the long video) were left out on purpose. Tall framing is set per shot in scenes/tallfix.json: [from, to, sideways shift, zoom out]; clips.sh renders, hf/clip.sh finishes.
