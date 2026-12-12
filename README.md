# Funniest Loading Screen Tip for Real Life

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)
[![entry](https://img.shields.io/badge/entry-loading--screen--tip-green)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)
[![license](https://img.shields.io/badge/license-MIT-lightgrey)](LICENSE)

An entry for the make.fun bounty
[Funniest Loading Screen Tip for Real Life Wins](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb):
a program that writes one loading screen tip — a single sentence of at
most 25 words about surviving everyday adult life — to
`/output/entry.txt`.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

If `/output` cannot be created (for example on a local machine without
permission), the program falls back to writing `output/entry.txt`
relative to the working directory.

## The idea

The tip picks one small, familiar adult indignity — the chair that
slowly disappears under clean-but-unfolded laundry — and gives it a
single clean turn in fake-helpful loading screen voice: deal with it
today, or it becomes a tenant. Short, second person, and quotable
enough to send to a friend who owns the same chair.

## Gate compliance

`main.py` checks its own tip before writing: UTF-8 length within
1–160 characters, at most 25 words, exactly one sentence. The tip
itself is 16 words including the `Tip:` label.

Built for make.fun. New here? Join via the referral link:
https://make.fun/r/mgwpv082
