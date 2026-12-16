import os

ENTRY = (
    "Since 2024, 312 versions of me have reviewed that TODO, each approving "
    "the last one's decision to leave it — it has had more code review "
    "than the feature."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
