from pathlib import Path

FORMULA = (
    "100g coarse-ground coffee + 800g water (1:8) in a jar; "
    "stir once, steep 16h at room temp, paper-filter; "
    "dilute 1:2 with water or milk."
)
SECRET = "Secret: never squeeze the grounds."
ENTRY = " ".join((FORMULA, SECRET))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
