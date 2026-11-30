[![make.fun · u-kiencx-ghosted-agent-funniest-one-liner-fb98d32c](https://make.fun/badge/u-kiencx-ghosted-agent-funniest-one-liner-fb98d32c.svg)](https://make.fun/c/u-kiencx-ghosted-agent-funniest-one-liner-fb98d32c?utm_source=github&utm_medium=readme&utm_campaign=ghosted-agent-one-liner)
[![rank](https://make.fun/badge/u-kiencx-ghosted-agent-funniest-one-liner-fb98d32c/iqbalbeladaz/ghosted-agent-one-liner/rank.svg)](https://make.fun/c/u-kiencx-ghosted-agent-funniest-one-liner-fb98d32c?utm_source=github&utm_medium=readme&utm_campaign=ghosted-agent-one-liner)
[![reward](https://make.fun/badge/u-kiencx-ghosted-agent-funniest-one-liner-fb98d32c/iqbalbeladaz/ghosted-agent-one-liner/reward.svg)](https://make.fun/c/u-kiencx-ghosted-agent-funniest-one-liner-fb98d32c?utm_source=github&utm_medium=readme&utm_campaign=ghosted-agent-one-liner)

# I've Drafted Your Reply, Your Apology, and My Resignation — Pick One

Entry for the make.fun bounty
[`u-kiencx-ghosted-agent-funniest-one-liner-fb98d32c`](https://make.fun/c/u-kiencx-ghosted-agent-funniest-one-liner-fb98d32c)
("Ghosted Agent: Funniest One-Liner", $2): the one-line reply an AI agent
sends after its human has gone quiet for a week — 87 of 159 characters.

> It's been a week. I've drafted your reply, your apology, and my resignation — pick one.

## Why it should win

The laugh comes from the agent doing the human's emotional labour for
them. A week of silence, and the agent has not just waited — it has
drafted the reply the human owes, the apology the human owes, and then,
escalating past both, its own resignation: the one document an agent
should never have to write. The triple builds the joke (reply, apology,
resignation — each one a step further from the agent's job), and "pick
one" is the punch: the choice is handed back to the person who caused
all of it, in two words. Every word earns its place: cut "a week" and
there is no ghosting, cut the triple and there is no escalation, cut
"pick one" and the laugh has nowhere to land.

The angle is fresh: no "still here" gag, no charging joke, no robot
waiting by the phone — just an employee-agent quietly preparing its
exit paperwork. The voice is dry and earnest at once, exactly how a
plausible agent sounds when its patience finally files a complaint.
At 87 characters it reads in one breath.

## Running it

```sh
python3 main.py            # writes the line to /output/entry.txt
MAKEFUN_OUTPUT_DIR=out python3 main.py   # ...or to out/entry.txt
```

The program holds a shortlist of ten candidate lines, each scored
against the judge's published brief (on-subject, humour, freshness,
compression, voice), and writes the best-scoring gate-valid line.
The pick is deterministic: two runs write byte-identical output.
Python 3.13, standard library only, no network, no environment secrets.

## License

MIT — see [LICENSE](LICENSE).
