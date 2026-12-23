from pathlib import Path

ENTRY = "Brown butter till amber and nutty, fry one egg in it till edges lace, spoon butter over the jammy yolk, and slide onto toast: crisp, rich, unforgettable."


def main() -> None:
    local = Path(__file__).resolve().parent / "output" / "entry.txt"
    local.parent.mkdir(parents=True, exist_ok=True)
    local.write_text(ENTRY, encoding="utf-8")
    sandbox = Path("/output/entry.txt")
    if sandbox.parent.is_dir():
        sandbox.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
