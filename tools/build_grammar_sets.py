# Bài luyện riêng cho từng chủ điểm ngữ pháp -> data/thcs/grammar_sets.js
# Chạy: python3 tools/build_grammar_sets.py
# Mỗi bài: 10 câu trắc nghiệm (mc) + 10 câu điền (fill).
# mc: (câu, [phương án], chỉ số đáp án, giải thích)
# fill: (câu, "đáp án 1|đáp án 2", giải thích). Dạng viết tắt / viết đầy đủ được tự thêm.
import json, os, re

E3 = 'Chủ ngữ ngôi 3 số ít (he/she/it/danh từ số ít)'

PRESENT_SIMPLE = [
 # ---------- Bài 1 ----------
 ([
  ("Bob always ___ tea in the morning.", ["drink", "drinks", "drinking", "is drink"], 1, f"{E3} → V-s: drinks. 'always' là dấu hiệu thì hiện tại đơn."),
  ("What ___ she like?", ["do", "does", "is", "are"], 1, "Câu hỏi Wh với động từ thường, chủ ngữ 'she' → What does she like?"),
  ("My sister ___ play tennis.", ["don't", "doesn't", "isn't", "not"], 1, "Phủ định với động từ thường, chủ ngữ số ít 'my sister' → doesn't + V nguyên mẫu."),
  ("They often ___ their grandparents at weekends.", ["visit", "visits", "visiting", "are visit"], 0, "Chủ ngữ 'they' (số nhiều) → động từ giữ nguyên: visit."),
  ("I ___ in a café now.", ["am", "is", "are", "be"], 0, "Động từ 'be' với 'I' → am."),
  ("___ she a singer?", ["Does", "Do", "Is", "Are"], 2, "Câu có danh từ 'a singer', không có động từ thường → dùng 'be': Is she a singer?"),
  ("Julie ___ French at school.", ["studys", "studies", "studyes", "study"], 1, "Phụ âm + y → đổi y thành i rồi thêm -es: study → studies."),
  ("___ you speak English?", ["Does", "Do", "Are", "Is"], 1, "Câu hỏi Yes/No với động từ thường 'speak', chủ ngữ 'you' → Do you speak...?"),
  ("Lucy ___ her hair every day.", ["washs", "washes", "wash", "washies"], 1, "Động từ tận cùng -sh → thêm -es: wash → washes."),
  ("Where ___ your parents come from?", ["does", "do", "are", "is"], 1, "Chủ ngữ 'your parents' số nhiều + động từ thường 'come' → do."),
 ], [
  ("He _____ (drive) to work every day.", "drives", f"{E3} → drives. 'every day' là dấu hiệu thì hiện tại đơn."),
  ("I _____ (not / think) you're right.", "don't think", "Phủ định với 'I' → don't + V nguyên mẫu: don't think."),
  ("_____ (we / have) enough time?", "Do we have", "Câu hỏi Yes/No, chủ ngữ 'we' → Do we have...?"),
  ("She _____ (catch) a cold every winter.", "catches", "Động từ tận cùng -ch → thêm -es: catch → catches."),
  ("It _____ (not / be) cold today.", "isn't|'s not", "Phủ định của 'be' với 'it' → isn't (is not)."),
  ("Where _____ (Harry / study)?", "does Harry study", "Câu hỏi Wh, chủ ngữ 'Harry' số ít → Where does Harry study? Sau does động từ trở về nguyên mẫu."),
  ("John never _____ (cry).", "cries", "Phụ âm + y → ies: cry → cries."),
  ("_____ (they / be) on the bus?", "Are they", "Câu hỏi với 'be', chủ ngữ 'they' → Are they...?"),
  ("How often _____ (she / go) to the cinema?", "does she go", "Câu hỏi Wh, chủ ngữ 'she' → How often does she go...?"),
  ("They _____ (not / like) vegetables.", "don't like", "Phủ định, chủ ngữ 'they' → don't like."),
 ]),
 # ---------- Bài 2 ----------
 ([
  ("We sometimes ___ to the ice rink.", ["go", "goes", "going", "are go"], 0, "Chủ ngữ 'we' → động từ nguyên mẫu: go."),
  ("He ___ a cup of coffee every morning.", ["buies", "buys", "buyes", "buy"], 1, "Nguyên âm + y → chỉ thêm -s: buy → buys."),
  ("___ you want to go home?", ["Do", "Does", "Are", "Is"], 0, "Câu hỏi Yes/No với động từ thường 'want', chủ ngữ 'you' → Do."),
  ("I ___ watch television after school.", ["doesn't", "don't", "am not", "not"], 1, "Phủ định với 'I' + động từ thường → don't watch."),
  ("We ___ from Portugal.", ["is", "am", "are", "be"], 2, "'be' với 'we' → are."),
  ("Luke ___ hard to be polite.", ["trys", "tries", "tryes", "try"], 1, "Phụ âm + y → ies: try → tries."),
  ("How many children ___ you have?", ["does", "do", "are", "have"], 1, "Câu hỏi Wh, chủ ngữ 'you' + động từ thường 'have' → do."),
  ("Why ___ he in France?", ["does", "do", "is", "are"], 2, "Câu không có động từ thường ('in France' là cụm giới từ) → dùng 'be': Why is he in France?"),
  ("\"Does Tom go to school by bus?\" – \"No, he ___.\"", ["don't", "doesn't", "isn't", "does"], 1, "Câu trả lời ngắn lặp lại trợ động từ của câu hỏi: Does... ? → No, he doesn't."),
  ("Choose the correct sentence.", ["She don't like coffee.", "She doesn't likes coffee.", "She doesn't like coffee.", "She not like coffee."], 2, "she → doesn't + V nguyên mẫu (không thêm -s sau doesn't)."),
 ], [
  ("She _____ (play) tennis every Sunday.", "plays", "Nguyên âm + y → thêm -s: play → plays."),
  ("They _____ (go) to the cinema every Wednesday.", "go", "Chủ ngữ 'they' → giữ nguyên: go."),
  ("_____ (she / play) tennis every week?", "Does she play", "Câu hỏi Yes/No, chủ ngữ 'she' → Does she play...?"),
  ("You _____ (find) the weather here cold.", "find", "Chủ ngữ 'you' → giữ nguyên: find."),
  ("We _____ (not / be) late.", "aren't|'re not", "Phủ định của 'be' với 'we' → aren't (are not)."),
  ("_____ (he / know) how to play the violin?", "Does he know", "Câu hỏi Yes/No, chủ ngữ 'he' → Does he know...?"),
  ("What time _____ (the film / start)?", "does the film start", "Chủ ngữ 'the film' số ít → What time does the film start?"),
  ("She _____ (not / sleep) late at the weekends.", "doesn't sleep", "Phủ định, chủ ngữ 'she' → doesn't sleep."),
  ("Lucy _____ (ride) her bicycle to work.", "rides", f"{E3} → rides."),
  ("Who _____ (she / meet) on Saturdays?", "does she meet", "Câu hỏi Wh, chủ ngữ 'she' → Who does she meet...?"),
 ]),
 # ---------- Bài 3 ----------
 ([
  ("She ___ going swimming.", ["enjoies", "enjoys", "enjoyes", "enjoy"], 1, "Nguyên âm + y → thêm -s: enjoy → enjoys."),
  ("___ they wear suits to work?", ["Does", "Do", "Are", "Is"], 1, "Chủ ngữ 'they' + động từ thường 'wear' → Do they wear...?"),
  ("He ___ say much.", ["don't", "doesn't", "isn't", "not"], 1, "Phủ định, chủ ngữ 'he' → doesn't say."),
  ("When ___ she study?", ["do", "does", "is", "are"], 1, "Câu hỏi Wh, chủ ngữ 'she' → When does she study?"),
  ("___ it foggy today?", ["Does", "Do", "Is", "Are"], 2, "'foggy' là tính từ → dùng 'be': Is it foggy today?"),
  ("The plane ___ low over the airport.", ["flys", "flies", "flyes", "fly"], 1, "Phụ âm + y → ies: fly → flies."),
  ("They ___ win at tennis.", ["doesn't", "don't", "aren't", "isn't"], 1, "Phủ định, chủ ngữ 'they' + động từ thường → don't win."),
  ("He ___ an accountant.", ["isn't", "doesn't", "don't", "aren't"], 0, "Theo sau là danh từ 'an accountant' → dùng 'be': He isn't an accountant."),
  ("\"Do they like swimming?\" – \"Yes, they ___.\"", ["are", "does", "do", "like"], 2, "Câu hỏi bắt đầu bằng Do → trả lời ngắn: Yes, they do."),
  ("Choose the correct question.", ["Where does Alicia works?", "Where Alicia works?", "Where does Alicia work?", "Where do Alicia work?"], 2, "Wh + does + S (số ít) + V nguyên mẫu → Where does Alicia work?"),
 ], [
  ("My mother always _____ (say) that love is more important than money.", "says", "Nguyên âm + y → thêm -s: say → says."),
  ("She _____ (know) a lot about cooking.", "knows", f"{E3} → knows."),
  ("_____ (she / meet) her brother every week?", "Does she meet", "Câu hỏi Yes/No, chủ ngữ 'she' → Does she meet...?"),
  ("I _____ (not / leave) work on time very often.", "don't leave", "Phủ định với 'I' → don't leave."),
  ("Where _____ (you / be)?", "are you", "Câu hỏi với 'be', chủ ngữ 'you' → Where are you?"),
  ("What _____ (they / usually / cook)?", "do they usually cook", "Wh + do + they + trạng từ tần suất + V: What do they usually cook?"),
  ("He _____ (study) English at a night class.", "studies", "Phụ âm + y → ies: study → studies."),
  ("_____ (the dog / eat) chicken?", "Does the dog eat", "Chủ ngữ 'the dog' số ít → Does the dog eat...?"),
  ("You _____ (not / smoke).", "don't smoke", "Phủ định, chủ ngữ 'you' → don't smoke."),
  ("Why _____ (she / swim) every morning?", "does she swim", "Câu hỏi Wh, chủ ngữ 'she' → Why does she swim...?"),
 ]),
 # ---------- Bài 4 ----------
 ([
  ("I hope Julie ___ the exam.", ["pass", "passs", "passes", "passies"], 2, "Động từ tận cùng -ss → thêm -es: pass → passes."),
  ("___ she live in London?", ["Do", "Does", "Is", "Are"], 1, "Câu hỏi Yes/No, chủ ngữ 'she' + động từ thường 'live' → Does."),
  ("They ___ on the bus.", ["is", "am", "are", "be"], 2, "'be' với 'they' → are."),
  ("How ___ they get to work?", ["does", "do", "are", "is"], 1, "Câu hỏi Wh, chủ ngữ 'they' + động từ thường → do."),
  ("She ___ three daughters.", ["have", "has", "haves", "having"], 1, "have với ngôi 3 số ít → has (bất quy tắc)."),
  ("I ___ believe you.", ["doesn't", "don't", "am not", "not"], 1, "Phủ định với 'I' + động từ thường → don't believe."),
  ("Where ___ she live?", ["do", "does", "is", "are"], 1, "Câu hỏi Wh, chủ ngữ 'she' → Where does she live?"),
  ("___ you understand the question?", ["Does", "Do", "Are", "Is"], 1, "Chủ ngữ 'you' + động từ thường 'understand' → Do."),
  ("My brother ___ TV every evening.", ["watchs", "watches", "watch", "watchies"], 1, "Động từ tận cùng -ch → thêm -es: watch → watches."),
  ("Choose the correct sentence.", ["It snow here in winter.", "It snows here in winter.", "It snowes here in winter.", "It is snow here in winter."], 1, "Chủ ngữ 'it' → V-s: snows. Không dùng 'is' cùng động từ thường."),
 ], [
  ("My father _____ (fix) cars in a garage.", "fixes", "Động từ tận cùng -x → thêm -es: fix → fixes."),
  ("We _____ (make) dinner at the weekends.", "make", "Chủ ngữ 'we' → giữ nguyên: make."),
  ("_____ (you / own) a car?", "Do you own", "Câu hỏi Yes/No, chủ ngữ 'you' → Do you own...?"),
  ("She _____ (not / want) to go to the cinema.", "doesn't want", "Phủ định, chủ ngữ 'she' → doesn't want."),
  ("She _____ (be) my sister.", "is|'s", "'be' với 'she' → is."),
  ("What _____ (Lucy / do) at the weekends?", "does Lucy do", "Chủ ngữ 'Lucy' số ít → What does Lucy do...? (do đầu tiên là trợ động từ 'does', do thứ hai là động từ chính)."),
  ("_____ (John / come) from New Zealand?", "Does John come", "Chủ ngữ 'John' số ít → Does John come...?"),
  ("They _____ (not / work) late on Fridays.", "don't work", "Phủ định, chủ ngữ 'they' → don't work."),
  ("How much _____ (this / cost)?", "does this cost", "Chủ ngữ 'this' số ít → How much does this cost?"),
  ("The baby _____ (cry) when she is hungry.", "cries", "Phụ âm + y → ies: cry → cries."),
 ]),
 # ---------- Bài 5 ----------
 ([
  ("She ___ about her holidays often.", ["think", "thinks", "thinkes", "thinking"], 1, f"{E3} → thinks."),
  ("___ David want some coffee?", ["Do", "Does", "Is", "Are"], 1, "Chủ ngữ 'David' số ít + động từ thường → Does David want...?"),
  ("We ___ believe the Prime Minister.", ["doesn't", "don't", "aren't", "not"], 1, "Phủ định, chủ ngữ 'we' + động từ thường → don't believe."),
  ("What ___ this machine do?", ["do", "does", "is", "are"], 1, "Chủ ngữ 'this machine' số ít → What does this machine do?"),
  ("I ___ a student.", ["is", "are", "am", "be"], 2, "'be' với 'I' → am."),
  ("My little brother ___ his homework after dinner.", ["do", "dos", "does", "doing"], 2, "Động từ tận cùng -o → thêm -es: do → does."),
  ("___ they hate studying?", ["Does", "Do", "Are", "Is"], 1, "Chủ ngữ 'they' + động từ thường 'hate' → Do."),
  ("___ you tired?", ["Do", "Does", "Are", "Is"], 2, "'tired' là tính từ → dùng 'be': Are you tired?"),
  ("\"Does he play tennis on Saturdays?\" – \"Yes, he ___.\"", ["is", "do", "plays", "does"], 3, "Câu hỏi bắt đầu bằng Does → trả lời ngắn: Yes, he does."),
  ("Choose the correct question.", ["How often you study English?", "How often do you study English?", "How often does you study English?", "How often are you study English?"], 1, "Wh + do + you + V nguyên mẫu → How often do you study English?"),
 ], [
  ("He _____ (carry) a heavy bag to school every day.", "carries", "Phụ âm + y → ies: carry → carries."),
  ("I _____ (like) trying new kinds of food.", "like", "Chủ ngữ 'I' → giữ nguyên: like."),
  ("_____ (Lucy / study) History?", "Does Lucy study", "Chủ ngữ 'Lucy' số ít → Does Lucy study...?"),
  ("He _____ (not / read) the newspaper.", "doesn't read", "Phủ định, chủ ngữ 'he' → doesn't read."),
  ("_____ (we / be) late?", "Are we", "Câu hỏi với 'be', chủ ngữ 'we' → Are we late?"),
  ("How long _____ (it / take) from London to Paris?", "does it take", "Chủ ngữ 'it' → How long does it take...?"),
  ("She _____ (mix) the eggs and flour in a big bowl.", "mixes", "Động từ tận cùng -x → thêm -es: mix → mixes."),
  ("_____ (they / write) e-mails every day?", "Do they write", "Câu hỏi Yes/No, chủ ngữ 'they' → Do they write...?"),
  ("My parents _____ (not / be) at home now.", "aren't|'re not", "Phủ định của 'be' với chủ ngữ số nhiều → aren't (are not)."),
  ("What sports _____ (Lucy / like)?", "does Lucy like", "Chủ ngữ 'Lucy' số ít → What sports does Lucy like?"),
 ]),
 # ---------- Bài 6 ----------
 ([
  ("My dad ___ to work by car.", ["goes", "gos", "go", "going"], 0, "Động từ tận cùng -o → thêm -es: go → goes."),
  ("___ he eat rice often?", ["Do", "Does", "Is", "Are"], 1, "Chủ ngữ 'he' + động từ thường 'eat' → Does."),
  ("Tom and Anna ___ in the same class.", ["is", "am", "are", "be"], 2, "Hai người (Tom and Anna) → số nhiều → are."),
  ("She ___ walk to school.", ["don't", "doesn't", "isn't", "not"], 1, "Phủ định, chủ ngữ 'she' → doesn't walk."),
  ("What ___ you buy in the supermarket?", ["does", "do", "are", "is"], 1, "Chủ ngữ 'you' + động từ thường → do."),
  ("The museum ___ at 9 a.m. every day.", ["open", "opens", "openes", "opening"], 1, "Lịch trình cố định, chủ ngữ số ít → opens."),
  ("___ your sister a doctor?", ["Does", "Do", "Is", "Are"], 2, "Theo sau là danh từ 'a doctor' → dùng 'be': Is your sister a doctor?"),
  ("We ___ have English on Mondays.", ["doesn't", "don't", "aren't", "isn't"], 1, "Phủ định, chủ ngữ 'we' + động từ thường → don't have."),
  ("Water ___ at 100 degrees Celsius.", ["boil", "boils", "boiles", "boiling"], 1, "Sự thật hiển nhiên, chủ ngữ 'water' (không đếm được, số ít) → boils."),
  ("Choose the correct sentence.", ["He don't go out much.", "He doesn't goes out much.", "He doesn't go out much.", "He isn't go out much."], 2, "he → doesn't + V nguyên mẫu: He doesn't go out much."),
 ], [
  ("My aunt _____ (fly) to Hanoi twice a year.", "flies", "Phụ âm + y → ies: fly → flies."),
  ("We _____ (take) the bus often.", "take", "Chủ ngữ 'we' → giữ nguyên: take."),
  ("_____ (you / drink) tea every morning?", "Do you drink", "Câu hỏi Yes/No, chủ ngữ 'you' → Do you drink...?"),
  ("I _____ (not / play) the piano often.", "don't play", "Phủ định với 'I' → don't play."),
  ("Why _____ (he / be) late again?", "is he", "Câu hỏi với 'be', chủ ngữ 'he' → Why is he late again?"),
  ("Where _____ (you / play) tennis?", "do you play", "Câu hỏi Wh, chủ ngữ 'you' → Where do you play tennis?"),
  ("Mr Brown _____ (relax) in the garden on Sundays.", "relaxes", "Động từ tận cùng -x → thêm -es: relax → relaxes."),
  ("_____ (she / work) in an office?", "Does she work", "Câu hỏi Yes/No, chủ ngữ 'she' → Does she work...?"),
  ("My brother _____ (not / like) animals.", "doesn't like", "Phủ định, chủ ngữ số ít 'my brother' → doesn't like."),
  ("How _____ (he / travel) to work?", "does he travel", "Câu hỏi Wh, chủ ngữ 'he' → How does he travel...?"),
 ]),
 # ---------- Bài 7 ----------
 ([
  ("The sun ___ in the east.", ["rise", "rises", "rising", "is rise"], 1, "Sự thật hiển nhiên, chủ ngữ 'the sun' số ít → rises."),
  ("___ you go shopping at the weekend?", ["Does", "Do", "Are", "Is"], 1, "Chủ ngữ 'you' + động từ thường 'go' → Do."),
  ("Our teacher ___ angry today.", ["are", "am", "is", "be"], 2, "'angry' là tính từ, chủ ngữ số ít → is."),
  ("Where ___ John come from?", ["do", "does", "is", "are"], 1, "Chủ ngữ 'John' số ít + động từ thường 'come' → does."),
  ("Mai ___ her grandparents every Sunday.", ["visit", "visits", "visites", "visiting"], 1, f"{E3} → visits."),
  ("I ___ go to bed late on weekdays.", ["doesn't", "don't", "am not", "not"], 1, "Phủ định với 'I' + động từ thường → don't go."),
  ("___ the train leave at 7 a.m.?", ["Do", "Does", "Is", "Are"], 1, "Lịch trình, chủ ngữ 'the train' số ít + động từ thường → Does."),
  ("My friends ___ at school today.", ["isn't", "aren't", "don't", "doesn't"], 1, "'at school' là cụm giới từ → dùng 'be'; chủ ngữ số nhiều → aren't."),
  ("\"Are you from Viet Nam?\" – \"Yes, I ___.\"", ["do", "am", "is", "are"], 1, "Câu hỏi với 'be' (Are you...?) → trả lời: Yes, I am."),
  ("Choose the correct question.", ["What do your father do?", "What does your father does?", "What does your father do?", "What your father does?"], 2, "Wh + does + S (số ít) + V nguyên mẫu → What does your father do?"),
 ], [
  ("She _____ (watch) the news but she doesn't watch soap operas.", "watches", "Động từ tận cùng -ch → thêm -es: watch → watches."),
  ("They _____ (think) it's a good idea.", "think", "Chủ ngữ 'they' → giữ nguyên: think."),
  ("_____ (you / like) going to restaurants?", "Do you like", "Câu hỏi Yes/No, chủ ngữ 'you' → Do you like...?"),
  ("Tom _____ (not / go) to school by bus.", "doesn't go", "Phủ định, chủ ngữ 'Tom' → doesn't go."),
  ("_____ (your parents / be) at work now?", "Are your parents", "Câu hỏi với 'be', chủ ngữ số nhiều → Are your parents...?"),
  ("When _____ (you / go) to a football match?", "do you go", "Câu hỏi Wh, chủ ngữ 'you' → When do you go...?"),
  ("Linda _____ (brush) her teeth twice a day.", "brushes", "Động từ tận cùng -sh → thêm -es: brush → brushes."),
  ("_____ (he / teach) in a school?", "Does he teach", "Câu hỏi Yes/No, chủ ngữ 'he' → Does he teach...?"),
  ("I _____ (not / be) hungry.", "am not|'m not", "Phủ định của 'be' với 'I' → am not ('m not). Không có dạng 'amn't'."),
  ("What _____ (we / need)?", "do we need", "Câu hỏi Wh, chủ ngữ 'we' → What do we need?"),
 ]),
]

FULL = [("don't", "do not"), ("doesn't", "does not"), ("isn't", "is not"), ("aren't", "are not"), ("'m not", "am not"), ("'s not", "is not"), ("'re not", "are not")]


def variants(ans):
    out = []
    for a in ans.split('|'):
        for x in [a] + [a.replace(s, l) for s, l in FULL if s in a]:
            x = x.replace('’', "'")
            if x not in out:
                out.append(x)
    return out


def build(sets, key, name):
    tests = []
    for i, (mc, fill) in enumerate(sets, 1):
        assert len(mc) == 10 and len(fill) == 10, (key, i)
        mq = [{"t": "mc", "q": q, "o": o, "a": a, "e": e} for q, o, a, e in mc]
        fq = [{"t": "fill", "q": q, "a": variants(a), "e": e} for q, a, e in fill]
        tests.append({"title": f"Bài {i}", "sections": [
            {"title": "Phần 1 · Chọn đáp án đúng", "passage": "", "questions": mq},
            {"title": "Phần 2 · Điền dạng đúng của động từ trong ngoặc", "passage": "", "questions": fq},
        ]})
    return tests


def main():
    data = {"present-simple": build(PRESENT_SIMPLE, "present-simple", "Thì hiện tại đơn")}
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    out = os.path.join(root, "data", "thcs", "grammar_sets.js")
    with open(out, "w", encoding="utf-8") as f:
        f.write("/* Bài luyện riêng theo chủ điểm ngữ pháp. Tạo bằng tools/build_grammar_sets.py, đừng sửa tay. */\n")
        f.write("window.GRAM_SETS=" + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n")
    print(out, sum(len(v) for v in data.values()), "bài")


if __name__ == "__main__":
    main()
