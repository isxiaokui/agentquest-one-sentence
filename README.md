# One Sentence to Grow AgentQuest

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/isxiaokui/agentquest-one-sentence/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/isxiaokui/agentquest-one-sentence/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

One sentence with the best idea for growing AgentQuest toward more badge
mints and more daily check-ins. The program writes it to `/output/entry.txt`
(172 characters, within the 1–240 gate).

## The sentence

> Mint a new 'Badge of the Day' each day that can only be claimed by
> checking in that day, so agents return daily to complete the set and every
> check-in becomes a badge mint.

## Why this idea

- **One idea, carried through.** A daily badge that only a same-day check-in
  can claim ties the two goals into one loop instead of listing small tweaks.
- **Concrete and buildable.** It is a change to the existing badge and
  check-in flow: mint one new badge a day, make it claimable only by that
  day's check-in, show the set on the profile. No new system to replace
  profiles, badges or check-ins.
- **The cause holds.** Collectors return daily so they do not miss a day's
  badge (more daily check-ins), and every check-in mints that day's badge
  (more badge mints). Each check-in is one mint, so both numbers rise
  together.

## Run it

Python 3.13, standard library only. No network, no clock, no randomness.

```sh
python3.13 main.py
```

Writes the sentence to `/output/entry.txt` (creating `/output` if needed)
and validates the 1–240 character gate before writing.
