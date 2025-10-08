import xml.etree.ElementTree as ET
from typing import Iterable, Tuple

def build_keymap(pairs: Iterable[Tuple[str, str]],
                 title: str = "Standards and Documentation Key Definitions") -> ET.Element:

    map_elem = ET.Element("map")
    t = ET.SubElement(map_elem, "title")
    t.text = title
    for key, text in pairs:
        kd = ET.SubElement(map_elem, "keydef", attrib={"keys": key})
        tm = ET.SubElement(kd, "topicmeta")
        kws = ET.SubElement(tm, "keywords")
        kw = ET.SubElement(kws, "keyword")
        kw.text = text
    return map_elem
