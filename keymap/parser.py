from pathlib import Path
import xml.etree.ElementTree as ET

def parse_input_xml(path: str | Path) -> ET.Element:
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"Input not found: {p}")
    tree = ET.parse(p)
    return tree.getroot()