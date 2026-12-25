"""Build data/thcs/thcs.js (mục "Đề tiếng Anh") from tools/thcs_src/*.txt.

Format (one test per file or per '=== ' header):
=== <Trường> | <Đề> | <minutes> | <level> | <mô tả> [| <cat: vao10/lop9>]
## <section title>
<passage lines ...>       (until the first question / '>' line)
> <instruction for the next question>
@img <path>               (picture shown with the next question)
m <n> | <question> | opt A ;; opt B ;; ... | <letter> | <giải thích>

<n> is the question number printed in the PDF. Listening questions (no audio)
are left out, so numbers are shifted to start at 1: "(37)" in passages and
"Question 19" in question text are rewritten to the new numbers.
"""
import json, re, glob, os

SRC = os.path.join(os.path.dirname(__file__), "thcs_src")
OUT = os.path.join(os.path.dirname(__file__), "..", "data", "thcs", "thcs.js")


def slug(s):
    s = s.lower()
    for a, b in [("đ", "d")]:
        s = s.replace(a, b)
    import unicodedata
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def parse(text):
    tests, t, sec, instr, img = [], None, None, None, None
    for raw in text.splitlines():
        line = raw.rstrip()
        if line.startswith("=== "):
            f = [x.strip() for x in line[4:].split("|")]
            school, de, mins, level, desc = f[:5]
            t = {"id": "t-" + slug(school + "-" + de), "type": "thpt", "vol": school, "level": level,
                 "title": f"{school} · {de}", "minutes": int(mins), "builtin": True, "desc": desc,
                 "sections": [], "_nums": []}
            if len(f) > 5 and f[5]:
                t["cat"] = f[5]
            tests.append(t); sec = None; continue
        if line.startswith("## "):
            sec = {"title": line[3:].strip(), "passage": "", "questions": []}
            t["sections"].append(sec); continue
        if sec is None:
            continue
        if line.startswith("> "):
            instr = (instr + "\n" if instr else "") + line[2:]; continue
        if line.startswith("@img "):
            img = line[5:].strip(); continue
        m = re.match(r"^m (\d+) \| (.*)$", line)
        if m:
            n = int(m.group(1))
            parts = [p.strip() for p in m.group(2).split(" | ")]
            q, opts, ans = parts[0].replace("\\n", "\n"), [o.strip() for o in parts[1].split(";;")], parts[2]
            if instr:
                q = instr + "\n" + q; instr = None
            o = {"t": "mc", "q": q, "o": opts, "a": ord(ans) - 65}
            if len(parts) > 3 and parts[3]:
                o["e"] = parts[3]
            if img:
                o["img"] = img; img = None
            assert 0 <= o["a"] < len(opts), (t["title"], n)
            sec["questions"].append(o); t["_nums"].append(n)
            continue
        sec["passage"] += ("\n" if sec["passage"] else "") + line
    for t in tests:
        nums = t.pop("_nums")
        off = nums[0] - 1
        assert nums == list(range(nums[0], nums[0] + len(nums))), (t["title"], nums)
        fix = lambda s: re.sub(r"\((\d{1,2})\)", lambda m: f"({int(m.group(1)) - off})" if int(m.group(1)) in nums else m.group(0), s)
        for s in t["sections"]:
            s["passage"] = fix(s["passage"].strip())
            for q in s["questions"]:
                q["q"] = fix(re.sub(r"Question (\d+)", lambda m: f"câu {int(m.group(1)) - off}", q["q"]))
    return tests


def main():
    tests = []
    for f in sorted(glob.glob(os.path.join(SRC, "*.txt"))):
        tests += parse(open(f, encoding="utf-8").read())
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("/* Đề tiếng Anh THCS – sinh tự động từ tools/thcs_src bằng tools/build_thcs.py */\n")
        fh.write("window.THCS_DATA=" + json.dumps(tests, ensure_ascii=False, separators=(",", ":")) + ";\n")
    print(len(tests), "tests,", sum(len(s["questions"]) for t in tests for s in t["sections"]), "questions")


if __name__ == "__main__":
    main()
