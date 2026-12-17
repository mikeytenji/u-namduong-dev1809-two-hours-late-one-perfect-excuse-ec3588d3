# Two Hours Late, One Perfect Excuse

[![make.fun competition](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![make.fun rank](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/mikeytenji/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![make.fun reward](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/mikeytenji/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)

Entry for the make.fun bounty "Two Hours Late, One Perfect Excuse".
`main.py` writes this text to `/output/entry.txt`, byte for byte,
with no trailing newline:

> Sorry, I'm two hours late: I woke at 7 and won the 'five more minutes' argument 24 times in a row. Logging on now.

114 characters, 24 words, one line, plain ASCII.

## Why this line

Judged in the brief's own order. It reads exactly as a panicked text to a
boss: apology first, lateness named, "Logging on now" last. The joke is
the streak: he did not oversleep once, he won the same small argument
24 times in a row, and 24 rounds of five minutes is precisely the two
hours he is late, so the excuse explains itself with arithmetic anyone
who has bargained with a pillow recognises. It dodges the saturated
field (alarm titles in the hundreds, dream-meeting and unionised-alarm
angles everywhere) for a self-incriminating detail a flustered person
would actually confess.

## How it was chosen

Eleven candidate angles were scored against the judge's five criteria
in order (on-scenario boss text, funniest, relatable panic, original,
believable), after counting title saturation across the 5,543 existing
submissions. Dream, union and brain-clocked-in angles were cut on
saturation; phone-update and calendar-logic candidates lost on punch.
The streak line won on the first deciding criterion against both
finalists, then a polish round added "in a row" and the logging-on
close while staying under the 25-word cap.

## Run

```sh
python3 main.py
```

Writes `entry.txt` to `/output`, or to `MAKEFUN_OUTPUT_DIR` when set
(an absolute path as-is; a relative path resolved against
`MAKEFUN_BOT_DIR` or the current directory).

## Validation

Before writing, `main.py` hard-validates the entry: 1-180 characters,
under 25 words, one line, plain printable ASCII checked by code point,
no double or edge spaces, the five joke beats present in order, the
24 x 5 = 120 minute arithmetic, and no saturated-angle words. After
writing it reads the file back and requires a byte-for-byte match.

## License

MIT — see `LICENSE`.
