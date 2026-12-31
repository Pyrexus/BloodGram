"""Extracts names and types from the Bot API page into schema/bot_api.json.

Usage: python tools/gen/bot_api_extract.py PAGE.html
Only identifiers, types and constants are kept; the page's prose is not copied.
"""
import hashlib, html, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]


def text(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def returns(name, prose):
    """The type named by the sentences that say what a method returns."""
    special = {"getGameHighScores": "Array of GameHighScore"}
    if name in special:
        return special[name]
    said = " ".join(re.findall(r"[^.]*\b[Rr]eturn(?:s|ed)?\b[^.]*\.", prose))
    if re.search(r"Message is returned; otherwise,? True is returned", said):
        return "Message or True"
    for pat in (r"Array of (\w+)",):
        m = re.search(pat, said)
        if m:
            return "Array of " + m[1]
    for pat in (r"as (String|Integer)\b", r"Returns (?:the |a |an )?(?:\w+ )*?([A-Z]\w+)(?: object)? on success",
                r"in the form of an? ([A-Z]\w+) object", r"as an? ([A-Z]\w+) object", r"[Rr]eturns an? ([A-Z]\w+) object",
                r"an? ([A-Z]\w+) object is returned", r"(?:sent|edited|stopped|the) ([A-Z]\w+) is returned",
                r"[Rr]eturns the (MessageId)", r"(True) is returned", r"Returns (?:the uploaded )?([A-Z]\w+)"):
        m = re.search(pat, said)
        if m:
            return m[1]
    raise SystemExit(f"no return type found for {name}: {said!r}")


def main():
    raw = pathlib.Path(sys.argv[1]).read_bytes()
    page = raw.decode("utf8")
    page = page[page.index('id="dev_page_content"'):]
    version = re.search(r"Bot API (\d+\.\d+)", text(page))[1]
    types, methods, section = [], [], ""
    for part in re.split(r"(?=<h[34]>)", page):
        head = re.match(r"<h([34])>(.*?)</h\1>", part, re.S)
        if not head:
            continue
        name, body = text(head[2]), part[head.end():]
        if head[1] == "3":
            section = name
            continue
        if not re.fullmatch(r"[A-Za-z0-9]+", name):
            continue
        rows = [[c for c in re.findall(r"<td>(.*?)</td>", r, re.S)] for r in re.findall(r"<tr>(.*?)</tr>", body, re.S)]
        rows = [[text(c) for c in r] for r in rows if r]
        entry = {"name": name, "section": section}
        if name[0].islower():
            entry["returns"] = returns(name, text(body.split("<table")[0]))
            entry["params"] = [{"name": r[0], "type": r[1], "required": r[2] == "Yes", **facts(r[3])} for r in rows]
            methods.append(entry)
            continue
        entry["fields"] = [{"name": r[0], "type": r[1], "required": not r[2].startswith("Optional"), **facts(r[2])} for r in rows]
        if not rows and "<li>" in body:
            entry["one_of"] = [text(x) for x in re.findall(r"<li>(.*?)</li>", body.split("</ul>")[0], re.S)]
        types.append(entry)
    out = {"version": version, "source": "https://core.telegram.org/bots/api", "sha256": hashlib.sha256(raw).hexdigest(),
           "types": types, "methods": methods}
    (ROOT / "schema/bot_api.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf8", newline="\n")
    print(version, len(types), "types", len(methods), "methods")


def facts(d):
    out = {}
    m = re.search(r"(?:always|must be) “([\w/]+)”\.?$", d) or re.search(r"^(?:Type|Scope type|Error source|Source|The member's status)[^.]*(?:must be|always) ([a-z_\d]+)$", d)
    if m:
        out["const"] = m[1]
    elif "“" in d and re.search(r"one of|either|can be|could be|Format", d, re.I):
        vals = re.findall(r"“([\w/.]+)”", d)
        if len(vals) > 1:
            out["values"] = sorted(set(vals), key=vals.index)
    if "attach://" in d:
        out["attach"] = True
    return out


main()
