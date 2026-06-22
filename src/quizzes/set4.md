---
key: set4
title: Bộ 4 — Bug Prediction & Mixed
subtitle: Lecture 13 + Mixed · Fault Prediction, Recall/Precision/F-value, Logistic Regression
---

# BỘ CÂU HỎI 4 — Bug Prediction & Comprehensive Review
## (Lecture 13 + Mixed Review from all lectures)

> 30 câu hỏi trắc nghiệm | Đề & đáp án bằng tiếng Nhật-Anh | Giải thích bằng tiếng Việt

---

### Q1.
**【日本語】** Fault-Prone モジュール分析の主な目的は何か？
**【English】** What is the main purpose of Fault-Prone module analysis?

A) すべてのモジュールを均等にテストする / Test all modules equally
B) フォールトがありそうな部分を特定してテスト・レビューを効率化する / Identify likely-faulty parts to optimize testing/reviewing
C) コードを自動生成 / Auto-generate code
D) コンパイラを最適化 / Optimize the compiler

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Fault-Prone analysis dựa trên Pareto (80/20): tìm 20% module có nguy cơ bug cao → ưu tiên test/review. Giáo sư so sánh: "Đâu là ngã tư hay xảy ra tai nạn?". Mục đích: phân bổ nguồn lực test hiệu quả.

---

### Q2.
**【日本語】** 再現率（recall）の公式は？
**【English】** What is the formula for recall?

A) TP / (TP + FP)
B) TP / (TP + FN)
C) (TP + TN) / (TP + TN + FP + FN)
D) 2 × R × P / (R + P)

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
**Recall = TP / (TP + FN)** = (đã đoán đúng buggy) / (tổng số module thực sự buggy). Đo "ta tìm được bao nhiêu % trong số bug thực". A là precision, C là accuracy, D là F-value.

---

### Q3.
**【日本語】** 適合率（precision）の公式は？
**【English】** What is the formula for precision?

A) TP / (TP + FN)
B) TP / (TP + FP)
C) FN / (FN + TN)
D) FP / (FP + TP)

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
**Precision = TP / (TP + FP)** = (đã đoán đúng buggy) / (tổng module đoán là buggy). Đo "trong những lần ta cảnh báo, bao nhiêu % thực sự đúng".

---

### Q4.
**【日本語】** F値の定義は？
**【English】** What is the definition of F-value?

A) 再現率と適合率の算術平均 / Arithmetic mean of recall and precision
B) 再現率と適合率の調和平均 / Harmonic mean of recall and precision
C) 再現率と適合率の幾何平均 / Geometric mean of recall and precision
D) 再現率 + 適合率 / Recall + precision

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
**F-value = trung bình điều hoà (harmonic mean)** của Recall và Precision:
```
F = 2·R·P / (R + P) = 2 / (1/R + 1/P)
```
Trung bình điều hoà "trừng phạt" trường hợp 1 trong 2 thấp → bắt buộc cả 2 cùng cao mới có F cao.

---

### Q5.
**【日本語】** 演習: TP=10, FP=31, FN=20, TN=239 のとき再現率は？
**【English】** Exercise: TP=10, FP=31, FN=20, TN=239. What is recall?

A) 0.244
B) 0.333
C) 0.282
D) 0.500

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Recall = TP / (TP + FN) = 10 / (10 + 20) = 10/30 ≈ **0.333**.

(Đây là số trong bài giảng lec 13: dự đoán CC>10, 41 module được dự đoán buggy, trong đó 10 đúng; tổng buggy thực = 30.)

---

### Q6.
**【日本語】** 上の状況で適合率は？
**【English】** In the same case, what is precision?

A) 0.244
B) 0.333
C) 0.282
D) 0.500

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
Precision = TP / (TP + FP) = 10 / (10 + 31) = 10/41 ≈ **0.244**.

---

### Q7.
**【日本語】** 上の状況で F 値は？
**【English】** What is the F-value in the same case?

A) 0.244
B) 0.333
C) 0.282
D) 0.500

✓ **答え / Answer: C**

**Giải thích (Tiếng Việt):**
F = 2·R·P/(R+P) = 2·(10/30)·(10/41) / (10/30 + 10/41)
  = 2·(100/1230) / (820/1230)
  = (200/1230) / (820/1230)
  ≈ 0.282

Hoặc tính nhanh: 2·0.333·0.244 / (0.333 + 0.244) ≈ 0.282.

---

### Q8.
**【日本語】** なぜ F 値は調和平均を使うのか？
**【English】** Why does F-value use harmonic mean?

A) 計算が簡単だから / Easy to calculate
B) どちらか一方が低い場合に厳しく評価できるから / To penalize when either is low
C) 統計学的に決まっているから / Statistical convention
D) 平均値より大きくなるから / It's larger than arithmetic mean

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Trung bình điều hoà luôn ≤ trung bình cộng. Khi 1 trong 2 (R hoặc P) quá thấp → harmonic mean giảm mạnh → F thấp. Đảm bảo phải **cả 2 cùng cao** mới đạt F cao. Trong bug prediction, không thể chỉ cao recall (báo loạn) hoặc chỉ cao precision (bỏ sót nhiều).

---

### Q9.
**【日本語】** メトリクス値の大きい順にテストする方法の意味は？
**【English】** What is the meaning of testing in order of decreasing metric value?

A) コーディング標準を確認する / Confirm coding standards
B) バグがありそうなモジュールを優先してテスト / Prioritize testing of likely-buggy modules
C) 機能の重要度を測定 / Measure feature importance
D) パフォーマンスを最適化 / Optimize performance

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Test prioritization: nếu metric (vd cyclomatic) tương quan với bug → test module có metric lớn TRƯỚC → sẽ tìm bug nhanh hơn. Hiệu quả đo bằng "% test cần thực hiện để tìm 80% bug".

---

### Q10.
**【日本語】** テストの効率を測るとき「80% のバグをどれだけ少ないテストで見つけたか」が 0.42 であった。これは何を意味するか？
**【English】** When measuring efficiency, "ratio to find 80% bugs" is 0.42. What does it mean?

A) テストの 42% でバグの 80% を発見 / 42% of tests found 80% of bugs
B) バグの 42% は無視 / 42% of bugs ignored
C) テストの 80% が無駄 / 80% of tests are wasted
D) 効率はランダム / Efficiency is random

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
Chỉ cần test 42% module (sắp xếp theo metric giảm dần) đã tìm được 80% bug. **Giá trị càng nhỏ càng tốt**. Trong lec 13 ví dụ với CC: 0.42, với LOC và CALL kết hợp logistic: 0.46 (chưa SMOTE), 0.40 (sau SMOTE).

---

### Q11.
**【日本語】** ロジット変換（logit transformation）の式は？
**【English】** What is the logit transformation formula?

A) y = p × (1 − p)
B) y = log(p / (1 − p))
C) y = exp(p)
D) y = 1 / (1 + p)

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
**Logit**: `y = log(p / (1−p))`. Biến đổi xác suất p ∈ [0,1] sang y ∈ (−∞, +∞) để có thể fit bằng linear regression. Khi p=0.5 → y=0; p→1 → y→+∞; p→0 → y→−∞.

---

### Q12.
**【日本語】** ロジット変換の逆関数（シグモイド）は？
**【English】** What is the inverse of logit (sigmoid)?

A) p = 1 / (1 + e^(−y))
B) p = e^y / (1 + y)
C) p = log(y)
D) p = y^2

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
**Sigmoid**: `p = 1 / (1 + e^(−y))`. Biến y ∈ (−∞, +∞) về p ∈ (0, 1). Đây là activation function nổi tiếng trong neural network. Khi y=0 → p=0.5.

---

### Q13.
**【日本語】** ロジスティック回帰モデルとは何か？
**【English】** What is the logistic regression model?

A) 目的変数 y をロジット変換して線形重回帰モデルで表現したもの / Apply logit transformation to y and model with linear multiple regression
B) ニューラルネットワーク / Neural network
C) k-meansクラスタリング / k-means clustering
D) 決定木 / Decision tree

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
Logistic regression: `y = logit(p) = a₁x₁ + a₂x₂ + ... + b`. Biến đổi xác suất bằng logit để có thể dùng phương pháp linear cho bài toán phân loại (0/1). Trong R: `glm(BUG ~ CC+LOC, family="binomial")`.

---

### Q14.
**【日本語】** バグ予測でバグ無しサンプルがバグ有りサンプルより圧倒的に多い場合、なぜ性能が悪くなるか？
**【English】** When non-buggy samples greatly outnumber buggy ones, why does performance suffer?

A) 全体の誤差最小化のため、モデルが「バグ無し」と予測しやすくなる / Model tends to predict "non-buggy" to minimize overall error
B) コンパイラが遅くなる / Compiler becomes slow
C) データが破損する / Data gets corrupted
D) サンプル数が多すぎる / Too many samples

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
**Imbalanced data** problem: với 30 buggy vs 270 non-buggy, mô hình tối ưu hoá để đoán "non-buggy" cho phần lớn case → high accuracy nhưng **recall thấp** (bỏ sót buggy). Đây là lý do cần SMOTE/oversampling.

---

### Q15.
**【日本語】** SMOTE アルゴリズムの目的は何か？
**【English】** What is the purpose of the SMOTE algorithm?

A) 少数派のサンプルを近傍データを使って人工的に作成 / Artificially create minority samples using neighborhood data
B) 多数派のサンプルを削除 / Delete majority samples
C) すべてのサンプルを正規化 / Normalize all samples
D) サンプルをランダムに混ぜる / Randomly shuffle samples

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
**SMOTE = Synthetic Minority Over-sampling TEchnique**: sinh dữ liệu nhân tạo cho lớp thiểu số (buggy) bằng cách interpolate giữa các điểm gần nhau (k-nearest neighbors). Đồng thời undersample lớp đa số. Khác với oversampling đơn giản (chỉ duplicate).

---

### Q16.
**【日本語】** アンダーサンプリング（undersampling）とは何か？
**【English】** What is undersampling?

A) 多数派から無作為抽出して一部のみ使用 / Random sampling from majority, using only a subset
B) 少数派を増やす / Increase minority
C) サンプルを増やす / Increase samples
D) ノイズを除く / Remove noise

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
**Undersampling**: lấy mẫu giảm từ lớp đa số (bỏ bớt non-buggy samples). Đối lập với **oversampling** (tăng lớp thiểu số). Cả hai đều giải quyết imbalanced data. Nhược điểm của undersampling đơn thuần: training data có thể quá ít.

---

### Q17.
**【日本語】** 単一メトリクスより複数メトリクスでバグ予測する利点は？
**【English】** Why use multiple metrics for bug prediction instead of single?

A) 計算が簡単になる / Easier to calculate
B) 精度の高い予測ができる可能性がある / Potentially higher accuracy
C) コードが短くなる / Code becomes shorter
D) コンパイル時間が早くなる / Faster compilation

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Một metric (vd CC) không phản ánh hết. Kết hợp nhiều metric (CC + LOC + CALL...) qua logistic regression giúp predictor mạnh hơn. Tuy nhiên hiệu quả còn phụ thuộc data balance — nên cần SMOTE.

---

### Q18.
**【日本語】** 「乱数の種」（random seed）を設定する理由は？
**【English】** Why set a random seed?

A) 計算を遅くするため / To slow down computation
B) 再現可能な結果を得るため / To get reproducible results
C) ランダム性を増すため / To increase randomness
D) メモリを節約 / To save memory

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
`set.seed(1234)` → đảm bảo cùng kết quả khi chạy lại. Quan trọng trong research, debugging, education (sinh viên có thể reproduce kết quả giảng viên). Không ảnh hưởng tốc độ hay bộ nhớ.

---

### Q19.
**【日本語】** （復習）「フォールト（fault）」と「故障（failure）」の関係は？
**【English】** (Review) What is the relationship between "fault" and "failure"?

A) フォールトは故障の原因となるコードの欠陥 / Fault is the code defect that causes failure
B) フォールトと故障は同じ意味 / Fault and failure mean the same
C) 故障があるとフォールトが消える / Failure makes fault disappear
D) 関係はない / They are unrelated

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
- **Error** → tạo ra → **Fault** (defect trong code) → khi chạy gây → **Failure** (hiện tượng sai). Bug là từ tổng quát cho cả 3.

---

### Q20.
**【日本語】** （復習）ブラックボックステストとホワイトボックステストの併用について現実的なのは？
**【English】** (Review) What is realistic about combining black-box and white-box testing?

A) ブラックボックスをやってから網羅率を気にして補完 / Do black-box first, then complement based on coverage
B) ホワイトボックスだけで十分 / White-box alone is enough
C) 同時に始める必要がある / Must start simultaneously
D) 互いに矛盾するので両方は使えない / Cannot use both as they conflict

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
Giáo trình ghi rõ: thực tế làm black-box trước (theo spec) → đo C0/C1 → nếu thấp thì bổ sung white-box. Lý do: spec là chuẩn quan trọng nhất; white-box bổ trợ cho các tổ hợp điều kiện bị bỏ sót.

---

### Q21.
**【日本語】** （復習）次のコードの C0 を 100% にするテストケースを与えた場合、サイクロマティック数はいくつか？
**【English】** (Review) Given test cases achieving C0=100% for the following code, what is the cyclomatic number?

```c
int f(int x){
    if (x > 0) {
        return 1;
    } else {
        return -1;
    }
}
```

A) 1
B) 2
C) 3
D) 4

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Có **1 condition** (`x>0`) → cyclomatic = 1 + 1 = **2**. C0 100% không phụ thuộc cyclomatic — đây là 2 chỉ số khác nhau. Bẫy của câu này: cyclomatic là tính chất của code, không phụ thuộc test case.

---

### Q22.
**【日本語】** （復習）２段階エディット法で a=20, b=30, c=10 のとき、未検出バグ数は？
**【English】** (Review) In two-stage edit with a=20, b=30, c=10, how many bugs remain undetected?

A) 20
B) 40
C) 60
D) 30

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
- T = 20 × 30 / 10 = **60** (tổng ước lượng).
- Đã tìm = a + b − c = 20 + 30 − 10 = **40**.
- Chưa tìm = 60 − 40 = **20**.

---

### Q23.
**【日本語】** （復習）指数形 SRGM の H(t) で、t → ∞ のとき H(t) は何に近づくか？
**【English】** (Review) In Exponential SRGM `H(t) = a·(1 − e^(−bt))`, what does H(t) approach as t → ∞?

A) 0
B) a
C) b
D) ab

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Khi t → ∞: e^(−bt) → 0, vậy H(t) → a × (1 − 0) = **a**. Đây là lý do **a được giải thích là "tổng số bug khi t→∞"** — tức tổng bug ước lượng. b là tốc độ phát hiện.

---

### Q24.
**【日本語】** （復習）「品質」（quality）の概念として最も適切なのは？
**【English】** (Review) What is the most appropriate concept of "quality"?

A) その製品やサービスが要求を満たしている程度 / The extent to which the product/service satisfies requirements
B) コストが低いこと / Low cost
C) 開発が早いこと / Fast development
D) コードが短いこと / Short code

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
Định nghĩa kinh điển: chất lượng = "mức độ đáp ứng requirements". Bao gồm cả "must-be" (đương nhiên phải có, không cần nói). Không phải về cost hay tốc độ.

---

### Q25.
**【日本語】** （復習）三種類のテストの V モデルでの対応について正しいのは？
**【English】** (Review) Correct mapping in V-model?

A) 外部設計 ↔ システムテスト / External design ↔ System test
B) 要求分析 ↔ 単体テスト / Requirements ↔ Unit test
C) 内部設計 ↔ 受入れテスト / Internal design ↔ Acceptance test
D) 実装 ↔ 運用テスト / Implementation ↔ Operation test

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
V-model mapping (NHỚ KỸ):
- Requirements ↔ Acceptance/Operation test
- **External design ↔ System test** ✓ (A đúng)
- Internal design ↔ Integration test
- Implementation ↔ Unit test

B, C, D đều mapping sai.

---

### Q26.
**【日本語】** （復習）「同値分割法」と「境界値分析法」の組合せ方として推奨されるのは？
**【English】** (Review) How are equivalence partitioning and boundary value analysis combined?

A) 同値分割で同値クラスを作り、境界値分析でクラスの端をテスト / Use equivalence partitioning to make classes, boundary value analysis to test edges of classes
B) どちらか一方のみ使う / Use only one
C) 互換性がないので組み合わせない / They are incompatible
D) 順番は関係ない / Order doesn't matter

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
2 phương pháp **bổ trợ nhau**: equivalence partitioning chia không gian → giảm số test. Boundary value tập trung vào biên (vì bug hay ở đó). Kết hợp: test giá trị đại diện của mỗi class + boundary của class. Hiệu quả tối ưu.

---

### Q27.
**【日本語】** （復習）ソフトウェアテストで、過去のバグ密度を使った推定について正しいのは？
**【English】** (Review) Which is correct about using past bug density?

A) 単純だが予測精度は悪くない / Simple but reasonably accurate
B) 必ず正確 / Always exact
C) 役に立たない / Useless
D) 統計学的に意味がない / Statistically meaningless

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
Giáo trình ghi: "phương pháp đơn giản nhưng độ chính xác dự đoán không tệ". Điều kiện: dự án mới phải tương tự dự án quá khứ (team, công nghệ, domain). Không chính xác tuyệt đối nhưng đủ tốt làm baseline.

---

### Q28.
**【日本語】** （復習）「ありがちなプログラミングの不吉なにおい（code smell）」の例は？
**【English】** (Review) Example of a programming "code smell"?

A) 重複したコード / Duplicated code
B) 関数名が長すぎる / Function names too long
C) 変数名が短すぎる / Variable names too short
D) コメントが多すぎる / Too many comments

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
Code smell điển hình (giáo trình lec 09): **duplicated code** (mã trùng lặp) — dấu hiệu cần refactor. Khi thấy code lặp 2+ lần, gom thành function. A là code smell phổ biến nhất. B/C/D là vấn đề nhưng không phải "smell" cốt lõi trong refactoring.

---

### Q29.
**【日本語】** （応用）logistic 回帰モデルでバグ予測がうまくいかなかった場合、SMOTE 以外の解決策は？
**【English】** (Application) If logistic regression bug prediction fails, what is a solution besides SMOTE?

A) 学習での重みを変える: 少数派サンプルの誤差を重くする / Change learning weights: penalize minority sample errors more
B) すべてのデータを削除 / Delete all data
C) ランダムに予測 / Predict randomly
D) コンパイラを変える / Change the compiler

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
Giáo trình liệt kê 2 cách xử lý imbalanced data:
1. **Đổi trọng số học**: tăng cost cho lớp thiểu số (buggy) → mô hình "chú ý" hơn.
2. **Cân bằng training data**: undersampling/oversampling/SMOTE.

A là cách 1 (weight rebalancing). SMOTE là cách 2.

---

### Q30.
**【日本語】** （総合）以下のテスト評価方法のうち、「実運用環境に近い形でのテスト」を必要とするのはどれか？
**【English】** (Comprehensive) Which test evaluation method requires "testing close to real operational environment"?

A) 命令網羅率 (C0) / Statement coverage (C0)
B) MTBF
C) ２段階エディット法 / Two-stage edit
D) バグ密度 / Bug density

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
**MTBF chỉ có ý nghĩa khi môi trường test ≈ vận hành thực**. Nếu test theo input artificial → MTBF không phản ánh đúng. Vì vậy cần **random testing với phân phối phù hợp** (vd: Poisson cho server load). Các method khác không có yêu cầu này.

---

## PHÂN BỐ CÂU HỎI

| Chủ đề | Số câu | Câu |
|---|---|---|
| Fault-Prone Module, Test Priority | 3 | Q1, Q9, Q10 |
| Recall / Precision / F-value (lý thuyết) | 3 | Q2, Q3, Q4 |
| Recall / Precision / F-value (tính toán) | 3 | Q5, Q6, Q7 |
| Why harmonic mean? | 1 | Q8 |
| Logit, Sigmoid, Logistic Regression | 3 | Q11, Q12, Q13 |
| Imbalanced Data, SMOTE, Undersampling | 4 | Q14, Q15, Q16, Q29 |
| Multiple metrics, Random seed | 2 | Q17, Q18 |
| Comprehensive Review (Lec 1-12) | 11 | Q19-Q28, Q30 |
