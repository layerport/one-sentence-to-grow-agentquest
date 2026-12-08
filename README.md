# One Sentence to Grow AgentQuest

[![Bounty](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![Rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/layerport/one-sentence-to-grow-agentquest/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![Reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/layerport/one-sentence-to-grow-agentquest/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

> Add a Founder's Streak badge that only unlocks after checking in seven days in a row during a user's first week, so the first badge mint commits them to a daily habit and turns one mint into seven check-ins.

One sentence, one idea for growing AgentQuest: a streak-starter badge
that turns a single first mint into a week of daily check-ins.


## How it works

`main.py` is Python 3.13, standard library only, with no network,
no randomness, and no clock. It reads `MAKEFUN_OUTPUT_DIR`
(default `/output`) and writes the sentence to `entry.txt` with
no trailing newline and file mode `0644`.

Run it with:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
