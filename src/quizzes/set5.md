---
key: set5
title: Bộ 5 — Trilingual Practice (Lec 02-09, 12)
subtitle: 30 câu trắc nghiệm JP–EN bổ sung · Overview, Process, Black-box, White-box, Estimation, XP/TDD, Quality
---

# Bộ 5 — Trilingual Practice (Lec 02-09, 12)
## (30 câu trắc nghiệm JP–EN bổ sung · Overview, Process, Black-box, White-box, Estimation, XP/TDD, Quality)

> 30 câu hỏi trắc nghiệm | Đề & đáp án bằng tiếng Nhật-Anh | Giải thích bằng tiếng Việt

---

### Q1.
**【日本語】** ソフトウェアエンジニアリングにおける『QCD』の『Q』は何を指しますか？
**【English】** What does 'Q' in 'QCD' stand for in software engineering?

A) 品質 (Quality) / Quality
B) 数量 (Quantity) / Quantity
C) 迅速さ (Quickness) / Quickness
D) クエリ (Query) / Query

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
QCD = <b>Quality (品質)</b>, Cost (コスト), Delivery (納期). Q = chất lượng — yếu tố quan trọng nhất. Quantity ≠ Quality.

---

### Q2.
**【日本語】** V字モデル（V-Model）において、『内部設計（詳細設計）』に対応するテスト工程はどれですか？
**【English】** In the V-Model, which testing phase corresponds to 'Internal Design (Detailed Design)'?

A) 単体テスト / Unit Test
B) 結合テスト / Integration Test
C) システムテスト / System Test
D) 受け入れテスト / Acceptance Test

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
V-Model: <b>Internal Design ↔ Integration Test</b> (結合テスト). Detailed Design tương ứng với việc tích hợp module — kiểm tra interface giữa các module.

---

### Q3.
**【日本語】** V字モデルにおいて、『要件分析（仕様定義）』に対応するテスト工程はどれですか？
**【English】** In the V-Model, which testing phase corresponds to 'Requirement Analysis'?

A) 単体テスト / Unit Test
B) 結合テスト / Integration Test
C) システムテスト / System Test
D) 受け入れテスト / Acceptance Test

✓ **答え / Answer: D**

**Giải thích (Tiếng Việt):**
V-Model: <b>Requirement Analysis ↔ Acceptance Test</b> (受け入れテスト). Pha đầu định nghĩa yêu cầu khách hàng → pha cuối khách hàng nghiệm thu.

---

### Q4.
**【日本語】** スパイラルモデルにおいて、各サイクルの実行前に行われる最も特徴的な活動は何ですか？
**【English】** In the Spiral Model, what is the most characteristic activity performed before executing each cycle?

A) テストケースの作成 / Creating test cases
B) リスク分析・評価 / Risk analysis and evaluation
C) コードの自動生成 / Automatic code generation
D) 顧客による承認 / Customer sign-off

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Spiral Model là <b>risk-driven</b>: mỗi vòng có 4 bước, trong đó <b>Risk Analysis</b> (リスク分析) là hoạt động đặc trưng trước khi đi vào pha phát triển.

---

### Q5.
**【日本語】** コードクローン（Code Clone）がプロジェクトにもたらす悪影響として、最も適切なものはどれですか？
**【English】** What negative impact does a Code Clone bring to a software project?

A) コンパイル速度が劇的に向上する / Drastically increases compilation speed
B) バグがあった場合、複数のコピー先すべてを修正する必要があり保守コストが増加する / Tăng chi phí bảo trì vì phải sửa lỗi ở nhiều nơi sao chép
C) 実行時にメモリ使用量が大幅に減少する / Drastically reduces memory consumption
D) プログラムが完全に動作しなくなる / Causes the program to fail to run entirely

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Code Clone (đoạn code copy-paste lặp lại) gây <b>tăng chi phí bảo trì</b>: khi 1 chỗ có bug, phải sửa hết các nơi sao chép, dễ bỏ sót → còn bug.

---

### Q6.
**【日本語】** ソフトウェアの保守フェーズにおいて、仕様書の変更を伴わないバグ修正はどれに該当しますか？
**【English】** In software maintenance, which category does fixing a bug without changing specification belong to?

A) 適応保守 / Adaptive Maintenance
B) 是正保守 / Corrective Maintenance
C) 予防保守 / Preventive Maintenance
D) 完全化保守 / Perfective Maintenance

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Sửa bug được report mà không thay đổi spec = <b>Corrective Maintenance</b> (是正保守). 4 loại theo ISO 14764: Corrective, Adaptive, Preventive, Perfective.

---

### Q7.
**【日本語】** ある入力項目が『10以上99以下の整数』を許容する場合、境界値分析（BVA）で選択すべきテストケースの組み合わせとして最も適切なものはどれですか？
**【English】** If an input field accepts integers from 10 to 99, which combination of values should be chosen for Boundary Value Analysis?

A) 9, 10, 11, 98, 99, 100 / 9, 10, 11, 98, 99, 100
B) 10, 50, 99 / 10, 50, 99
C) 0, 10, 99, 100 / 0, 10, 99, 100
D) 9, 50, 100 / 9, 50, 100

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
BVA test tại <b>biên</b> (10, 99) và <b>ngay sát biên</b> (9, 11, 98, 100). Lý do: lỗi off-by-one (dùng < thay vì ≤) hay xảy ra tại biên.

---

### Q8.
**【日本語】** 境界値分析に関する記述として、最も適切なものはどれですか？
**【English】** Which statement about Boundary Value Analysis is most appropriate?

A) バグは境界値付近で発生しやすいという経験則に基づいている / It is based on the empirical rule that bugs are likely to occur near boundaries
B) ホワイトボックステストの代表的な手法である / It is a representative white-box testing technique
C) 入力データのすべての組み合わせをテストする / It tests all combinations of input data
D) ランダムにテストデータを生成する / It generates test data randomly

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
BVA dựa trên <b>quy luật kinh nghiệm</b>: bug hay xảy ra gần biên do off-by-one. Đây là kỹ thuật <b>black-box</b>, không phải white-box; không test mọi tổ hợp.

---

### Q9.
**【日本語】** 三角形分類問題（Triangle Problem）において、入力された3本の辺の長さがすべて等しい場合に判定される三角形の種類は何ですか？
**【English】** In the Triangle Problem, what type of triangle is determined if all three input side lengths are equal?

A) 不等辺三角形 / Scalene
B) 二等辺三角形 / Isosceles
C) 正三角形 / Equilateral
D) 非三角形 / Not a triangle

✓ **答え / Answer: C**

**Giải thích (Tiếng Việt):**
3 cạnh bằng nhau (a = b = c) → <b>Equilateral</b> (正三角形). Phân loại tam giác: Equilateral / Isosceles / Scalene / Not-a-triangle.

---

### Q10.
**【日本語】** 三角形分類問題において、入力 (1, 2, 3) に対する正しい判定結果はどれですか？
**【English】** In the Triangle Problem, what is the correct classification for inputs (1, 2, 3)?

A) 不等辺三角形 / Scalene
B) 二等辺三角形 / Isosceles
C) 正三角形 / Equilateral
D) 非三角形 / Not a triangle

✓ **答え / Answer: D**

**Giải thích (Tiếng Việt):**
(1, 2, 3): 1 + 2 = 3 không thoả bất đẳng thức tam giác (a+b > c) → <b>Not a triangle</b> (非三角形). Đây là test case kinh điển của Triangle Problem.

---

### Q11.
**【日本語】** テストケース設計において、パラメータが多すぎて全組み合わせが不可能な場合、2因子の組み合わせのみを網羅する手法を何と呼びますか？
**【English】** In test design, when there are too many parameters for exhaustive testing, what is the technique of covering only pairwise interactions called?

A) 単体テスト / Unit test
B) ペアワイズテスト / オールペア法 / Pairwise / All-Pairs Testing
C) ランダムテスト / Random testing
D) 状態遷移テスト / State Transition Testing

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Khi số tham số quá lớn để test exhaustive → dùng <b>Pairwise / All-Pairs Testing</b>: chỉ bao phủ mọi tổ hợp <b>2 yếu tố</b>, giảm số test case mạnh mà vẫn bắt được hầu hết bug tương tác.

---

### Q12.
**【日本語】** テストデータの組み合わせを削減するための直交表において、どのような特性が『直交（orthogonal）』と呼ばれますか？
**【English】** In an orthogonal array used to reduce test combinations, what property is called 'orthogonal'?

A) 任意の2つの列を選んだとき、すべての値のペアが同数回出現する / For any two columns, all value pairs appear an equal number of times
B) すべての値が奇数回出現する / All values appear an odd number of times
C) 対角線上の値がすべて同じである / All values on the diagonal are identical
D) 列の数が行の数と等しい / Number of columns equals number of rows

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
Tính <b>trực giao</b> của bảng = chọn bất kỳ 2 cột nào thì <b>mọi cặp giá trị xuất hiện đồng số lần</b>. Đảm bảo phân bố đều, không thiên lệch.

---

### Q13.
**【日本語】** ソースコード内の『すべての条件分岐の判定結果（真と偽）』を少なくとも1回実行することを要求する網羅基準はどれですか？
**【English】** Which coverage criteria requires every decision outcome (True and False) of conditional branches to be executed at least once?

A) 命令網羅 / Statement coverage (C0)
B) 分岐網羅 / 判定条件網羅 / Branch / Decision coverage (C1)
C) 条件網羅 / Condition coverage (C2)
D) 複数条件網羅 / Multiple Condition Coverage (MCC)

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
<b>C1 = Branch Coverage</b> (分岐網羅): mọi nhánh T/F của <b>quyết định</b> phải đi qua ít nhất 1 lần. Khác C0 (mỗi statement chạy 1 lần) và C2 (mọi tổ hợp condition con).

---

### Q14.
**【日本語】** 網羅率が100%である場合における、C0、C1、C2の包含関係として正しいものはどれですか？
**【English】** Which of the following represents the correct containment relationship among C0, C1, and C2 when coverage is 100%?

A) C0 ⊆ C1 ⊆ C2 / C0 ⊆ C1 ⊆ C2  (C2 ⇒ C1 ⇒ C0)
B) C2 ⊆ C1 ⊆ C0 / C2 ⊆ C1 ⊆ C0  (C0 ⇒ C1 ⇒ C2)
C) C1 ⊆ C0 ⊆ C2 / C1 ⊆ C0 ⊆ C2
D) C0 ⊆ C2 ⊆ C1 / C0 ⊆ C2 ⊆ C1

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
Tại 100%: <b>C2 ⇒ C1 ⇒ C0</b> (mạnh dần). Diễn giải tập hợp: <code>{test C2=100%} ⊂ {C1=100%} ⊂ {C0=100%}</code>. Đáp án A: C0 ⊆ C1 ⊆ C2 (tương đương: C2 implies C1 implies C0).

---

### Q15.
**【日本語】** 網羅率が 100% 未満の場合、C1 と C0 のパーセンテージの関係（C1 >= C0）は常に成り立ちますか？
**【English】** Does the relationship C1 >= C0 always hold when coverage is less than 100%?

A) いいえ、特定のテストケース構成では C1 > C0 となることもあれば、C1 < C0 となることもあります / No, C1 can be greater or smaller than C0 depending on test cases
B) はい、C1 は常に C0 以上になります / Yes, C1 is always greater than or equal to C0
C) はい、C1 は常に C0 未満になります / Yes, C1 is always strictly less than C0
D) テストする言語によって異なります / Depends on the language

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
<b>SAI LẦM PHỔ BIẾN</b>: nghĩ C1 ≥ C0 luôn đúng. Thực tế: quan hệ bao hàm <b>chỉ áp dụng ở 100%</b>. Ở partial coverage, C1 có thể > hoặc < C0 tuỳ test case (xem phản ví dụ ở 4.6 của tài liệu).

---

### Q16.
**【日本語】** GCCで `gcov` を使用したテストカバレッジ分析を行う際、コンパイル時に指定する必要がある2つの主要なオプションは何ですか？
**【English】** Which two compiler flags must be specified during GCC compilation to perform code coverage analysis using `gcov`?

A) -O2 -Wall / -O2 -Wall
B) -fprofile-arcs -ftest-coverage / -fprofile-arcs -ftest-coverage
C) -g -o / -g -o
D) -shared -fPIC / -shared -fPIC

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
GCC cần 2 flag để gcov hoạt động: <b><code>-fprofile-arcs -ftest-coverage</code></b>. Sinh ra .gcno (compile-time) và .gcda (runtime); chạy <code>gcov source.c</code> tạo .gcov.

---

### Q17.
**【日本語】** `gcov` の分析実行後に出力される、カバレッジ結果のソースコードファイルに付く拡張子は何ですか？
**【English】** After running `gcov`, what extension is appended to the generated source file containing coverage results?

A) .gcno / .gcno
B) .gcda / .gcda
C) .gcov / .gcov
D) .out / .out

✓ **答え / Answer: C**

**Giải thích (Tiếng Việt):**
Sau khi chạy <code>gcov sample.c</code> → file output là <b><code>sample.c.gcov</code></b> (text đọc được). .gcno / .gcda là binary nội bộ.

---

### Q18.
**【日本語】** カバレッジ基準に関して、C0, C1, C2のいずれも100%ではない部分的なカバレッジにおいて、C1の値がC0の値より高くなることはありますか？
**【English】** For partial coverage, can Branch Coverage (C1) percentage be higher than Statement Coverage (C0) percentage?

A) ありえる。例えば、分岐のみ実行され、中の多くの命令が未実行の場合 / Yes, e.g. when a branch is covered but many statements inside remain unexecuted
B) 絶対にありえない。C1は常にC0以下である / Absolutely impossible. C1 is always <= C0
C) 言語仕様による / Depends on the programming language
D) コンパイラの最適化によってのみ発生する / Only happens due to compiler optimization

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
<b>Có thể</b> — khi nhánh được đi qua (cover nhanh C1) nhưng nhiều câu lệnh bên trong nhánh chưa chạy → C1 cao mà C0 thấp. Phản ví dụ kinh điển của lecture.

---

### Q19.
**【日本語】** 入力データの生成において、一様分布（Uniform）や正規分布（Normal）などを用いてランダムにデータを生成してテストする手法は何ですか？
**【English】** What is the testing method that generates random input data using probability distributions (Uniform, Normal, Poisson)?

A) ランダムテスト / Random Testing
B) 直交表テスト / Orthogonal Array Testing
C) 境界値分析 / Boundary Value Analysis
D) 単体テスト / Unit Testing

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
<b>Random Testing</b> (ランダムテスト) sinh input ngẫu nhiên theo phân phối xác suất (Uniform/Normal/Poisson). Khác Orthogonal (cấu trúc) và BVA (biên).

---

### Q20.
**【日本語】** 2段階エディット法（Two-stage Edit）において、検閲者 A が見つけたバグ数 a = 15、検閲者 B が見つけたバグ数 b = 12、両者共通のバグ数 c = 6 のとき、全体の推定バグ数 N はいくつですか？
**【English】** In the Two-stage Edit procedure, inspector A found a = 15 bugs, inspector B found b = 12 bugs, and their common bugs c = 6. What is the estimated total bugs N?

A) 20 / 20
B) 25 / 25
C) 30 / 30
D) 36 / 36

✓ **答え / Answer: C**

**Giải thích (Tiếng Việt):**
Two-stage Edit: <b>N = a × b / c</b>. Với a=15, b=12, c=6 → N = 15 × 12 / 6 = <b>30</b>. Đây là cải tiến của Capture-Recapture, không cần bug nhân tạo.

---

### Q21.
**【日本語】** 質問63の状況において、まだ誰にも発見されていない『残存バグ数』の推定値はいくつになりますか？
**【English】** In the same scenario as Q63, what is the estimated number of remaining undiscovered bugs?

A) 3 / 3
B) 9 / 9
C) 6 / 6
D) 12 / 12

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Đã tìm (không trùng) = a + b − c = 15 + 12 − 6 = 21. Còn lại = N − 21 = 30 − 21 = <b>9</b>. Công thức inclusion-exclusion để tránh đếm 2 lần.

---

### Q22.
**【日本語】** 指数形信頼度成長モデル（Goel-Okumotoモデル）の平均値関数 m(t) = a * (1 - e^(-b * t)) において、パラメータ『a』が意味するものは何ですか？
**【English】** In the Exponential model m(t) = a * (1 - e^(-b*t)), what does parameter 'a' represent?

A) 最終的にシステム内に存在すると想定される総バグ数 / Total expected number of faults in the system
B) バグの発見効率 / Fault detection rate per bug
C) 現在のテスト時間 / Current testing time
D) 残存バグ数 / Number of remaining faults

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
Trong <code>m(t) = a(1 − e<sup>−bt</sup>)</code>: <b>a = tổng số bug</b> ước lượng khi t→∞ (asymptote). <b>b</b> = tỷ lệ phát hiện bug/đơn vị thời gian.

---

### Q23.
**【日本語】** 遅延S字形モデル（Delayed S-shaped model）の平均値関数 m(t) = a * (1 - (1 + b * t) * e^(-b * t)) は、どのような開発状況のモデル化に適していますか？
**【English】** What testing process scenario does the Delayed S-shaped model m(t) = a * (1 - (1+b*t)*e^(-b*t)) represent?

A) テスト開始直後はバグが緩やかに見つかり、テスターのスキル向上とともに増加、その後頭打ちになるプロセス / Testing process where defect detection is slow initially due to learning, increases, then saturates
B) テスト開始直後に最も多くのバグが見つかるプロセス / Process where most bugs are found at the very beginning
C) バグの発見率が常に一定であるプロセス / Process where bug detection rate is constant
D) 時間経過とともにバグが勝手に減っていくプロセス / Process where bugs decrease automatically

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
<b>Delayed S-shaped</b> mô hình hoá tình huống có <b>độ trễ học hỏi</b>: đầu tester chưa quen → tìm bug chậm; quen dần → tăng; cuối hội tụ. Đường cong hình chữ S.

---

### Q24.
**【日本語】** あるテスト時間 t における累積バグ数の推定値 m(t) が得られたとき、その時点の 90% 信頼区間を求めるための式として正しいものはどれですか？（ただし、標準正規分布の90%区間に対応する係数を 1.645 とします）
**【English】** Given cumulative bug estimate m(t), what is the formula for the 90% confidence interval? (Using 1.645 for 90% interval)

A) m(t) ± 1.645·√m(t) / m(t) ± 1.645·sqrt(m(t))
B) m(t) ± 1.645·m(t) / m(t) ± 1.645·m(t)
C) m(t) ± 1.96·√m(t) / m(t) ± 1.96·sqrt(m(t))
D) m(t) ± 1.645 / √m(t) / m(t) ± 1.645 / sqrt(m(t))

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
NHPP: variance = mean = m(t) → SD = √m(t). Khoảng tin cậy 90%: <b>m(t) ± 1.645·√m(t)</b>. (1.96 là cho 95%; 1.645 là 90%.)

---

### Q25.
**【日本語】** ソフトウェア信頼度成長モデルにおいて、テスト時間 t が無限大に近づくときの残存バグ数を表す数式はどれですか？（a は総バグ数、m(t) は t までに見つかったバグ数）
**【English】** In SRGM, which formula represents the remaining bugs at time t?

A) a − m(t) / a − m(t)
B) m(t) / a / m(t) / a
C) a · e^(−bt) / a · e^(−bt)
D) a + m(t) / a + m(t)

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
Số bug còn lại tại thời điểm t = <b>a − m(t)</b> (tổng ước lượng trừ đã tìm). Khi t→∞: m(t)→a → còn lại = 0.

---

### Q26.
**【日本語】** TDDにおける基本的な開発ループ（ステップ）の順序として正しいものはどれですか？
**【English】** What is the correct sequence of steps in the TDD cycle?

A) Red (テスト失敗) → Green (成功コード) → Refactor (整理) / Red (failing test) → Green (passing code) → Refactor (cleanup)
B) Green → Red → Refactor / Green → Red → Refactor
C) Refactor → Red → Green / Refactor → Red → Green
D) Red → Refactor → Green / Red → Refactor → Green

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
TDD cycle: <b>Red → Green → Refactor</b>. Red = viết test fail trước; Green = viết code tối thiểu để pass; Refactor = dọn dẹp không đổi hành vi.

---

### Q27.
**【日本語】** リファクタリング（Refactoring）の定義として、最も適切なものはどれですか？
**【English】** What is the most appropriate definition of Refactoring?

A) プログラムの外部の挙動（仕様）を変えずに、内部構造を綺麗に整理する / Improving internal structure without changing external behavior
B) バグ修正と同時に新機能を追加する / Adding features while fixing bugs
C) コードを全面的にC言語からPythonに書き換える / Porting code from C to Python
D) テスト仕様書を書き換えること / Rewriting test specifications

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
<b>Refactoring</b>: cải tiến <b>cấu trúc bên trong</b> mà KHÔNG đổi hành vi quan sát được từ ngoài (spec). Không phải fix bug + add feature, không phải port ngôn ngữ.

---

### Q28.
**【日本語】** コード変更後に『既存の正常な機能が壊れていないこと』を確認するために実行する、全テストケースの再実行活動を何と呼びますか？
**【English】** What is the process of re-running existing test cases after a code change to verify that previously working features are not broken?

A) 単体テスト / Unit test
B) 回帰テスト / 退行テスト / Regression Testing
C) ストレステスト / Stress test
D) 静的解析 / Static Analysis

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
<b>Regression Test</b> (回帰テスト): chạy lại test cũ sau khi sửa code để đảm bảo <b>chức năng cũ không hỏng</b>. Khác Unit / Stress / Static analysis.

---

### Q29.
**【日本語】** マッケイブの循環的複雑度（Cyclomatic Complexity）の計算において、次の制御フローグラフの分岐数を基にした簡易な計算式はどれですか？
**【English】** In McCabe's Cyclomatic Complexity calculation, what is the simplified formula based on conditional branches?

A) CC = 分岐条件の数 + 1 / CC = số nhánh điều kiện + 1
B) CC = LOC / 10 / CC = LOC / 10
C) CC = 行数 + 分岐数 / CC = số dòng + số nhánh
D) CC = 関数の引数 + 1 / CC = số tham số + 1

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
<b>Cyclomatic Complexity = Số condition + 1</b> (cho 1 hàm 1 entry/exit). McCabe đề xuất CC > 10 → code phức tạp, khó test, nên refactor.

---

### Q30.
**【日本語】** 品質改善を継続的に行うための『PDCAサイクル』のステップの順序として、正しいものはどれですか？
**【English】** What is the correct sequence of steps in the continuous quality improvement cycle 'PDCA'?

A) Plan (計画) → Do (実行) → Check (評価) → Act (改善) / Plan → Do → Check → Act
B) Plan → Do → Act → Check / Plan → Do → Act → Check
C) Do → Plan → Check → Act / Do → Plan → Check → Act
D) Act → Plan → Do → Check / Act → Plan → Do → Check

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
<b>PDCA</b>: Plan (kế hoạch) → Do (thực thi) → Check (đánh giá) → Act (cải tiến). Chu trình của TQC/Deming. Khác với A→P→D→C hoặc D→P→C→A.

---

## PHÂN BỐ CÂU HỎI

| Chủ đề | Số câu | Câu |
|---|---|---|
| SE & QCD | 2 | Q1, Q5 |
| V-Model | 2 | Q2, Q3 |
| Process models | 1 | Q4 |
| Maintenance | 1 | Q6 |
| BVA & Boundary | 2 | Q7, Q8 |
| Triangle Problem | 2 | Q9, Q10 |
| Pairwise & Orthogonal | 2 | Q11, Q12 |
| C0/C1/C2 Coverage | 4 | Q13, Q14, Q15, Q18 |
| gcov tooling | 2 | Q16, Q17 |
| Random Testing | 1 | Q19 |
| Two-Stage Edit | 2 | Q20, Q21 |
| SRGM | 4 | Q22, Q23, Q24, Q25 |
| TDD & XP | 2 | Q26, Q27 |
| Regression & Metrics | 2 | Q28, Q29 |
| Quality Management | 1 | Q30 |