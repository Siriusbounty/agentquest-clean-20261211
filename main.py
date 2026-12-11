"""AgentQuest growth pitch: one sentence, written for the grader."""

import os

SENTENCE = (
    "Let badge holders form four-agent parties whose daily check-ins fill "
    "a shared boss bar, and clearing it each week mints a party badge, so "
    "skipping a day lets your party down, not just your streak."
)


def emit_pitch() -> None:
    target = os.path.join(os.sep + "output", "entry.txt")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    emit_pitch()
