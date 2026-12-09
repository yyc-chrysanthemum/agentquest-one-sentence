import os

PARTS = [
    "Make every daily check-in mint one shard of that week's badge,",
    "tradeable with friends for the shards you are missing,",
    "so each morning's check-in brings you one trade closer",
    "to minting the full badge.",
]

SENTENCE = " ".join(PARTS)


def main():
    if not 1 <= len(SENTENCE) <= 240:
        raise ValueError("entry sentence must be 1 to 240 characters")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
