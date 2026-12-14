"""check (physics): run every folder's own check and compare what it prints with the recorded verdict. The run fails if any
verdict changes. --plant flips one recorded verdict, and the run must
then fail. """
import os, re, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHECKS = [
    # name, folder, command, pattern that must appear, note
    ("relational mechanics: checks", "relational-mechanics", "python3 tools/check.py", r"\n(\d+) of \1 hold", ""),
    ("relational mechanics: the book", "relational-mechanics", "python3 tools/build_book.py --check", r"33 units, 134 claims, 0 failed", "about 10 minutes"),
    ("twoways", "twoways", "python3 tools/check.py", r"verdict PASS", ""),
    ("observers", "observers", "python3 observers.py", r"ALL PASS", ""),
    ("bias matrix", "bias-matrix", "python3 tools/check.py", r"verdict PASS", ""),
    ("tools: idlint (agreeing outputs are not one method)", ".", "python3 tools/idlint.py", r"idlint: PASS", "rigor RIGOR.md rule 10"),
    ("tools: idlint plants", ".", "python3 tools/idlint.py --plant && printf 'The sweep is known else''where as backpropagation.\\n' > /tmp/_id_plant.md && ! python3 tools/idlint.py /tmp/_id_plant.md > /dev/null && echo PLANT_CAUGHT", r"PLANT_CAUGHT", ""),
    ("tools: idlint pinned to its recorded version", ".", "python3 tools/idlint_pin.py && python3 tools/idlint_pin.py --plant", r"idlint pin plant \(an unrecorded edit\): caught", "rigor RIGOR.md rule 11"),
    ("tools: shlint (checks a set -e gate cannot see)", ".", "python3 tools/shlint.py && python3 tools/shlint.py --plant", r"shlint plants: 5 of 5 flagged; safe lines: 8 of 8 pass", "rigor RIGOR.md rule 3"),
]

def main(plant=False):
    bad = 0
    for k, (name, folder, cmd, pat, note) in enumerate(CHECKS):
        if plant and k != 2:
            continue                                  # the planted run only needs the check it flips
        if plant and k == 2:
            pat = r"verdict FAIL_PLANTED"
        if cmd.startswith("lean ") and not shutil.which("lean"):
            print("  skip  %-36s (lean not installed)" % name); continue
        p = subprocess.run(cmd, shell=True, cwd=os.path.join(ROOT, folder), capture_output=True, text=True, timeout=900)
        out = p.stdout + p.stderr
        ok = re.search(pat, out) is not None
        bad += not ok
        print("  %-4s  %-36s %s" % ("ok" if ok else "FAIL", name, note))
        if not ok:
            print("        expected /%s/; last lines:\n        %s" % (pat, "\n        ".join(out.strip().splitlines()[-3:])))
    print("physics check:", "every verdict as recorded" if not bad else "%d verdict(s) changed" % bad)
    return bad

if __name__ == "__main__":
    sys.exit(1 if main("--plant" in sys.argv) else 0)
