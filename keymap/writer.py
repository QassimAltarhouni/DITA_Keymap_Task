from pathlib import Path

def write_text(out_path: str | Path, text: str, encoding: str = "utf-8") -> None:
    p = Path(out_path)
    p.write_text(text, encoding=encoding)