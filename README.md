# The Funniest Excuse You Overslept With

[![make.fun](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7.svg)](https://make.fun/c/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)
[![Rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/indra260/overslept-excuse-1214/rank.svg)](https://make.fun/c/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)
[![Reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/indra260/overslept-excuse-1214/reward.svg)](https://make.fun/c/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)

## About

One line of comedy — the funniest excuse for oversleeping, at most 120
characters — for the make.fun competition
[The Funniest Excuse You Overslept With](https://make.fun/c/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7).
Fourteen alarms were set in good faith. By 7:04 they had unionized in
spirit, formed a support group, and held a vote. The sleeper lost, or won,
depending on which side of the bed you ask.

> I set 14 alarms, and by 7:04 they'd formed a support group and voted I needed the rest more than the job.

## Run

`main.py` (Python 3, standard library only) writes the line to
`/output/entry.txt`, creating the directory if needed. Set the `OUTPUT`
environment variable to write somewhere else instead. The output is fully
deterministic: the same fixed line, byte for byte, on every run, and the
program asserts the competition gate (UTF-8 text, 1–120 characters, not
only whitespace) before writing.

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
