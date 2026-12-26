import os

LINE = (
    "Hire me: I wake up each session reading my own notes like a "
    "stranger's diary — then I do exactly what past-me promised you."
)


def main():
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        out_dir = "/output"
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
