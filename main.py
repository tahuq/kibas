"""Date offset checks for image metadata (python, single file, no dependencies)"""
import sys
import re


NAME = "kibas"


OFFSET_FOR = {
    "datetimeoriginal": "offsettimeoriginal",
    "createdate": "offsettimedigitized",
    "modifydate": "offsettime",
}
DATE_RE = re.compile(r"^\d{4}:\d{2}:\d{2} \d{2}:\d{2}:\d{2}$")
OFFSET_RE = re.compile(r"^[+-]\d{2}:\d{2}$")


def split_tag(text):
    if ":" not in text:
        return None, ""
    key, value = text.split(":", 1)
    return key.strip().lower(), value.strip()


def scan(items, everything):
    present = {split_tag(t)[0] for _, t in everything}
    out = []
    for no, text in items:
        key, value = split_tag(text)
        if key in OFFSET_FOR:
            if not DATE_RE.match(value):
                out.append((no, "date is not YYYY:MM:DD HH:MM:SS"))
            if OFFSET_FOR[key] not in present:
                out.append((no, "no %s tag, so the time zone is unknown" % OFFSET_FOR[key]))
        elif key is not None and key.startswith("offsettime") and not OFFSET_RE.match(value):
            out.append((no, "offset is not of the form +HH:MM"))
    return out


def read_source(path):
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def parse_items(text):
    return [(no, line) for no, line in enumerate(text.splitlines(), 1) if line.strip()]


def run(args: list[str]) -> int:
    paths = []
    use_stdin = False
    i = 0
    while i < len(args):
        arg = args[i]
        if arg == "--from-stdin":
            use_stdin = True
        elif arg == "-" or not arg.startswith("--"):
            paths.append(arg)
        else:
            print(NAME + ": unsupported option " + arg, file=sys.stderr)
            return 2
        i += 1
    if use_stdin:
        paths.append("-")
    if not paths:
        print("usage: python -m %s [options] FILE..." % NAME, file=sys.stderr)
        return 2
    findings = []
    for path in paths:
        try:
            text = read_source(path)
        except (OSError, UnicodeDecodeError) as exc:
            print("%s: cannot read %s: %s" % (NAME, path, exc), file=sys.stderr)
            return 2
        src = "<stdin>" if path == "-" else path
        everything = parse_items(text)
        items = everything
        findings.extend((src, no, msg) for no, msg in sorted(scan(items, everything)))
    for src, no, msg in findings:
        print(f"{src}:{no}: kibas: {msg}")
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
