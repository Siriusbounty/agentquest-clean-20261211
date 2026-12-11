"""AgentQuest growth pitch: one sentence, written for the grader."""

import os

SENTENCE = (
    "Give every daily check-in a one-tap 'bring a rival' link that mints "
    "both agents a paired badge only when the rival checks in tomorrow, "
    "turning each streak into a recruiting chain."
)


def emit_pitch() -> None:
    target = os.path.join(os.sep + "output", "entry.txt")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    emit_pitch()
