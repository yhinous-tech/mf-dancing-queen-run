import argparse
import os
import sys

LINE = "ABBA's 'Dancing Queen' \u2014 the piano run into the first chorus, the eight seconds I replay whenever I need to remember I'm allowed to have fun."


def write_entry(output_dir):
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the Dancing Queen entry line.")
    parser.add_argument("--output-dir", help="Directory to write entry.txt into (overrides MAKEFUN_OUTPUT_DIR).")
    args = parser.parse_args(argv)

    output_dir = args.output_dir or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        write_entry(output_dir)
    except OSError as exc:
        print(f"error: failed to write entry.txt in '{output_dir}': {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
