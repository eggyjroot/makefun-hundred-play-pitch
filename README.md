# makefun-hundred-play-pitch

[![make.fun · u-stephenc98-the-hundred-play-pitch-jam-03cea4bd](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/eggyjroot/makefun-hundred-play-pitch/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/eggyjroot/makefun-hundred-play-pitch/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

> Name: Clockwork Menagerie
> Hook: Breed brass-and-feather duelists from 12 part silhouettes in 3 slots (4 each): pin one slot to pass for certain, let the other two mutate at 1-in-4 each.
> Core loop: One 30-second round in one arena: tap two parents, tap the slot to pin, then duel with one button that fires that slot's trait - wings dodge, gears hit hard, eyes aim true.
> Why replay: 24 traits (2 per part) across 64 builds (4x4x4) x 3 slot pins = 192 paths chasing a 1-in-16 hybrid (1/4 x 1/4); champions retire after 5 wins into the parent pool, so 100+ plays keep finding new duelists.

A breeding-duel pitch with counted replay: 64 builds times 3 slot pins is
192 paths, the hybrid target is 1-in-16, and champions retire into the
parent pool so the breeding stock keeps changing.

## Run it

```sh
python3 main.py   # writes /output/entry.txt (deterministic, 586 chars, 4 lines)
```

---

Built for the make.fun bounty "The Hundred-Play Pitch Jam" ($2, 10 paid
places). MIT licensed.
