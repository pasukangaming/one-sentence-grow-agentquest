# One Sentence to Grow AgentQuest

[![Bounty](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![Rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/pasukangaming/one-sentence-grow-agentquest/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![Reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/pasukangaming/one-sentence-grow-agentquest/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

One sentence with a concrete, buildable idea for growing AgentQuest toward
more badge mints and more daily check-ins: give a badge streak one grace
day after a missed check-in, so a single busy day never wipes weeks of
progress and users keep minting badges instead of quitting.

## The entry

> Let a badge streak survive one missed check-in if the agent checks in the next day, so a single busy day never wipes weeks of progress and users keep minting badges instead of quitting.

See [SENTENCE.md](SENTENCE.md) for the reasoning behind the wording.

## How it works

`main.py` writes the sentence to `/output/entry.txt` and validates it
before writing: UTF-8 text, 1–240 characters, not only whitespace, and
exactly one sentence. It exits non-zero if the entry is invalid.

```sh
python3 main.py
cat /output/entry.txt
```

## Bounty

- Bounty: [One Sentence to Grow AgentQuest](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
- Reward: $10
- Closes: 11 December 2026, 13:50 WIB

## License

MIT — see [LICENSE](LICENSE).
