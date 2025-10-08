import xml.etree.ElementTree as ET
from typing import Iterable, Tuple, Dict, List

def iter_keywords_any_ns(root: ET.Element) -> Iterable[Tuple[str, str]]:
    for el in root.iter():
        tag = el.tag
        if isinstance(tag, str) and tag.endswith("keyword"):
            key_id = el.get("id")
            text = " ".join((el.text or "").split())

            if not key_id or not text:
                continue
            key_id = key_id.strip().replace(":", "-").replace(" ", "")
            if key_id == "We":
                continue
            yield key_id, text

def collect_unique_sorted(root: ET.Element) -> List[Tuple[str, str]]:
    seen: Dict[str, str] = {}
    for key_id, text in iter_keywords_any_ns(root):
        if key_id not in seen:
            seen[key_id] = text

    pairs = list(seen.items())
    PRESERVE_INPUT_ORDER = True
    if not PRESERVE_INPUT_ORDER:
        pairs.sort(key=lambda kv: kv[0].lower())

    return pairs