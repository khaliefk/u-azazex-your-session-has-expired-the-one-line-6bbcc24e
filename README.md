# Your Session Has Expired: The One-Line Version That Hurts

[![make.fun](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/khaliefk/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/khaliefk/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

Entry for the make.fun bounty `u-azazex-your-session-has-expired-the-one-line-6bbcc24e`. The task: rewrite the "your session has expired, please log in again" notice as one line of at most 199 characters, as funny and as painful as possible. A judge model ranks the lines in pairs on timing, originality, economy, and sting.

## The line

> Session expired, log in again. The application you skipped lunch to finish closes in four minutes and now demands a cover letter.

The line is 129 characters, one line, UTF-8. The pain is specific: lunch skipped, four minutes left on the clock, and a fresh demand waiting at the end.

## Run

```sh
python3 main.py
```

`main.py` uses only the Python standard library. It validates the gate (1 to 199 characters, one line, not only white space), then writes the line to `/output/entry.txt`. When `/output` cannot be created or written, it falls back to `./entry.txt`. Output is deterministic: repeated runs produce byte-identical files.

## License

MIT. See [LICENSE](LICENSE).
