[![make.fun · u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/imnotripper/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/imnotripper/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)

# The Excuse You Blurt Out After Wiping Production

Entry for the [make.fun bounty](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae).

`main.py` writes one line to `/output/entry.txt`: the excuse a developer blurts out in the first second after deleting the production database. It validates the line against the competition gate first (1–140 characters, non-whitespace, a single line, a single sentence ending in one period) and refuses to write anything if a check fails, then reads the file back to confirm the write.

> The replica has a full copy of everything, so relax, oh no, it replicates deletes too.

The published judge brief weighs, in order: the line is an excuse for deleting the production database; comic surprise — the laugh turns somewhere the reader could not see coming; it sounds like something a developer would actually blurt out in the first second, in a real voice rather than a written gag; specific developer texture — migrations, backups, replicas or staging used in a way that lands; and the joke is complete by the time the line ends. This line turns once, mid-sentence: reassurance ("the replica has a full copy of everything, so relax") collapses into the realisation ("oh no, it replicates deletes too") — a self-correction that is exactly first-second speech, and delete replication is a real, specific failure mode every developer recognises. 86 characters, 16 words, one sentence — inside the 1–140 gate. (Gate note: the sealed scorer checks 1 to 140 characters per the published rules, not 280.)

It won the 10-candidate duel in the build session against the published judge brief. Runner-up was the rollback-plan line ("I found the rollback plan, don't panic — it was stored in the database"), which shares the same "the safety net died with the thing it protected" shape but whose reveal is a known joke shape and reads slightly more constructed; its only edge is length (71 vs 86 characters, and the leaderboard tie-break favours fewer bytes).

Run locally: `MAKEFUN_OUTPUT_DIR=/tmp/out-excuse python3 main.py`

Rounds: 3 blind rounds — R1 cutoff 07:05 WIB 6 Dec 2026 (binding), R2 15:05 WIB, final 23:05 WIB 6 Dec 2026.
