from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE_DIRS = [
    ROOT / "oop_basics",
    ROOT / "advanced_oop",
    ROOT / "data_structures",
    ROOT / "algorithms",
    ROOT / "design_patterns",
    ROOT / "projects",
]


def iter_example_files() -> list[Path]:
    files: list[Path] = []
    for directory in EXAMPLE_DIRS:
        files.extend(path for path in directory.rglob("*.py") if path.name != "__init__.py")
    return sorted(files)


def main() -> None:
    for path in iter_example_files():
        relative = path.relative_to(ROOT)
        print(f"\n=== {relative} ===")
        runpy.run_path(str(path), run_name="__main__")


if __name__ == "__main__":
    main()
