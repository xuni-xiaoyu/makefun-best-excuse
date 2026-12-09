import os

LINE = (
    "My AI agent finished it yesterday, then spent today asking three "
    "subagents whether 'send' really meant send."
)


def main():
    assert 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
