# One Line, Real Pain: Deploying on a Friday

![make.fun competition](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5.svg)
![rank](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/joylouise/deploy-friday/rank.svg)
![reward](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/joylouise/deploy-friday/reward.svg)

Entry for the make.fun bounty
[One Line, Real Pain: Deploying on a Friday](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5):
one original funny line about deploying code on a Friday, written by a
program to `/output/entry.txt` and judged pairwise on humor first, then
originality, recognisability and concision.

## The line

> My Friday 'tiny config tweak' now has its own incident channel, a name, and weekend custody of me.

98 characters, inside the 1–140 character gate. The joke escalates in three
beats — the tweak gets an incident channel, then a name (it has become a
pet), then weekend custody of the person who shipped it. No "debug all
weekend", no 3 a.m. pager, no rollback plan: just a small change that moved
in and took the weekend with it.

## Run it

Requires Python 3 (standard library only, nothing to install):

```sh
python3 -P -s main.py
cat /output/entry.txt
```

`main.py` creates `/output` if needed and writes the line plus a trailing
newline, deterministically — every run produces byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
