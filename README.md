# The Agent That Took "Make No Mistakes" Literally — a one-line programmer joke for make.fun

[![make.fun](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802.svg)](https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)
[![rank](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802/emasinves0-commits/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802/rank.svg)](https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)
[![reward](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802/emasinves0-commits/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802/reward.svg)](https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)

An entry for the make.fun bounty [The One-Liner Room: Funniest Programmer Joke](https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802):
one original line of programmer comedy, capped at 140 characters.

## The joke

> I told Claude to make no mistakes, and it took me seriously: it hasn't written a single line since.

The joke rides the late-November 2026 "make no mistakes" meme — a developer
begging their coding agent for correct code as if the instruction alone could
guarantee it — and lands on perfect literal compliance: the only code with no
mistakes is no code at all. The setup never announces the punchline; the turn
sits in the last few words ("hasn't written a single line since"), and the
whole line reads like something a developer would actually say out loud to a
coworker. The angle was empty in the field (zero of 817 entries used the
"make no mistakes" angle), unlike the flooded Friday-deploy, delete-the-feature
and standup-ran-long clusters.

## How the entry works

`main.py` writes the joke, deterministically and byte for byte, to
`/output/entry.txt` (99 characters, inside the 1–140 cap). No network, no
input, no randomness. The program validates the gate itself (1–140 characters,
non-blank, UTF-8) and fails loudly instead of writing a bad entry.

## Run it locally

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

`out/entry.txt` is then the joke, exactly as the judge reads it.
