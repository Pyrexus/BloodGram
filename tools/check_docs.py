"""Every code block of README.md, docs/guide.md and docs/client.md has to be a part of a compiled example, apart from indentation."""
import glob, re, sys

def bare(text):
    return "\n".join(line.strip() for line in text.strip().splitlines())

examples = [bare(open(f, encoding="utf8").read()) for f in glob.glob("examples/src/*.blood")]
blocks = [b for f in ("README.md", "docs/guide.md", "docs/client.md") for b in re.findall(r"```blood\n(.*?)```", open(f, encoding="utf8").read(), re.S)]
lost = [b for b in blocks if not any(bare(b) in e for e in examples)]
for b in lost:
    print("not in any example:\n" + b)
if not blocks or lost:
    sys.exit(1)
print(f"{len(blocks)} code blocks are up to date")
