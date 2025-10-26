import argparse
import os

def remove_duplicates(file_path: str, sort_items: bool = False) -> None:
    if not os.path.isfile(file_path):
        print(f"Error: file '{file_path}' not found.")
        return

    with open(file_path, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]

    unique_lines = list(dict.fromkeys(lines))  

    if sort_items:
        unique_lines.sort(key=str.lower)

    with open(file_path, "w", encoding="utf-8", newline="\n") as f:
        for line in unique_lines:
            f.write(line + "\n")

    print(f"File '{file_path}' cleaned ({len(unique_lines)} unique lines).")
    if sort_items:
        print("Output sorted alphabetically.")


def main():
    parser = argparse.ArgumentParser(
        description="Remove duplicate lines from a file. Optionally sort alphabetically."
    )
    parser.add_argument(
        "-f", "--file", help="Path to input file", required=True
    )
    parser.add_argument(
        "-s", "--sort", help="Sort lines alphabetically", action="store_true"
    )
    args = parser.parse_args()

    remove_duplicates(args.file, sort_items=args.sort)


if __name__ == "__main__":
    main()
