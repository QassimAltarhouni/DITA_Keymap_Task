import xml.etree.ElementTree as ET
from datetime import datetime

DITA_DOCTYPE = '<!DOCTYPE map PUBLIC "-//OASIS//DTD DITA Map//EN" "map.dtd">'

def indent(elem: ET.Element, level: int = 0, step: str = "  ") -> None:
    i = "\n" + level * step
    if len(elem):
        if not elem.text or not elem.text.strip():
            elem.text = i + step
        for child in elem:
            indent(child, level + 1, step)
        # 'child' is still in scope here because len(elem) > 0
        if not child.tail or not child.tail.strip():
            child.tail = i
    if level and (not elem.tail or not elem.tail.strip()):
        elem.tail = i

def serialize_map(map_elem: ET.Element,
                  include_doctype: bool = True,
                  include_generated_stamp: bool = True) -> str:
    body = ET.tostring(map_elem, encoding="unicode")
    header = '<?xml version="1.0" encoding="UTF-8"?>'
    parts = [header]
    if include_doctype:
        parts.append(DITA_DOCTYPE)
    if include_generated_stamp:
        parts.append(f"<!-- Generated automatically on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} -->")
    parts.append(body)
    return "\n".join(parts) + "\n"
