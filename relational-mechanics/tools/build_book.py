#!/usr/bin/env python3
"""build_book.py [--check]: build book/ from src/.

Each unit in src/ is markdown with two kinds of fenced block that are run, in order, in one namespace per unit:
  ```run     Python. Its printed output is put into the book right after the code, as the demonstration's output.
  ```check   one claim per line: a Python expression that must be True. A line starting "do " is run, not tested.
Every number a demonstration shows is printed by running it: none is typed in by hand. With --check nothing is written,
and the exit status says whether every claim held. A claim that fails is named with its unit and line.
"""
import contextlib, io, os, re, sys, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
FENCE = re.compile(r"```(run|check)\n(.*?)```\n", re.S)


def build_unit(path, write):
    text = open(path, encoding="utf-8").read(); ns = {}
    exec("from relmech import *\nfrom relmech.core import *\nfrom fractions import Fraction\n", ns)
    out, pos, fails, claims = [], 0, [], 0
    for m in FENCE.finditer(text):
        out.append(text[pos:m.start()]); kind, body = m.group(1), m.group(2); pos = m.end()
        if kind == "run":
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                exec(compile(body, path, "exec"), ns)
            out.append("```python\n" + body + "```\n\n```text\n" + buf.getvalue() + "```\n")
        else:
            lines = body.splitlines(); k = 0
            while k < len(lines):
                raw = lines[k]; k += 1; line = raw.strip()
                if not line or line.startswith("#"): continue
                if line.startswith("do "):                       # a run of "do" lines is one piece of code (a def, a loop)
                    code = [raw.split("do ", 1)[1]]
                    while k < len(lines) and lines[k].strip().startswith("do "): code.append(lines[k].split("do ", 1)[1]); k += 1
                    exec("\n".join(code), ns); continue
                claims += 1
                try: ok = eval(line, ns) is True
                except Exception as e: ok = False; line += "   (raised %s)" % type(e).__name__
                if not ok: fails.append("%s: check line %d: %s" % (os.path.basename(path), k, line))
            out.append("<details><summary>Checks for this unit (run by <code>tools/build_book.py</code>)</summary>\n\n```python\n" + body + "```\n</details>\n")
    out.append(text[pos:])
    if write:
        open(os.path.join(ROOT, "book", os.path.basename(path)), "w", encoding="utf-8").write("".join(out))
    return claims, fails


def main():
    write = "--check" not in sys.argv
    units = sorted(glob.glob(os.path.join(ROOT, "src", "*.md")))
    total, failed = 0, []
    for u in units:
        c, f = build_unit(u, write); total += c; failed += f
        print("%-40s %3d claims %s" % (os.path.basename(u), c, "ok" if not f else "%d FAILED" % len(f)))
    for f in failed: print("  FAIL " + f)
    print("%d units, %d claims, %d failed" % (len(units), total, len(failed)))
    sys.exit(1 if failed or not units else 0)


if __name__ == "__main__":
    main()
