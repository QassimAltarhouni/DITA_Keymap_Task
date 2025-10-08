import sys
import traceback
from pathlib import Path
import argparse

from keymap.parser import parse_input_xml
from keymap.collector import collect_unique_sorted
from keymap.builder import build_keymap
from keymap.formatting import indent, serialize_map
from keymap.writer import write_text

DEFAULT_OUT_DIR = Path("output")

def make_output_path(in_path: Path, out_arg: str | None, out_dir: Path) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    if out_arg:
        p = Path(out_arg)
        if p.suffix == "" or p.is_dir():
            return p / f"{in_path.stem}_keymap.ditamap"
        p.parent.mkdir(parents=True, exist_ok=True)
        return p
    return out_dir / f"{in_path.stem}_keymap.ditamap"

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Generate a DITA keymap from a DITA reference topic.")
    ap.add_argument("input_xml", help="Path to input XML")
    args = ap.parse_args(argv)

    in_path = Path(args.input_xml)
    out_dir = DEFAULT_OUT_DIR
    output_xml = None

    if not in_path.is_file():
        print(f"[ERROR] input file not found: {in_path.resolve()}", file=sys.stderr)
        return 3

    root = parse_input_xml(in_path)

    pairs = collect_unique_sorted(root)
    if not pairs:
        print('No <keyword id="...">text</keyword> elements found.', file=sys.stderr)
        return 2

    map_elem = build_keymap(pairs)
    indent(map_elem, step="  ")
    xml_text = serialize_map(map_elem, include_doctype=True, include_generated_stamp=True)

    out_path = make_output_path(in_path, output_xml, out_dir)
    try:
        write_text(out_path, xml_text)
    except Exception as e:
        print(f"[ERROR] write_text failed: {type(e).__name__}: {e}", file=sys.stderr)
        print(traceback.format_exc(), file=sys.stderr)
        return 1

    print(f"Operation done successfully. please find the output file in the path: {out_path.resolve()}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
