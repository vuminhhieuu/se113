---
key: set3
title: Bộ 3 — Programming & Quality
subtitle: Lectures 09, 12 · XP/TDD, Refactoring, Quality Management, Metrics
---

# BỘ CÂU HỎI 3 — Programming & Quality Management
## (Lectures 09, 12: Programming Tips, XP/TDD, Quality Management, Metrics)

> 30 câu hỏi trắc nghiệm | Đề & đáp án bằng tiếng Nhật-Anh | Giải thích bằng tiếng Việt

---

### Q1.
**【日本語】** 「ソフトウェア開発 ≠ プログラミング」と言う理由は？
**【English】** Why "Software development ≠ Programming"?

A) 設計、要求分析、マネジメントも必要だから / Design, requirements, and management are also necessary
B) プログラミングは簡単だから / Because programming is easy
C) ソフトウェアにはコードがないから / Because software has no code
D) 開発はテストだけで成立するから / Because development consists only of testing

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
Phần mềm lớn (vd: OS smartphone hàng triệu dòng) không thể chỉ bằng "code giỏi" mà phải có cả: requirements analysis, design, project management. Giáo trình lưu ý: lập trình giỏi quan trọng, nhưng không thay được design/management.

---

### Q2.
**【日本語】** プログラミングで「分かりやすさ」が重要な理由は？
**【English】** Why is "readability" important in programming?

A) コンピュータが早く実行するため / So computers execute faster
B) 自分や他人が保守できるようにするため / So oneself or others can maintain it
C) コンパイル時間が短くなるため / To reduce compilation time
D) メモリ使用量を減らすため / To reduce memory usage

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Giáo trình nhấn mạnh: code chính bạn viết sau 6 tháng cũng có thể không hiểu. Người khác sửa code → cần hiểu. "Self-only readable" code = không bảo trì được. A/C/D không liên quan tới readability.

---

### Q3.
**【日本語】** 関数名の命名方法として、Yes/No を返す関数に適切なのは？
**【English】** For Yes/No returning functions, which naming style is appropriate?

A) get_xxx
B) is_xxx, has_xxx
C) print_xxx
D) sort_xxx

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Quy ước: hàm Yes/No (boolean) dùng tiền tố `is_`, `has_`, `can_`:
- `is_empty()`, `is_leap_year()`, `is_prime()`
- `has_next()`, `has_permission()`

A là getter, C là print, D là action verb — đều không phải boolean.

---

### Q4.
**【日本語】** ハードコーディング（hard-coding）を避ける利点でないものはどれか？
**【English】** Which is NOT a benefit of avoiding hard-coding?

A) 変更に強い / Easier to modify
B) 意味が把握しやすい / Meaning is easier to understand
C) 設定管理がしやすい / Configuration management is easier
D) 実行速度が速くなる / Execution becomes faster

✓ **答え / Answer: D**

**Giải thích (Tiếng Việt):**
Tránh hard-coding bằng macro/constant có 3 lợi ích (giáo trình bài 2 lec 09):
1. Dễ thay đổi (sửa 1 chỗ).
2. Dễ hiểu ý nghĩa (số 256 mang nhiều nghĩa khác nhau).
3. Dễ quản lý cấu hình (gom đầu file).

**Tốc độ KHÔNG** thay đổi: macro được thay thế ở compile-time → giống hệt khi run.

---

### Q5.
**【日本語】** サイクロマティック数（cyclomatic number）の定義は？
**【English】** What is the definition of cyclomatic number?

A) ソースコードの行数 / Number of lines of source code
B) フローチャート中の独立したループの個数（= 条件分岐の個数 + 1）/ Number of independent loops in flowchart (= conditional branches + 1)
C) 関数の引数の数 / Number of function arguments
D) コンパイル時のエラー数 / Number of compilation errors

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Cyclomatic number (McCabe) = số vòng lặp độc lập trong flowchart = **số condition + 1**. Đo độ phức tạp control flow. > 10: bảo trì xấu. Cũng = số path độc lập tối thiểu cần test để đạt branch coverage cao.

---

### Q6.
**【日本語】** 次のコードのサイクロマティック数は？
**【English】** What is the cyclomatic number of this code?

```c
void f(int x) {
    if (x > 0) {
        if (x > 10) {
            printf("big");
        }
    }
}
```

A) 1
B) 2
C) 3
D) 4

✓ **答え / Answer: C**

**Giải thích (Tiếng Việt):**
Có **2 condition** (`x>0`, `x>10`) → cyclomatic = 2 + 1 = **3**. Tổng quát: đếm `if`, `while`, `for`, `case` rồi +1.

---

### Q7.
**【日本語】** マクロ定義の慣例として一般的なのは？
**【English】** What is the common convention for macro definitions?

A) すべて小文字 / All lowercase
B) すべて大文字 / All uppercase
C) キャメルケース / camelCase
D) アンダースコア無し / No underscores

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Quy ước C: macro **VIẾT HOA** (`#define SIZE 256`), biến viết thường (`int size;`). Nhờ vậy đọc code biết ngay là macro hay biến. PascalCase/camelCase dành cho class/method.

---

### Q8.
**【日本語】** リファクタリング（refactoring）の定義は？
**【English】** What is the definition of refactoring?

A) 機能を追加する / Add functionality
B) コードの機能や意味を変えずに、可読性や保守性を向上させる / Improve readability/maintainability without changing functionality
C) バグを修正する / Fix bugs
D) ソースコードを暗号化する / Encrypt source code

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Refactoring = cải tiến code **mà không đổi behavior**. Mục tiêu: dễ đọc, dễ bảo trì, đôi khi tăng performance. KHÔNG thêm chức năng (đó là enhancement). KHÔNG fix bug (đó là corrective maintenance).

---

### Q9.
**【日本語】** XP (eXtreme Programming) の特徴ではないものはどれか？
**【English】** Which is NOT a characteristic of XP?

A) 少人数での短期間開発 / Small-team short-term development
B) 大規模で長期間の開発に最適 / Optimal for large-scale long-term development
C) アジャイル開発手法 / Agile development method
D) テストファースト / Test-first

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
XP phù hợp **dự án nhỏ, thời gian ngắn** (vài tháng). Dự án lớn dùng Waterfall hoặc Spiral. XP là một dạng Agile, có 12 practices đặc trưng.

---

### Q10.
**【日本語】** XP の「テストファースト」とは？
**【English】** What is XP's "test-first"?

A) テストプログラムを先に書いてから実装する / Write test programs before implementing
B) テストツールを最初にインストール / Install test tools first
C) テストを最後にやる / Do testing last
D) 開発者ではなくテスターが担当 / Assigned to testers, not developers

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
Test-first: viết test case TRƯỚC khi code. Test case đóng vai trò "specification cụ thể". Sau đó code đủ để test pass. Đây là nền tảng của TDD.

---

### Q11.
**【日本語】** ペア・プログラミングの利点として正しくないものはどれか？
**【English】** Which is NOT an advantage of pair programming?

A) 単純なミスが減る / Simple mistakes are reduced
B) リアルタイムでレビューが行われる / Real-time review happens
C) 個人で集中して作業できる / Can focus alone
D) 一人が壁にぶつかってもペアが助ける / If one hits a wall, the pair helps

✓ **答え / Answer: C**

**Giải thích (Tiếng Việt):**
Pair programming = 2 người cùng máy → KHÔNG phải "làm 1 mình". Tưởng kém hiệu quả nhưng thực tế:
- Ít sai sót đơn giản.
- Review tức thời.
- Khi 1 người bí, người kia gỡ.
- Chia sẻ kiến thức.

Lưu ý: Cần đổi cặp thường xuyên (nếu không sẽ "đóng băng").

---

### Q12.
**【日本語】** テスト駆動開発（TDD）の流れとして正しいのは？
**【English】** What is the correct flow of Test-Driven Development (TDD)?

A) テスト → 実装 → デバッグ / Test → Implement → Debug
B) テストケース作成 → テスト（失敗）→ プログラミング → テスト（成功）→ リファクタリング / Write test → Test (fail) → Code → Test (pass) → Refactor
C) 設計 → 実装 → テスト / Design → Implement → Test
D) リファクタリング → テスト → 実装 / Refactor → Test → Implement

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
TDD cycle (Red-Green-Refactor):
1. Viết test case (chưa có code).
2. Chạy test → fail (RED).
3. Code đủ để pass.
4. Test lại → pass (GREEN).
5. Refactor (giữ behavior).
6. Lặp lại.

Test fail ngay từ đầu là **dấu hiệu tốt** — chứng tỏ test thực sự kiểm tra điều gì đó.

---

### Q13.
**【日本語】** TDD の特徴として正しいものは？
**【English】** Which is a characteristic of TDD?

A) 目標が明確になり、バグの見逃しを防げる / Goals become clear, prevents missing bugs
B) テストが不要になる / Testing becomes unnecessary
C) 設計を省ける / Design can be skipped
D) コードの量が必ず減る / Code quantity always decreases

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
TDD có 2 đặc điểm chính:
1. Mục tiêu rõ ràng (test case = spec cụ thể).
2. Khó bỏ sót bug (test chạy liên tục).

B sai (TDD vẫn cần test). C sai (vẫn cần design). D không liên quan.

---

### Q14.
**【日本語】** XPの「共同所有」（collective ownership）とは何か？
**【English】** What is "collective ownership" in XP?

A) メンバーなら誰でも自由にすべてのコードを閲覧・修正できる / Any member can freely view/modify all code
B) コードの著作権は会社のもの / Code copyright belongs to the company
C) 全員が同じファイルを編集 / Everyone edits the same file
D) コードを公開する / Open-source the code

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
Collective ownership: không có "code thuộc về 1 người", ai cũng được sửa. Lợi ích: cải tiến nhanh, không có bottleneck "phải đợi anh X về". Cần **version control system** để hỗ trợ.

---

### Q15.
**【日本語】** XPの「メタファ」（Metaphor）の役割は？
**【English】** What is the role of XP's "Metaphor"?

A) システムの構成や機能を例えて関係者で共有 / Use analogies for system structure to share with stakeholders
B) コードのコメントを増やす / Add more comments to code
C) ファイル名を統一する / Standardize file names
D) 文字修飾を統一 / Standardize text formatting

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
Metaphor = ẩn dụ chung. Vd: "hệ thống này như một hộp thư bưu điện" → cả team hiểu rõ vai trò module, đỡ phải giải thích lại. Tăng hiệu quả giao tiếp.

---

### Q16.
**【日本語】** 品質管理（quality management）の活動として最も適切な記述は？
**【English】** Which best describes quality management activity?

A) 顧客の要求を満たすように製品を提供し、なおかつ無駄なく経済的に行う / Provide products meeting customer requirements economically without waste
B) バグを完全になくすこと / Completely eliminate all bugs
C) 開発期間を短くする / Shorten development time
D) コストだけを下げる / Reduce only cost

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
Quality management có **2 mặt**:
1. Cung cấp sản phẩm đúng yêu cầu (chất lượng).
2. Cung cấp một cách **kinh tế** (không lãng phí effort).

Đây là định nghĩa cốt lõi. B/C/D phiến diện.

---

### Q17.
**【日本語】** 保守の分類（ISO 14764-2006）で、「環境の変化に対応するための修正」は？
**【English】** In ISO 14764-2006 maintenance classification, "modification for environment change" is:

A) 是正保守 (Corrective)
B) 適応保守 (Adaptive)
C) 完全化保守 (Perfective)
D) 予防保守 (Preventive)

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
**Adaptive maintenance (適応保守)** = sửa để thích ứng môi trường thay đổi (OS update, lib version, hardware). Ví dụ: app chạy iOS 14 cần update để chạy iOS 17.

---

### Q18.
**【日本語】** 「障害として表面化する前に問題を発見し修正する」保守の種類は？
**【English】** "Modification before problems surface as failures" is what type of maintenance?

A) 是正保守 / Corrective
B) 緊急保守 / Emergency
C) 予防保守 / Preventive
D) 改良保守 / Enhancement

✓ **答え / Answer: C**

**Giải thích (Tiếng Việt):**
**Preventive (予防保守)**: ngăn chặn **trước khi** vấn đề biểu hiện. Đối lập với Corrective (sửa SAU KHI lỗi xảy ra). Đây là câu phân biệt rất hay được hỏi.

---

### Q19.
**【日本語】** 是正保守と予防保守の違いとして最も正しいのは？
**【English】** What is the correct difference between corrective and preventive maintenance?

A) 是正は問題が表面化してから対処、予防は表面化する前に対処 / Corrective addresses problems after surfacing, preventive addresses before
B) 是正は無料、予防は有料 / Corrective is free, preventive is paid
C) 是正は自動、予防は手動 / Corrective is automatic, preventive is manual
D) 是正は短期間、予防は長期間 / Corrective is short-term, preventive is long-term

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
Câu chốt từ giáo trình (đáp án bài 1 lec 12): **Corrective** = sửa **sau khi** lỗi xảy ra. **Preventive** = sửa **trước khi** lỗi biểu hiện thành failure. Khác biệt về **thời điểm xử lý**.

---

### Q20.
**【日本語】** 回帰テスト（regression testing）の目的は何か？
**【English】** What is the purpose of regression testing?

A) 新機能をテストする / Test new features
B) 修正したモジュールと関連するモジュールを再テストする / Re-test the modified module and related ones
C) 性能を測定する / Measure performance
D) ユーザ受入れを確認 / Confirm user acceptance

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Regression test: khi sửa code, có thể vô tình breaking các module khác → phải test lại không chỉ module vừa sửa mà cả các module liên quan. Quan trọng trong maintenance. "1 dòng code đổi có thể làm sập hệ thống".

---

### Q21.
**【日本語】** 総合的品質管理（TQC）の特徴として正しくないのは？
**【English】** Which is NOT a characteristic of TQC (Total Quality Control)?

A) 重点管理 (重要項目を優先) / Priority management
B) 源流管理 (上流で問題解決) / Upstream management
C) KKD（経験・勘・度胸）/ KKD (Experience, Intuition, Guts)
D) PDCA サイクル / PDCA cycle

✓ **答え / Answer: C**

**Giải thích (Tiếng Việt):**
TQC dùng **data-driven decisions** (見える化), ĐỐI LẬP với **KKD** (cảm tính-kinh nghiệm-gan dạ). 6 đặc trưng TQC: 重点管理, 源流管理, 再発防止, データによる事実の把握, 標準化, PDCAサイクル.

---

### Q22.
**【日本語】** PDCA サイクルの順序は？
**【English】** What is the order of PDCA cycle?

A) Plan → Do → Check → Action
B) Plan → Check → Do → Action
C) Do → Plan → Check → Action
D) Action → Plan → Do → Check

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
PDCA = Plan → Do → Check → Action (rồi lặp lại).
- **Plan**: lập kế hoạch.
- **Do**: thực hiện.
- **Check**: kiểm tra, đánh giá.
- **Action**: nếu tốt → giữ; nếu không → điều chỉnh.

Đây là vòng cải tiến liên tục cốt lõi của TQC/TQM.

---

### Q23.
**【日本語】** パレートの原理（80:20の法則）をソフトウェアに適用すると？
**【English】** Applying Pareto principle (80:20 rule) to software, what is true?

A) バグの 80% は 20% のモジュールに存在する / 80% of bugs exist in 20% of modules
B) バグの 80% は 80% のモジュールに存在する / 80% of bugs exist in 80% of modules
C) バグはすべてのモジュールに均等 / Bugs are evenly distributed
D) バグは 50% のモジュールに集中 / Bugs concentrate in 50% of modules

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
Pareto Principle áp dụng: 80% bug nằm ở 20% module. → Trọng tâm test/review nên ưu tiên 20% đó. Đây là motivation cho **Fault-Prone Module Analysis** ở lec 13.

---

### Q24.
**【日本語】** ソフトウェアメトリクス（software metrics）の目的は？
**【English】** What is the purpose of software metrics?

A) 評価値を直接与える / Directly provide evaluation values
B) 特性を測定すること / To measure characteristics
C) バグを修正する / Fix bugs
D) コードを自動生成する / Auto-generate code

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Giáo trình ghi rõ: metrics là để **đo đặc tính** (đo lường), KHÔNG phải để cho điểm/đánh giá trực tiếp. Vd: LOC đo quy mô, cyclomatic đo độ phức tạp — nhưng "code dài" không đồng nghĩa "code xấu".

---

### Q25.
**【日本語】** LOC（Lines Of Code）の一般的な数え方は？
**【English】** How is LOC (Lines Of Code) generally counted?

A) コメント行と空行を含む / Includes comments and blank lines
B) コメント行と空行は含めない / Excludes comments and blank lines
C) ファイルサイズで数える / Counted by file size
D) 関数の数で数える / Counted by number of functions

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
LOC tiêu chuẩn: **không tính** comment + blank line. KLOC = 1000 LOC. Dùng cho bug density (bug/KLOC) và đo quy mô. Định nghĩa có thể khác chút (logical LOC vs physical LOC), nhưng quy ước phổ biến là loại comment + blank.

---

### Q26.
**【日本語】** 「右に歪んだ分布」（right-skewed distribution）について正しいのは？
**【English】** Which is correct about right-skewed distribution?

A) 平均値 > 中央値 / Mean > Median
B) 平均値 < 中央値 / Mean < Median
C) 平均値 = 中央値 / Mean = Median
D) 対数変換すると右に歪む / Becomes right-skewed after log transformation

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
Right-skewed = "đuôi bên phải dài". Mean bị "kéo" về phía outliers lớn → mean > median. LOC, cyclomatic thường right-skewed (vài hàm rất lớn, đa số nhỏ). Log transformation `log(x+1)` giúp phân tán dữ liệu, làm dễ phân tích hơn.

---

### Q27.
**【日本語】** バグ無しモジュールとバグ有りモジュールの LOC を比較した結果、CM1 データセットで以下が分かった:
- バグ有り: 平均 62.8, 中央値 42.5
- バグ無し: 平均 26.1, 中央値 15

この結果から何が分かるか？

**【English】** Comparing LOC of buggy vs non-buggy modules in CM1 dataset:
- Buggy: mean 62.8, median 42.5
- Non-buggy: mean 26.1, median 15

What does this suggest?

A) サイズの大きいモジュールほどバグが多い傾向 / Larger modules tend to have more bugs
B) サイズとバグは無関係 / Size and bugs are unrelated
C) 小さいモジュールほどバグが多い / Smaller modules have more bugs
D) バグ無しモジュールの方が複雑 / Non-buggy modules are more complex

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
Module có bug có LOC trung bình 2.4× module không bug → có tương quan: **module lớn → nhiều bug hơn**. Đây là cơ sở thực nghiệm cho việc dùng LOC làm predictor trong fault-prone analysis (lec 13).

---

### Q28.
**【日本語】** プログラムの「複雑さ」を測る指標として代表的なのは？
**【English】** Which is a representative metric for measuring "complexity"?

A) LOC
B) サイクロマティック数（McCabe）/ Cyclomatic number (McCabe)
C) コメントの個数 / Number of comments
D) ファイルのサイズ / File size

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
**Cyclomatic (McCabe)**: đo độ phức tạp control flow. LOC chỉ đo *quy mô* (length). Giáo trình liệt kê 2 metric chính: LOC (kích thước) + Cyclomatic (phức tạp).

---

### Q29.
**【日本語】** 「ありがちなミスを列挙する」のはチェックシート作成時の重要なポイント。これは品質管理のどの活動か？
**【English】** "Listing common mistakes" is important when making a checklist. Which quality management activity is this?

A) コードレビュー / Code review
B) 標準化と再発防止 / Standardization and prevention of recurrence
C) ストレステスト / Stress test
D) 性能テスト / Performance test

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Checklist = công cụ **chuẩn hoá** (標準化) + **ngăn tái phát lỗi** (再発防止) — 2 trong 6 đặc trưng TQC. Bằng cách liệt kê các "ありがちなミス" (lỗi hay gặp), team tránh lặp lại. C/D là loại test khác.

---

### Q30.
**【日本語】** XPの「⑩週４０時間労働」の意図は？
**【English】** What is the intent of XP's "40-hour week" practice?

A) 残業や疲労では生産性が上がらないため / Because OT and fatigue don't increase productivity
B) 法律で決まっているから / Because it's the law
C) 給料を計算しやすくするため / To make salary calculation easier
D) コードの品質を上げるため直接的な技術 / Direct technique to increase code quality

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
40-hour week ≠ "không vượt quá". Là **mục tiêu** giữ năng suất bền vững. Mệt mỏi → giảm chất lượng code, đặc biệt khi pair programming (1 người mệt → cả pair sập). Đây là practice "đặc biệt" của XP — hướng đến yếu tố con người.

---

## PHÂN BỐ CÂU HỎI

| Chủ đề | Số câu | Câu |
|---|---|---|
| Vai trò programming, naming | 3 | Q1, Q2, Q3 |
| Hard-coding, Macro | 2 | Q4, Q7 |
| Cyclomatic number | 2 | Q5, Q6, Q28 |
| Refactoring | 1 | Q8 |
| XP practices | 5 | Q9, Q10, Q11, Q14, Q15, Q30 |
| TDD | 2 | Q12, Q13 |
| Quality management khái niệm | 2 | Q16, Q21 |
| 6 loại Maintenance | 3 | Q17, Q18, Q19 |
| Regression test | 1 | Q20 |
| TQC, PDCA, Pareto | 3 | Q22, Q23, Q29 |
| Software metrics | 4 | Q24, Q25, Q26, Q27 |
