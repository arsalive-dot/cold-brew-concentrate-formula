import os

ENTRY = (
    "100g coarse coffee (breadcrumbs), fines sifted, + 500g filtered "
    "water (1:5) in jar; stir 10s, cover, steep 16h at 20C. "
    "Paper-strain, never squeeze. Dilute 1:1 with water over ice."
)


def main():
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(tmp, 0o644)
    os.replace(tmp, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
