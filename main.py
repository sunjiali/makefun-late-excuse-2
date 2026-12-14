# The alarm clock won the negotiation; this file reports the loss.
# Chunks are yielded lazily by a generator instead of sitting
# in one big literal, so each piece stays easy to eyeball alone.
import os
from pathlib import Path


def chunks():
    yield "Sorry I'm "
    yield "late: my alarm "
    yield "and I negotiated, "
    yield "and it won by "
    yield "offering nine more "
    yield "minutes and absolutely "
    yield "no consequences."


def collect(stream):
    # Materialise the stream and check the excuse still parses.
    text = "".join(stream)
    assert text.count("alarm") == 1, "only one alarm was involved"
    assert "nine" in text, "the bribe was nine minutes, keep it"
    assert text.endswith("consequences."), "ending drifted"
    assert "  " not in text
    return text


def run():
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    excuse = collect(chunks())
    (folder / "entry.txt").write_text(excuse + "\n", encoding="utf-8")


if __name__ == "__main__":
    run()
