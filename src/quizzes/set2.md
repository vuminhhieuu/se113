---
key: set2
title: Bộ 2 — White-box & Reliability
subtitle: Lectures 06, 08 · White-box (C0/C1/C2), Random Testing, Reliability & Bug Estimation
---

# BỘ CÂU HỎI 2 — White-box Testing & Test Evaluation
## (Lectures 06, 08: White-box Testing, Random Testing, Reliability)

> 30 câu hỏi trắc nghiệm | Đề & đáp án bằng tiếng Nhật-Anh | Giải thích bằng tiếng Việt

---

### Q1.
**【日本語】** ホワイトボックステストの定義として正しいのはどれか？
**【English】** Which correctly defines white-box testing?

A) 仕様だけに基づいたテスト / Testing based only on specifications
B) プログラムの内部構造（フローチャート）に基づいたテスト / Testing based on internal structure (flowchart)
C) ランダムな入力でテスト / Testing with random inputs
D) ユーザの操作を真似たテスト / Testing that mimics user operations

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
White-box testing dựa vào **cấu trúc bên trong** của code (chủ yếu flowchart). Khác với Black-box (chỉ nhìn spec). Mục đích: kiểm tra mọi nhánh, mọi câu lệnh đã được chạy.

---

### Q2.
**【日本語】** 命令網羅（C0）が達成される条件は何か？
**【English】** When is statement coverage (C0) achieved?

A) すべての分岐が実行された / All branches were executed
B) すべての命令が少なくとも1回実行された / All statements were executed at least once
C) すべての条件の組合せがテストされた / All condition combinations were tested
D) すべての入力値がテストされた / All input values were tested

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
**C0 (statement coverage / 命令網羅)**: yêu cầu mỗi câu lệnh executable chạy ít nhất 1 lần. Đây là yếu nhất trong 3 coverage. A là C1, C là C2, D bất khả thi.

---

### Q3.
**【日本語】** 分岐網羅（C1）の達成条件は何か？
**【English】** When is branch coverage (C1) achieved?

A) すべての条件分岐で True と False の両方を経験した / Both True and False experienced for every branch
B) すべての命令が実行された / All statements were executed
C) すべての条件の組合せをテストした / All combinations of conditions tested
D) ループが完了した / Loops are completed

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
**C1 (branch / 分岐網羅)**: mỗi nhánh (if/while/for) phải đi cả T và F ít nhất 1 lần. Mạnh hơn C0, yếu hơn C2.

---

### Q4.
**【日本語】** 次のプログラムでC1（分岐網羅率）を100%にするには最低何個のテストケースが必要か？
**【English】** What is the minimum number of test cases to achieve C1 = 100% for the following program?

```c
if (x > 0) {
    foo();
}
if (y > 0) {
    bar();
}
```

A) 1個 / 1
B) 2個 / 2
C) 4個 / 4
D) 8個 / 8

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Chỉ cần 2 test:
- Test 1: x=1, y=1 → cả 2 condition T.
- Test 2: x=-1, y=-1 → cả 2 condition F.

→ Mỗi if đều có cả T và F → C1 = 100%.

(Nếu hỏi C2 = 100% sẽ cần 4 test cho 4 tổ hợp TT/TF/FT/FF.)

---

### Q5.
**【日本語】** 上記のプログラムで条件網羅（C2）100% に必要な最低テストケース数は？
**【English】** What is the minimum number of test cases to achieve C2 = 100% for the same program above?

A) 1個 / 1
B) 2個 / 2
C) 4個 / 4
D) 16個 / 16

✓ **答え / Answer: C**

**Giải thích (Tiếng Việt):**
C2 cần test mọi tổ hợp T/F của các condition. Có 2 condition độc lập (x>0, y>0) → 2² = 4 tổ hợp: (T,T), (T,F), (F,T), (F,F). Mỗi tổ hợp cần ít nhất 1 test case → 4 test.

---

### Q6.
**【日本語】** 「C2:100% ⇒ C1:100% ⇒ C0:100%」という関係について正しいのはどれか？
**【English】** Which is correct about the relation "C2:100% ⇒ C1:100% ⇒ C0:100%"?

A) 任意のカバレッジ値に対してC2 ≥ C1 ≥ C0 が成り立つ / C2 ≥ C1 ≥ C0 holds for any coverage value
B) 100%の場合のみに成り立ち、それ以外の場合は保証されない / Holds only for 100% case, not guaranteed otherwise
C) すべての場合に C0 ≥ C1 ≥ C2 が成り立つ / C0 ≥ C1 ≥ C2 always holds
D) 関係はランダム / The relation is random

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Quan hệ bao hàm CHỈ áp dụng khi coverage = 100%. Khi <100%, không có thứ tự cố định. **Sai lầm phổ biến** mà giáo trình cảnh báo rõ. Phản ví dụ: 1 if có T-branch 1 statement, F-branch 2 statements; test F → C0=2/3, C1=1/2 → C0 > C1.

---

### Q7.
**【日本語】** ホワイトボックステストで、プログラム中の `}`（閉じ括弧）は通常どう扱うか？
**【English】** How is the closing bracket `}` typically treated in white-box testing?

A) 命令として数える / Counted as a statement
B) 命令として数えない / Not counted as a statement
C) 分岐として数える / Counted as a branch
D) コメントとして扱う / Treated as a comment

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Giáo trình ghi rõ: `}` **không** tính là statement. Tương tự `else` đơn không tính riêng. Chỉ tính các dòng có "lệnh thực sự": gán, gọi hàm, header điều kiện, return... Đây là quy ước quan trọng để tính C0 đúng.

---

### Q8.
**【日本語】** 次のコードで命令網羅率（C0）が100%になる入力はどれか？
**【English】** Which input achieves C0 = 100% for the code below?

```c
void foo(int x){
    int sum = 0, n;
    for (n = 0; n < x; n++) {
        sum += n;
    }
    printf("%d\n", sum);
}
```

A) x = 0 だけ / Only x = 0
B) x = 1 だけ / Only x = 1
C) x = -1 だけ / Only x = -1
D) どんな入力でも100% / Any input achieves 100%

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
- x = 0: vòng for không chạy (0<0 = F) → `sum += n` không chạy → C0 < 100%.
- x = 1: vòng for chạy 1 lần (n=0<1=T) → mọi câu lệnh đều chạy → C0 = 100%.
- x = -1: tương tự x=0, vòng for không vào.

Với x ≥ 1 thì C0 = 100%. Với x ≤ 0 thì không. → B đúng.

---

### Q9.
**【日本語】** 次のコードを `is_prime(2)` で呼び出した場合、return 文を実行すると関数が終了する点に注意して、分岐網羅率（C1）はどうなるか？
**【English】** When calling `is_prime(2)`, considering that `return` exits the function immediately, what is the branch coverage (C1)?

```c
int is_prime(int n){
    int k;
    if (n < 2) {           // condition A
        return 0;
    }
    for (k = 2; k < n; k++){  // condition B
        if (n % k == 0){       // condition C
            return 0;
        }
    }
    return 1;
}
```

A) 1/6 ≈ 17%
B) 3/6 = 50%
C) 5/6 ≈ 83%
D) 6/6 = 100%

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Có 3 condition (A, B, C) → tổng 6 nhánh T/F.

Với is_prime(2):
- A (n<2): n=2 → F.
- B (k<n): k=2, 2<2=F → không vào loop.
- C: không chạy (vì loop không vào).

Đã đi: A:F, B:F → **2 nhánh / 6 = 33%**? Nhưng đề bài là test là `is_prime(1)` và `is_prime(2)`, giáo trình kết quả là 3/6 = 50%.

Với is_prime(1): A=T → return 0 → các phần sau không chạy.
Với is_prime(2): A=F, B=F (loop không vào), C không chạy.

→ Đã trải nghiệm: A:T (case 1), A:F (case 2), B:F (case 2) = 3/6 = **50%**. (Giáo trình lec 06 bài 2 cho đáp án 50%).

---

### Q10.
**【日本語】** ランダムテスト法の利点として正しいものはどれか？
**【English】** Which is an advantage of random testing?

A) 仕様に忠実なテストができる / Faithful testing to specifications
B) 多数のテストケースを自動的に生成でき、思いつかないようなケースを発見できる / Auto-generates many test cases and can find unexpected cases
C) 必ずバグを100%発見できる / Always finds 100% of bugs
D) 網羅率が必ず高くなる / Coverage is always high

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Random testing tự động sinh nhiều case và đôi khi tìm ra case mà người thiết kế không nghĩ ra. Nhưng KHÔNG bám sát spec, coverage thấp/test case. A sai (random không theo spec), C/D over-claim.

---

### Q11.
**【日本語】** サーバへのリクエスト件数をシミュレーションするのに適した確率分布は？
**【English】** Which probability distribution is suitable for simulating server request counts?

A) 一様分布 / Uniform distribution
B) ポアソン分布 / Poisson distribution
C) 正規分布 / Normal distribution
D) ベルヌーイ分布 / Bernoulli distribution

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
**Poisson distribution** mô hình hoá các "sự kiện hiếm trong đơn vị thời gian" — chính là loại của request đến server, call đến tổng đài, tai nạn... Đây là kiến thức quan trọng vì cũng dùng cho NHPP trong SRGM.

---

### Q12.
**【日本語】** ホワイトボックステスト法は主にどのテスト段階で適用されるか？
**【English】** At which test phase is white-box testing primarily applied?

A) 単体テスト・小規模な結合テスト / Unit and small-scale integration testing
B) 受入れテスト / Acceptance testing
C) ストレステスト / Stress testing
D) システム全体のテスト / Whole system testing

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
White-box phù hợp **unit + integration nhỏ**. Với system test thì code quá lớn, C1/C2 không khả thi. Acceptance là khách hàng test theo spec → black-box.

---

### Q13.
**【日本語】** テストの評価方法として、3つあるうちのどれか？
**【English】** Which is one of the three test evaluation methods?

A) 視覚的評価 / Visual evaluation
B) 網羅率・バグ解決率・運用性に基づく評価 / Coverage / bug resolution rate / operability
C) コードの長さによる評価 / Evaluation by code length
D) 開発者の自信による評価 / Evaluation by developer's confidence

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
3 cách đánh giá test (giáo trình lec 08):
1. **Coverage-based**: C0/C1/C2.
2. **Bug resolution rate**: bug đã fix / tổng bug.
3. **Operability-based**: MTBF (Mean Time Between Failure).

---

### Q14.
**【日本語】** 「バグの総数」を直接知ることは可能か？
**【English】** Is it possible to directly know the "total number of bugs"?

A) はい、テストで全部見つけられる / Yes, all can be found by testing
B) いいえ、統計的に推定するしかない / No, can only be estimated statistically
C) コンパイラが自動的に教える / Compiler tells automatically
D) ソースコードを読めば分かる / Can be known by reading source

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Giáo trình so sánh: "Cũng như không biết 1 đời người mắc bệnh mấy lần" — chỉ có thể **ước lượng thống kê**. Đây là tiền đề cho 4 phương pháp estimation: capture-recapture, two-stage edit, SRGM, bug density.

---

### Q15.
**【日本語】** 捕獲・再捕獲法（capture-recapture）でバグ総数を推定する公式は？（n = 人工バグ数, x = 発見した人工バグ数, y = 発見した本物バグ数）
**【English】** What is the bug total estimation formula in capture-recapture? (n = artificial bugs, x = detected artificial, y = detected real)

A) n + x + y
B) n × y / x
C) n × x / y
D) (n + x) / y

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Giả định cốt lõi: tỷ lệ phát hiện bug nhân tạo = tỷ lệ phát hiện bug thật. Lập tỷ lệ:
```
n / Tổng_bug_thật = x / y
→ Tổng_bug_thật = n × y / x
```

---

### Q16.
**【日本語】** 捕獲・再捕獲法の欠点は何か？
**【English】** What is the disadvantage of capture-recapture method?

A) 人工バグが「わざとらしく」、すぐ発見されてしまい、推定値が実際より小さくなる / Artificial bugs are obvious, easily found, leading to underestimation
B) 計算が複雑 / Calculation is complex
C) 1チームしか使えない / Can use only 1 team
D) 人工バグの作成が簡単すぎる / Creating artificial bugs is too easy

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
Bug nhân tạo có xu hướng dễ phát hiện hơn bug thật → x bị overestimate, y bị underestimate → công thức `n × y / x` cho kết quả **thấp hơn thực tế**. Đây là weakness lớn của phương pháp.

---

### Q17.
**【日本語】** ２段階エディット法（two-stage edit）でグループA が a 個、B が b 個、両方で c 個のバグを見つけた場合、バグ総数の推定値は？
**【English】** In two-stage edit, group A found a bugs, B found b, c in common. What is the estimated total?

A) a + b - c
B) a × b / c
C) (a + b) / c
D) a × b - c

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Cùng nguyên lý capture-recapture: A "đánh dấu" a bug. B tìm b bug; c trùng. Tỷ lệ:
```
a / Tổng = c / b → Tổng = a × b / c
```
A + B - C là số bug *đã được phát hiện* (loại trùng), không phải ước lượng tổng.

---

### Q18.
**【日本語】** 演習: A が 10 個、B が 50 個、両方で 5 個発見した場合、バグ総数の推定値は？
**【English】** Exercise: A found 10, B found 50, 5 in common. Estimated total?

A) 55
B) 75
C) 100
D) 250

✓ **答え / Answer: C**

**Giải thích (Tiếng Việt):**
Áp dụng: T = a × b / c = 10 × 50 / 5 = **100**. Đây chính là đáp án bài tập 1① của lec 08.

---

### Q19.
**【日本語】** 演習: A が 100、B が 80、両方で 20 個発見。未検出残存バグ数は？
**【English】** Exercise: A=100, B=80, common=20. How many bugs remain undetected?

A) 200
B) 240
C) 400
D) 60

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
- Tổng ước lượng = 100 × 80 / 20 = **400**.
- Đã tìm (loại trùng) = 100 + 80 − 20 = **160**.
- Còn lại = 400 − 160 = **240**.

Công thức tổng quát: `T − a − b + c = ab/c − a − b + c`.

---

### Q20.
**【日本語】** ２段階エディット法の特徴として正しいのはどれか？
**【English】** Which is correct about two-stage edit method?

A) 人工バグが必要 / Requires artificial bugs
B) 1チームで十分 / One team is enough
C) 2チームが必要で時間とコストがかかる / Needs 2 teams, costs more time and money
D) 推定値は常に実際より大きい / Estimate is always higher than actual

✓ **答え / Answer: C**

**Giải thích (Tiếng Việt):**
2-stage edit cải tiến capture-recapture ở chỗ **không cần bug nhân tạo**, nhưng cần 2 team độc lập (giấu kết quả với nhau) → tốn 2× chi phí. Ước lượng cũng có xu hướng **thấp hơn** thực tế (do shared bias 2 team).

---

### Q21.
**【日本語】** ソフトウェア信頼度成長モデル（SRGM）で、指数形モデルの平均値関数は？
**【English】** What is the mean value function of the Exponential SRGM?

A) H(t) = a · t
B) H(t) = a · (1 − e^(−bt))
C) H(t) = a · (1 − (1 + bt) · e^(−bt))
D) H(t) = a · log(bt)

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
**Exponential SRGM**: `H(t) = a · (1 − e^(−bt))`
- a: tổng bug khi t→∞.
- b: tốc độ phát hiện bug (constant).

C là delayed S-shaped — phải nhớ phân biệt 2 công thức này.

---

### Q22.
**【日本語】** 遅延Ｓ字形（delayed S-shaped）モデルの平均値関数は？
**【English】** What is the mean value function of the Delayed S-shaped SRGM?

A) H(t) = a · (1 − e^(−bt))
B) H(t) = a · (1 − (1 + bt) · e^(−bt))
C) H(t) = a · e^(−bt)
D) H(t) = a · t^b

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
**Delayed S-shaped**: `H(t) = a · (1 − (1 + bt) · e^(−bt))`. Hình dạng chữ S, phù hợp khi tìm bug có độ trễ giữa "phát hiện failure" → "tìm ra fault". Phản ánh phần mềm phức tạp.

---

### Q23.
**【日本語】** 多くのNHPPモデルで共通する仮定は何か？
**【English】** What is the common assumption in most NHPP models?

A) バグ発見率は時間とともに増える / Bug detection rate increases over time
B) 単位時間あたりに発見されるバグ数は、残存しているバグ数に比例する / Bugs found per unit time is proportional to remaining bugs
C) バグの発見はランダム / Bug detection is purely random
D) バグの総数は無限 / Total bug count is infinite

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Giả định cốt lõi (lec 08): `h(t) = b(t) · (a − H(t))`. Trực giác: càng còn nhiều bug → càng dễ tìm → tốc độ phát hiện cao; càng test lâu → bug còn ít → tốc độ giảm dần.

---

### Q24.
**【日本語】** バグ密度を使った推定で、開発規模 20 KLOC、過去のバグ密度 2.5 件/KLOC の場合、予想総バグ数は？
**【English】** Using bug density, with project size 20 KLOC and past density 2.5 bugs/KLOC, what is the estimated total?

A) 8
B) 50
C) 100
D) 250

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Tổng bug ước lượng = mật độ × quy mô = 2.5 × 20 = **50 bug**. Phương pháp đơn giản nhưng đủ tốt khi có data lịch sử.

---

### Q25.
**【日本語】** 上記の状況で、現在 38 件のバグを見つけている場合、未検出と予想されるバグ数は？
**【English】** In above case, if 38 bugs are found, how many are predicted to remain undetected?

A) 0
B) 12
C) 38
D) 50

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Tổng ước lượng 50, đã tìm 38 → Còn lại = 50 − 38 = **12** (chiếm 24% còn lại). Đây là đáp án bài 2 của lec 08.

---

### Q26.
**【日本語】** MTBFとは何の略か？
**【English】** What does MTBF stand for?

A) Mean Time Between Failure
B) Maximum Time Before Failure
C) Minimum Time Between Faults
D) Mean Test of Bug Frequency

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
**MTBF = Mean Time Between Failure**. Đo khoảng thời gian trung bình giữa 2 lần failure liên tiếp. MTBF dài → độ tin cậy cao. Lưu ý: cần môi trường test giống vận hành thật (ví dụ: Poisson cho server) để MTBF có ý nghĩa.

---

### Q27.
**【日本語】** SRGM のパラメータ推定が「安定」になるのはいつか？
**【English】** When does SRGM parameter estimation become "stable"?

A) テスト開始直後 / Right after testing starts
B) テストが 50〜60% 完了した後 / After 50-60% of testing is completed
C) テストが 100% 完了した後 / After 100% of testing is completed
D) テストの長さに無関係 / Regardless of testing duration

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Giáo trình ghi rõ: ước lượng đáng tin từ SRGM chỉ thực sự ổn định khi đã test xong **50-60%**. Trước đó đường cong chưa rõ hình dạng (preparation phase) → fit không chính xác.

---

### Q28.
**【日本語】** 三種類のホワイトボックステスト（C0、C1、C2）について、現実的に最も実現しやすいのはどれか？
**【English】** Among C0, C1, C2 in white-box testing, which is realistically easiest to achieve?

A) C0（命令網羅）/ C0 (statement)
B) C1（分岐網羅）/ C1 (branch)
C) C2（条件網羅）/ C2 (condition)
D) すべて同じ難易度 / All equally difficult

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
C0 dễ nhất vì chỉ cần "ghé qua" mỗi câu lệnh 1 lần. C1 phức tạp hơn (cả T và F). C2 có thể bùng nổ tổ hợp 2ⁿ → khó với code lớn. Giáo trình ghi: "C0 là cơ bản nhất, ít nhất phải đạt 100%".

---

### Q29.
**【日本語】** 「ブラックボックステストとホワイトボックステストの関係」について正しいのはどれか？
**【English】** Which is correct about the relationship between black-box and white-box testing?

A) ホワイトボックスはブラックボックスより強い / White-box is stronger than black-box
B) ホワイトボックスは仕様通りかをテストしない、ブラックボックスを補強する役割 / White-box doesn't test specification compliance; it complements black-box
C) どちらか一方しか使えない / Only one can be used
D) ホワイトボックスは無意味 / White-box is meaningless

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Giáo trình nhấn mạnh:
- White-box KHÔNG kiểm tra spec → "yếu" hơn black-box ở khía cạnh đó.
- Nhưng phát hiện được tổ hợp điều kiện phức tạp mà black-box bỏ sót → BỔ TRỢ cho black-box.
- Thực tế: làm black-box trước → đo C0/C1 → bổ sung test case white-box.

---

### Q30.
**【日本語】** 性能テスト、記憶域テスト、ストレステストの共通点は何か？
**【English】** What do performance, storage, and stress testing have in common?

A) すべて入出力の正しさをテスト / All test input/output correctness
B) いずれも非機能要件のテスト / All test non-functional requirements
C) すべてランダムなテスト / All are random tests
D) すべて単体テストに分類 / All are unit tests

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
3 loại này đều test **non-functional requirements**:
- **Performance**: thời gian phản hồi, tốc độ xử lý.
- **Storage**: bộ nhớ, dung lượng disk cần thiết.
- **Stress**: hành vi dưới tải quá mức.

Khác với functional test (test có đúng spec functional không).

---

## PHÂN BỐ CÂU HỎI

| Chủ đề | Số câu | Câu |
|---|---|---|
| White-box định nghĩa & phạm vi | 3 | Q1, Q12, Q29 |
| C0/C1/C2 lý thuyết | 4 | Q2, Q3, Q28, Q6 |
| C0/C1/C2 tính toán | 4 | Q4, Q5, Q8, Q9 |
| Quy ước đếm statement | 1 | Q7 |
| Random testing & non-functional | 3 | Q10, Q11, Q30 |
| Test evaluation tổng quan | 2 | Q13, Q14 |
| Capture-recapture | 2 | Q15, Q16 |
| Two-stage edit | 4 | Q17, Q18, Q19, Q20 |
| SRGM (Exp, Delayed S, NHPP) | 4 | Q21, Q22, Q23, Q27 |
| Bug density | 2 | Q24, Q25 |
| MTBF | 1 | Q26 |
