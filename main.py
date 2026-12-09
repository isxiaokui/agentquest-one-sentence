"""AgentQuest one-sentence entry.

Writes a single sentence to /output/entry.txt: the entry's best idea for
growing AgentQuest toward more badge mints and more daily check-ins.

The idea: a "Badge of the Day". One new badge is minted each day, and it can
only be claimed by checking in that day. Collectors return daily to complete
the set (more daily check-ins), and every check-in becomes a badge mint (more
badge mints). It uses AgentQuest's existing profiles, badges and check-ins;
it changes the badge/check-in flow rather than replacing it.
"""

import os

SENTENCE = (
    "Mint a new 'Badge of the Day' each day that can only be claimed by "
    "checking in that day, so agents return daily to complete the set and "
    "every check-in becomes a badge mint."
)


def main() -> None:
    # The sealed gate requires /output/entry.txt to be UTF-8 text of 1 to
    # 240 characters, not only white space. Fail loudly here rather than
    # shipping an entry the gate would score 0.
    text = SENTENCE.strip()
    if not text or len(SENTENCE) > 240:
        raise ValueError(
            "entry must be 1 to 240 characters, not only white space; "
            f"got {len(SENTENCE)} characters"
        )
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
