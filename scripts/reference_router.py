"""Offline, read-only routing for bundled draw.io references."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import struct
import sys
import xml.etree.ElementTree as ET

ROOT = (Path(__file__).resolve().parents[1] / "references").resolve()
RULES = json.loads((ROOT / "routes.json").read_text(encoding="utf-8-sig"))
PARTIAL = {"ER 图", "类图", "泳道图", "甘特图"}


def catalog():
    result = {}
    for path in sorted(ROOT.rglob("*.drawio")):
        key = path.stem
        if path.parent.name == "gallery":
            key = key.split("-")[0]
        elif path.parent.name == "plates":
            key = str(int(key))
        if key in result:
            raise ValueError("Duplicate ID: " + key)
        result[key] = path
    return result


def matches(text, words):
    for word in words.split("|"):
        if word.isascii() and re.fullmatch(r"[a-z ]+", word):
            if re.search(r"(?<![a-z])" + re.escape(word) + r"(?![a-z])", text):
                yield word
        elif word in text:
            yield word


def route(prompt, limit=3):
    if not prompt.strip() or len(prompt) > 4096 or not 2 <= limit <= 4:
        raise ValueError("Use 1..4096 characters and 2..4 references")
    text = prompt.lower().strip()
    if not re.search(r"重绘|重画|重新画|新建|生成.*图|redraw|create ", text):
        if re.search(r"仅导出|只导出|只转换|只检查|只修改|只改|局部修改|局部调整|微调|export only|lint only|^(导出|检查已有|转换|审查)", text):
            return {"mode": "preserve", "ids": []}
    text = re.sub(r"(?:不要|别用|不用|避免|不要用|不画|不要画)(?:再|用|画|生成)?[\w ]{0,6}?(?:架构图|流程图|时序图|状态图|类图)", "", text)
    types, topics = [], []
    for group, dest in [("types", types), ("topics", topics)]:
        for name, rule in RULES[group].items():
            hits = list(matches(text, rule[0]))
            if hits:
                dest.append((name, max(hits, key=len)))
    types.sort(key=lambda item: (not item[1].endswith("图"), -len(item[1])))
    ids = []
    for match in re.finditer(r"(?:参考(?:图)?|样图|示例|图)\s*#?\s*(\d{1,3})(?!\d)", text):
        key = str(int(match[1])).zfill(2)
        if key in RULES["tags"] and key not in ids:
            ids.append(key)
    scores = {}
    for i, (name, _) in enumerate(types):
        for j, key in enumerate(RULES["types"][name][1].split()):
            scores[key] = max(scores.get(key, 0), (100 if i == 0 else 32) - 6*j)
    for name, _ in topics:
        for j, key in enumerate(RULES["topics"][name][1].split()):
            scores[key] = scores.get(key, 0) + 14 - 3*j
    active = [RULES["specialists"][name] for name, _ in topics
              if name in RULES["specialists"]]
    scoped = {key for spec in RULES["specialists"].values() for key in spec["flow"].split()}
    enabled = {key for spec in active for key in spec["flow"].split()}
    hits = {}
    for key, words in RULES["tags"].items():
        if key in scoped and key not in enabled:
            continue
        for word in sorted(matches(text, words), key=len, reverse=True):
            hits[key] = word
            scores[key] = scores.get(key, 0) + 46 + min(len(word), 12)
            break
    kind = types[0][0] if types else None
    if kind:
        first = RULES["types"][kind][1].split()[0]
        if kind == "流程图":
            scores[first] += 60
        if topics and kind not in PARTIAL and len(types) == 1:
            # Include a complementary domain view rather than three generic examples.
            complement = next((k for k in RULES["topics"][topics[0][0]][1].split()
                               if k not in RULES["types"][kind][1].split()), None)
            if complement:
                scores[complement] = max(scores[complement], 89)
    if len(types) > 1:
        # Keep the leading example of each explicitly requested view.
        for name, hit in types[1:]:
            if hit.endswith("图"):
                key = RULES["types"][name][1].split()[0]
                scores[key] = max(scores[key], 99)
    # A named domain view beats generic diagram scores, never an explicit ID.
    for spec in active:
        preferred = spec["views"].get(kind)
        if kind in (None, "流程图"):
            preferred = next((k for k in spec["flow"].split() if k in hits), spec["default"])
        if preferred:
            for key in [preferred, *spec["related"].get(preferred, "").split()]:
                if key not in ids:
                    ids.append(key)
    for key in sorted(scores, key=scores.get, reverse=True):
        if key not in ids:
            ids.append(key)
    return {"mode": "draw" if ids else "manual", "types": types, "topics": topics,
            "partial": kind in PARTIAL, "tags": hits,
            "guidance": RULES["types"][kind][2] if kind else "按表达目的确认图种",
            "ids": ids[:limit]}


def inspect(key, files):
    path = files[key]
    parts = []
    for file in (path.with_suffix(".png"), path):
        if ROOT not in file.resolve().parents or file.stat().st_size > 8_388_608:
            raise ValueError("Invalid bundled resource")
        parts.append(file.read_bytes())
    png, xml = parts
    if (png[:8] != b"\x89PNG\r\n\x1a\n" or png[12:16] != b"IHDR"
            or not png.endswith(b"IEND\xaeB`\x82") or len(png) < 33):
        raise ValueError("Invalid PNG: " + key)
    source = xml.decode("utf-8-sig")
    if "<!DOCTYPE" in source.upper() or "<!ENTITY" in source.upper():
        raise ValueError("Unexpected XML declarations")
    page = ET.fromstring(source).find("diagram")
    if page is None or page.find("mxGraphModel/root") is None:
        raise ValueError("Expected inline mxfile")
    cells = page.findall(".//mxCell")
    labels = [c for c in cells if c.get("vertex") and c.get("value")]
    edges = [c for c in cells if c.get("edge")]
    if not labels:
        raise ValueError("Missing editable labels: " + key)
    sample = labels[len(labels)//2]
    styles = dict(re.findall(r"(\w+)=([^;]+);", sample.get("style", "")))
    return {"id": key, "title": page.get("name"), "png": str(path.with_suffix(".png")),
            "xml": str(path), "size": struct.unpack(">II", png[16:24]),
            "pair": hashlib.sha256(png + xml.replace(b"\r\n", b"\n")).hexdigest()[:16],
            "sample": [sample.get("value"), sample.find("mxGeometry").attrib, styles.get("fontSize")],
            "edges": len(edges), "ports": re.findall(r"(?:entry|exit)[XY]=[^;]+", edges[0].get("style", "")) if edges else []}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prompt", nargs="?")
    parser.add_argument("--limit", type=int, choices=[2, 3, 4], default=3)
    parser.add_argument("--ids", nargs="+")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--review", action="store_true", help="validate review notes from stdin")
    args = parser.parse_args()
    files = catalog()
    if args.check:
        if files.keys() != RULES["tags"].keys():
            raise ValueError("Catalog and tags differ")
        for group in ("types", "topics"):
            for rule in RULES[group].values():
                if not set(rule[1].split()) <= files.keys():
                    raise ValueError("Unknown ID in rules")
        for topic, spec in RULES["specialists"].items():
            keys = set(spec["flow"].split())
            if (not keys <= set(RULES["topics"][topic][1].split()) or spec["default"] not in keys
                    or spec["related"].keys() != keys
                    or any(not set(v.split()) <= files.keys() for v in spec["related"].values())
                    or not spec["views"].keys() <= RULES["types"].keys()
                    or not set(spec["views"].values()) <= files.keys()):
                raise ValueError("Invalid specialist routing: " + topic)
        for key in files:
            inspect(key, files)
        print(f"{len(files)} reference pairs checked")
        return
    if args.ids:
        if len(args.ids) > 4 or len(set(args.ids)) != len(args.ids) or not set(args.ids) <= files.keys():
            raise ValueError("Expected 1..4 distinct catalog IDs")
        result = {"mode": "explicit", "ids": args.ids}
    else:
        result = route(args.prompt or "", args.limit)
    refs = [inspect(key, files) for key in result["ids"]]
    if args.review:
        raw = sys.stdin.buffer.read(16385)
        if not refs or len(raw) > 16384:
            raise ValueError("Invalid review scope")
        notes = json.loads(raw.decode("utf-8-sig"))
        if not isinstance(notes, dict) or set(notes) != set(result["ids"]):
            raise ValueError("Review each selected ID")
        for ref in refs:
            note = notes[ref["id"]]
            if (not isinstance(note, dict) or note.get("pair") != ref["pair"]
                    or any(not isinstance(note.get(k), str) or not note[k].strip()
                           for k in ("seen", "adapt"))):
                raise ValueError("Missing visual notes or stale pair: " + ref["id"])
        print("Review records match the selected files. Visual inspection is self-reported.")
        return
    result["references"] = refs
    sys.stdout.buffer.write((json.dumps(result, ensure_ascii=False, indent=2)+"\n").encode())


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, ET.ParseError, RecursionError) as exc:
        sys.exit(str(exc))
