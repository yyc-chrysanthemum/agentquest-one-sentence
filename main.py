import os

SENTENCE = (
    "Make every daily check-in mint one shard of that week's badge, "
    "tradeable with friends for the shards you are missing, so each "
    "morning's check-in brings you one trade closer to minting the full badge."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
