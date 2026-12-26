"""Build data/thcs/dangbai.js (THPT › Dạng bài › Ôn thi vào 10) from tools/dangbai_src/*.json.

Sources (đáp án và giải thích đã gộp sẵn vào từng câu):
  short.json   điền từ đoạn ngắn (thông báo, tờ rơi, quảng cáo): [{title, passage, qs:[{o, a, e}]}]
  long.json    điền từ đoạn dài:                                  [{title, passage, qs:[{o, a, e}]}]
  signs.json   biển báo:                                          [{key, q, o, a, e, img?}]
  sapxep.json  sắp xếp câu:                                       [{pre, items:[[label, text]], post, o, a, e, kind}]

Blanks in passages are written "(1) ____" and numbered from 1 inside each passage;
they are renumbered to the question number inside each bài. Each group is cut into
bài of roughly equal size (20–30 câu), 35 phút mỗi bài.

Nhóm 1 (Ngữ âm: 1.1 Phát âm, 1.2 Trọng âm) không nằm ở đây: index.html tự tạo từ
phần Ngữ âm của các đề trong data/thcs/thcs.js (hàm ngamGroups).
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "dangbai_src")
OUT = os.path.join(HERE, "..", "data", "thcs", "dangbai.js")
MINUTES = 35

GROUPS = [
    {"key": "ngan", "num": "2.1", "title": "Điền từ vào đoạn văn ngắn", "src": "short", "size": 25,
     "desc": "Thông báo, tờ rơi, quảng cáo ngắn với 4–6 chỗ trống.",
     "tip": "Đọc cả câu có chỗ trống. Xét từ loại, giới từ đi kèm, mạo từ và collocation (set a goal, take part in, cut down on)."},
    {"key": "dai", "num": "2.2", "title": "Điền từ vào đoạn văn dài", "src": "long", "size": 25,
     "desc": "Đoạn văn 5–6 chỗ trống về ngữ pháp, từ vựng, từ nối.",
     "tip": "Đọc lướt cả đoạn để nắm ý. Với từ nối, xét quan hệ giữa hai vế (nguyên nhân, kết quả, tương phản). Với từ loại, nhìn từ đứng trước và sau chỗ trống."},
    {"key": "bienbao", "num": "3", "title": "Biển báo", "src": "signs", "size": 22,
     "desc": "Chọn câu diễn đạt đúng ý nghĩa của biển báo, ký hiệu hoặc thông báo ngắn.",
     "tip": "Xác định loại biển: tròn viền đỏ là cấm, tam giác là cảnh báo, nền xanh là chỉ dẫn. Đáp án đúng thường diễn đạt lại ý biển bằng từ khác (must, mustn't, not allowed)."},
    {"key": "sapxep", "num": "4", "title": "Sắp xếp câu", "src": "sapxep", "size": 28,
     "desc": "Sắp xếp câu thành hội thoại, đoạn văn hoặc lá thư hoàn chỉnh.",
     "tip": "Hội thoại: câu hỏi đứng trước câu trả lời. Đoạn văn: tìm câu chủ đề, rồi theo từ nối (Firstly, Moreover, However, In conclusion) và đại từ (this, these, they). Thư: lời chào, mục đích, nội dung, lời kết."},
]

CLOZE_Q = "Read the passage and choose the option that best fits each of the numbered blanks."
SIGN_Q = "Look at the sign or notice and choose the correct answer."


def load(name):
    with open(os.path.join(SRC, name + ".json"), encoding="utf8") as f:
        return json.load(f)


def size_of(unit):
    return len(unit["qs"]) if "qs" in unit else 1


def split(units, target):
    """Cut units into n consecutive chunks of nearly equal question count."""
    total = sum(size_of(u) for u in units)
    n = max(1, round(total / target))
    chunks, cur, acc, k = [], [], 0, 1
    for u in units:
        cur.append(u); acc += size_of(u)
        if k < n and acc >= total * k / n:
            chunks.append(cur); cur = []; k += 1
    if cur:
        chunks.append(cur)
    return chunks


def cloze_sections(chunk):
    secs, num = [], 0
    for i, p in enumerate(chunk):
        start = num
        passage = re.sub(r"\((\d+)\)(\s*_+)", lambda m: f"({start + int(m.group(1))}){m.group(2)}", p["passage"])
        qs = []
        for j, q in enumerate(p["qs"], 1):
            num += 1
            qs.append({"t": "mc", "q": (CLOZE_Q + "\n" if j == 1 else "") + f"Blank ({num})",
                       "o": q["o"], "a": q["a"], "e": q["e"]})
        secs.append({"title": p["title"] or f"Passage {i + 1}", "passage": passage, "questions": qs})
    return secs


def sign_sections(chunk):
    qs = []
    for s in chunk:
        q = {"t": "mc", "q": s["q"], "o": s["o"], "a": s["a"], "e": s["e"]}
        if s.get("img"):
            q["img"] = s["img"]
        qs.append(q)
    qs[0]["q"] = SIGN_Q + "\n" + qs[0]["q"]
    return [{"title": "Biển báo và thông báo", "passage": "", "questions": qs}]


def sx_question(s):
    if s["kind"] == "dialogue":
        head = "Choose the best order of the sentences to make a meaningful conversation."
    elif s["pre"] or s["post"]:
        head = "Choose the best order of the sentences to make a meaningful letter."
    else:
        head = "Choose the best order of the sentences to make a meaningful paragraph."
    lines = [head] + s["pre"] + [f"{l}. {t}" for l, t in s["items"]] + s["post"]
    opts = [o.replace("–", " – ") for o in s["o"]]
    return {"t": "mc", "q": "\n".join(lines), "o": opts, "a": s["a"],
            "e": f"Thứ tự đúng: {opts[s['a']]}. {s['e']}"}


def sx_sections(chunk):
    return [{"title": "Sắp xếp câu", "passage": "", "questions": [sx_question(s) for s in chunk]}]


def main():
    out = []
    for g in GROUPS:
        units = load(g["src"])
        make = {"short": cloze_sections, "long": cloze_sections, "signs": sign_sections, "sapxep": sx_sections}[g["src"]]
        tests = []
        for i, chunk in enumerate(split(units, g["size"]), 1):
            secs = make(chunk)
            n = sum(len(s["questions"]) for s in secs)
            tests.append({"id": f"db-{g['key']}-{i}", "type": "thpt", "back": "dang", "virt": True,
                          "level": "Dạng bài · Ôn thi vào 10", "title": f"{g['num']}. {g['title']} · Bài {i}",
                          "minutes": MINUTES, "desc": g["tip"], "sections": secs, "n": n})
        out.append({k: g[k] for k in ("key", "num", "title", "desc", "tip")} | {"tests": tests})
        print(g["num"], g["title"], [t["n"] for t in tests])
    with open(OUT, "w", encoding="utf8") as f:
        f.write("/* Dạng bài ôn thi vào 10 – sinh tự động từ tools/dangbai_src bằng tools/build_dangbai.py */\n")
        f.write("window.DANGBAI_DATA=" + json.dumps(out, ensure_ascii=False, separators=(",", ":")) + ";\n")


if __name__ == "__main__":
    main()
