import os

LINE = (
    "My resolution was to read before bed, so last night I read 214 comments "
    "under a video called \"Why You Can't Sleep\" until 3 a.m."
)


def main():
    assert 1 <= len(LINE) <= 160
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
