---
key: set1
title: Bộ 1 — Foundations & Process
subtitle: Lectures 01–04 · SE Engineering, Process, Black-box Testing
---

# BỘ CÂU HỎI 1 — Foundations & Development Process
## (Lectures 01 — 04: Software Engineering, Development Process, Black-box Testing)

> 30 câu hỏi trắc nghiệm | Đề & đáp án bằng tiếng Nhật-Anh | Giải thích bằng tiếng Việt

---

### Q1.
**【日本語】** ソフトウェア工学（Software Engineering）の主な目的は何か？
**【English】** What is the main purpose of Software Engineering?

A) プログラミング言語を発明すること / To invent programming languages
B) 良質のソフトウェアを効率的に開発すること / To develop high-quality software efficiently
C) ハードウェアを設計すること / To design hardware
D) コンピュータの処理速度を上げること / To increase computer processing speed

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Software Engineering được sinh ra sau "Software Crisis 1968" với mục tiêu phát triển phần mềm **chất lượng cao** một cách **hiệu quả**. Đây là định nghĩa cốt lõi giáo trình nhắc đi nhắc lại. Các lựa chọn khác đều ngoài phạm vi (A: thuộc programming language design, C: hardware engineering, D: computer architecture).

---

### Q2.
**【日本語】** 「人月」（man-month）とは何を表す単位か？
**【English】** What does the unit "man-month" represent?

A) 1人が1ヶ月で稼ぐ給料 / Salary of one person per month
B) 開発にかかる工数（労力）の単位 / Unit of effort (workload) for development
C) プロジェクトの納期 / Project deadline
D) ソフトウェアの規模 / Software size

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
"人月" = man-month = số người × số tháng. Đây là đơn vị đo **effort** (công sức). Ví dụ: 6 man-month = 3 người làm trong 2 tháng. Sai lầm "Mythical Man-Month" nổi tiếng: thêm người vào dự án trễ deadline thường làm hỗn loạn hơn.

---

### Q3.
**【日本語】** ソフトウェアの特徴として正しくないものはどれか？
**【English】** Which is NOT a characteristic of software?

A) 物理的ではなく論理的な存在である / It is logical, not physical
B) 開発工程に作業が集中する / Work is concentrated in the development phase
C) ハードウェアより再利用が容易 / Easier to reuse than hardware
D) 運用・保守の期間が長い / Operation and maintenance period is long

✓ **答え / Answer: C**

**Giải thích (Tiếng Việt):**
Giáo trình chỉ rõ ngược lại: phần mềm **khó tái sử dụng** hơn phần cứng. Phần cứng dùng linh kiện sẵn có; phần mềm cần customize nhiều, library cũng phải biết cách lập trình mới dùng được. A, B, D đều là 3 đặc trưng đúng của phần mềm.

---

### Q4.
**【日本語】** コードクローン（code clone）の主な問題点は何か？
**【English】** What is the main problem with code clones?

A) コンパイル時間が長くなる / Compilation time becomes long
B) 修正時にすべてのコピー先を同じように修正する必要がある / All copies need to be modified consistently when fixing
C) 実行速度が遅くなる / Execution becomes slow
D) メモリ使用量が増える / Memory usage increases

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Code clone (mã copy-paste) gây vấn đề lớn nhất khi cần fix bug: phải sửa tất cả 50 nơi đã copy. Bỏ sót 1 chỗ → vẫn còn bug. Giải pháp: gom đoạn lặp thành 1 hàm. A/C/D không phải vấn đề thực sự của code clone.

---

### Q5.
**【日本語】** 「機能仕様」と「非機能仕様」の違いとして正しいのはどれか？
**【English】** Which correctly distinguishes "functional" and "non-functional" requirements?

A) 機能仕様は実現すべき機能、非機能仕様は実現の仕方 / Functional = what to implement, Non-functional = how to implement
B) 機能仕様はユーザ向け、非機能仕様は開発者向け / Functional = for users, Non-functional = for developers
C) 機能仕様は重要、非機能仕様は重要でない / Functional is important, Non-functional is not
D) 機能仕様は文書化される、非機能仕様は文書化されない / Functional is documented, Non-functional is not

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
- **Functional** (機能仕様): WHAT phần mềm phải làm. Ví dụ: "cho phép xác thực user".
- **Non-functional** (非機能仕様): HOW phần mềm phải làm. Ví dụ: "xác thực 500 user trong 3 giây" — đây là performance, security, usability...

---

### Q6.
**【日本語】** ソフトウェア開発プロセスの順番として正しいのはどれか？
**【English】** Which is the correct order of the software development process?

A) 設計 → 要求分析 → 実装 → テスト / Design → Requirements → Implementation → Testing
B) 要求分析 → 設計 → 実装 → テスト → 運用・保守 / Requirements → Design → Implementation → Testing → Operation/Maintenance
C) 実装 → 要求分析 → 設計 → テスト / Implementation → Requirements → Design → Testing
D) 要求分析 → 実装 → 設計 → テスト / Requirements → Implementation → Design → Testing

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Đây là 5 pha cơ bản (sau pha 0 = development planning):
1. Requirements analysis (要求分析)
2. Design (設計) — gồm external + internal design
3. Implementation (実装)
4. Testing (テスト)
5. Operation/Maintenance (運用・保守)

Đúng theo Waterfall model điển hình.

---

### Q7.
**【日本語】** 外部設計（external design）の主な成果物は何か？
**【English】** What is the main deliverable of external design?

A) ソースコード / Source code
B) 外部仕様書 / External specification
C) テスト報告書 / Test report
D) 運用マニュアル / Operation manual

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
- External design (外部設計) sinh ra **External Specification** — chia hệ thống thành subsystems, định nghĩa interface với user và bên ngoài.
- Internal design → Internal Specification (cấu trúc function, data).
- Implementation → Source code + Program spec.
- Testing → Test spec + Test report.

---

### Q8.
**【日本語】** 用語の関係について正しいのはどれか？
**【English】** Which is correct about the relationship between these terms?

A) エラー → フォールト → 障害 / Error → Fault → Failure
B) 障害 → フォールト → エラー / Failure → Fault → Error
C) フォールト → エラー → 障害 / Fault → Error → Failure
D) エラー → 障害 → フォールト / Error → Failure → Fault

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
Quan hệ nhân quả CHUẨN trong Software Engineering:
- **Error (誤り)** = lỗi của con người (lập trình viên sai).
- **Fault / Defect (フォールト/欠陥)** = đoạn code bị lỗi (do error tạo ra).
- **Failure / 障害** = hiện tượng phần mềm chạy sai (khi fault được thực thi).

"Bug" là từ thông dụng dùng cho cả 3, không chính xác về mặt khoa học.

---

### Q9.
**【日本語】** ウォータフォールモデルの問題点として正しくないものはどれか？
**【English】** Which is NOT a problem of the Waterfall model?

A) 要求分析が完全に終わるとは限らない / Requirements analysis may not be complete
B) 上流工程の遅延が下流に直接影響する / Upstream delays directly affect downstream
C) テストが後半に集中する / Testing is concentrated in the late stage
D) プロジェクトの進捗が把握しにくい / Project progress is hard to track

✓ **答え / Answer: D**

**Giải thích (Tiếng Việt):**
Ngược lại, **dễ track tiến độ** là **ưu điểm** của Waterfall (đó cũng là lý do mô hình này phổ biến trong dự án lớn). A, B, C đều là 3/4 vấn đề chính giáo trình liệt kê. Vấn đề thứ 4 còn lại là "khó quay ngược lên sửa".

---

### Q10.
**【日本語】** Ｖモデルの本質はウォータフォールモデルと何が違うか？
**【English】** What is the essential difference between V-model and Waterfall model?

A) 開発の順番が違う / The development order is different
B) テスト工程を詳細化し、上流工程と対応付ける / Test phases are detailed and linked to upstream phases
C) プロトタイプを使う / Uses prototypes
D) 繰り返し開発を行う / Iterative development

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
V-model về **bản chất giống Waterfall** (tuần tự), khác ở chỗ **làm rõ phân chia test** thành 4 mức (unit/integration/system/acceptance) và **gắn với pha thiết kế tương ứng**:
- Requirements ↔ Acceptance test
- External design ↔ System test  
- Internal design ↔ Integration test
- Implementation ↔ Unit test

C là Prototyping, D là Spiral.

---

### Q11.
**【日本語】** スパイラルモデルの特徴は何か？
**【English】** What is the characteristic of the Spiral model?

A) リスク駆動型の管理プロセス / Risk-driven management process
B) 一直線に進める / Proceed in a straight line
C) プロトタイプを作らない / No prototypes
D) 小規模プロジェクトに向いている / Suitable for small projects

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
Spiral model là **risk-driven** (リスク駆動型): mỗi vòng lặp đều đánh giá rủi ro trước khi quyết định bước tiếp. Phù hợp **dự án lớn**, không phải nhỏ. Có dùng prototype.

4 bước cơ bản: ① Mục tiêu → ② Đánh giá → ③ Tạo/thực hiện → ④ Kế hoạch tiếp.

---

### Q12.
**【日本語】** 単体テスト（unit testing）の対象は何か？
**【English】** What is the target of unit testing?

A) システム全体 / The entire system
B) 1つのモジュール（関数）/ A single module (function)
C) 複数のサブシステム / Multiple subsystems
D) ユーザの実運用 / User's actual operation

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
- **Unit test**: 1 module/function riêng.
- **Integration test**: nhiều module ghép lại.
- **System test**: toàn hệ thống.
- **Acceptance test**: khách hàng test thật.

Trong C: module = function. Trong Java: module = class.

---

### Q13.
**【日本語】** テストケース（test case）とは何か？
**【English】** What is a test case?

A) テストツールの名前 / The name of a test tool
B) ある特定の入力データ・条件と期待される出力の組 / A specific input data/condition and the expected output
C) バグのリスト / A list of bugs
D) テスト計画書 / Test plan document

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Test case = **cặp (input cụ thể, output mong đợi)**. Quan trọng: phải có cả input lẫn expected output, không chỉ input. Các khái niệm liên quan:
- **Test suite**: tập hợp test case.
- **Testing domain**: tập tất cả test case đủ để chứng minh chương trình không có lỗi (lý tưởng, không khả thi).

---

### Q14.
**【日本語】** ブラックボックステスト（Black-box testing）の特徴は何か？
**【English】** What is the characteristic of black-box testing?

A) プログラムの内部構造に基づいてテスト / Test based on internal structure of program
B) プログラムの中身を見ずに仕様に基づいてテスト / Test based on specification without seeing internal code
C) ランダムに入力を生成してテスト / Test by generating random inputs
D) すべてのテスト手法を組み合わせる / Combines all testing techniques

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Black-box testing chỉ dựa vào **specification** (yêu cầu), KHÔNG nhìn code bên trong. Đối lập với White-box (nhìn code). Random là cách thứ 3 độc lập.

---

### Q15.
**【日本語】** 同値分割法（equivalence partitioning）で重要な「同値関係」が満たすべき性質に含まれないものはどれか？
**【English】** Which property is NOT required for the equivalence relation in equivalence partitioning?

A) 反射律（reflexivity）/ Reflexivity
B) 対称律（symmetry）/ Symmetry
C) 推移律（transitivity）/ Transitivity
D) 順序律（ordering）/ Ordering

✓ **答え / Answer: D**

**Giải thích (Tiếng Việt):**
Quan hệ tương đương (equivalence relation) phải thỏa mãn **3 tính chất**:
1. **Reflexivity**: xRx
2. **Symmetry**: xRy ⇒ yRx
3. **Transitivity**: xRy ∧ yRz ⇒ xRz

**Ordering** (thứ tự) KHÔNG yêu cầu — quan hệ < không phải tương đương vì không có đối xứng.

---

### Q16.
**【日本語】** 同値分割法の手順として正しいのはどれか？
**【English】** What is the correct procedure for equivalence partitioning?

A) すべての入力をテストする / Test all possible inputs
B) 有効・無効同値クラスを設定 → 有効の組合せ → 無効を1個だけ含む組合せ / Define valid/invalid classes → Combine valid classes → Combine with only 1 invalid class
C) ランダムに入力を選ぶ / Randomly select inputs
D) プログラムの中身を見て分割する / Look at the code and divide

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Quy trình 3 bước (THUỘC LÒNG):
1. Liệt kê valid + invalid class cho từng input condition.
2. Tạo tất cả tổ hợp valid classes.
3. Tạo tổ hợp **chỉ chứa 1 invalid** ở 1 condition (để cô lập lỗi).

A là brute force (không khả thi). C là random testing. D là white-box.

---

### Q17.
**【日本語】** 境界値分析法（boundary value analysis）で重要なのは何か？
**【English】** What is important in boundary value analysis?

A) 条件の変わり目（境界）に着目してテストケースを作る / Focus on condition boundaries when designing test cases
B) すべての境界値をテストする必要はない / No need to test all boundary values
C) 境界値の中央でテストする / Test in the middle of boundary values
D) 境界値はランダムに選ぶ / Boundary values are selected randomly

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
Bug thường nằm ngay tại **boundary** (chuyển condition). Ví dụ: `if (score > 90)` → test 90 và 91 sẽ phát hiện nếu lập trình viên dùng `>=` hay `>` sai. Boundary value test:
- Min/max valid
- Min/max ± 1 (ngay ngoài boundary)

---

### Q18.
**【日本語】** 成績評価プログラムで「90点以上ならばS」という仕様の場合、境界値分析で必要なテスト値はどれか？
**【English】** For a spec "score ≥ 90 → S", which test values are needed in boundary value analysis?

A) 50, 60, 70 / 50, 60, 70
B) 89, 90, 91 / 89, 90, 91
C) 0, 100 / 0, 100
D) 95, 99, 100 / 95, 99, 100

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Boundary là 90. Test 89 (ngay dưới), 90 (boundary), 91 (ngay trên) để phát hiện các sai như:
- Viết `>` thay `>=` → 90 sai.
- Viết `>=89` → 89 sai.

A là test giá trị "thường", không phải boundary. C chỉ test edge của input range, không phải boundary của spec.

---

### Q19.
**【日本語】** 三角形問題で「3辺の長さ (3, 4, 7) は三角形を作れるか？」、答えはどれか？
**【English】** In the triangle problem, can sides (3, 4, 7) form a triangle?

A) はい、不等辺三角形 / Yes, scalene triangle
B) はい、二等辺三角形 / Yes, isosceles triangle
C) いいえ、線分になる / No, becomes a line segment
D) はい、正三角形 / Yes, equilateral triangle

✓ **答え / Answer: C**

**Giải thích (Tiếng Việt):**
Quy tắc tam giác: **cạnh dài nhất < tổng 2 cạnh còn lại**. Ở đây: 7 = 3 + 4 → **không thành tam giác** mà thành đoạn thẳng (degenerate). Đây là test case "edge" rất hay được kiểm tra. Giáo trình liệt kê đây là 1 trong các "input invalid" cho triangle problem.

---

### Q20.
**【日本語】** ソフトウェア危機（Software Crisis）が提唱された年は？
**【English】** When was the term "Software Crisis" proposed?

A) 1950年 / 1950
B) 1968年 / 1968
C) 1990年 / 1990
D) 2000年 / 2000

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
**Software Crisis** được đề xuất năm **1968** tại hội nghị NATO. Đó là sự khủng hoảng khi phần mềm không bắt kịp sự phát triển hardware → cần ngành "Software Engineering". 3 vấn đề chính: cản trở tiến bộ máy tính, vấn đề xã hội, chi phí tăng vọt.

---

### Q21.
**【日本語】** 「QCD」が表すものは何か？
**【English】** What does "QCD" represent?

A) Quality, Cost, Delivery (品質、コスト、納期)
B) Quick, Clean, Direct
C) Question, Check, Done
D) Quality, Code, Documentation

✓ **答え / Answer: A**

**Giải thích (Tiếng Việt):**
**QCD** = Quality (品質), Cost (コスト), Delivery (納期) — 3 cột trụ của sản xuất công nghiệp. Đối lập với **KKD** (Kan-Keiken-Dokyo = Cảm tính-Kinh nghiệm-Gan dạ) là kiểu quản lý kém, không khoa học.

---

### Q22.
**【日本語】** モジュール（module）とは何か？
**【English】** What is a module?

A) ソースファイルのこと / Just a source file
B) 分離可能な、差し替えができるプログラムの単位 / A separable, replaceable program unit
C) コンパイラのオプション / A compiler option
D) ライブラリのファイル / A library file

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Module = đơn vị **tách rời được, thay thế được**. Trong C: function (hoặc tập function). Trong Java: class (method không tự đứng được). Module testing nhằm test đơn vị nhỏ nhất "có thể test riêng".

---

### Q23.
**【日本語】** 「テスト容易性」（testability）の向上に役立たないものはどれか？
**【English】** Which does NOT help improve testability?

A) うまく関数に分けて独立してテストできるようにする / Divide into functions for independent testing
B) その場しのぎでとりあえず動かすコード / Ad-hoc code that just barely works
C) 機能とプログラムの対応を明確にする / Clarify the correspondence between functionality and code
D) 設計段階からテストを念頭に置く / Consider testing from the design phase

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
"Code chạy được là xong" (その場しのぎ) là **anti-pattern** — viết code chỉ để cho chạy, không nghĩ tới test, sẽ gây khó test, khó bảo trì. A, C, D đều là 3 cách giáo trình nêu để tăng testability.

---

### Q24.
**【日本語】** プロトタイピングの目的は何か？
**【English】** What is the purpose of prototyping?

A) 完成品を作る / Build the final product
B) 試作品を作って要求や設計を確認する / Build a prototype to verify requirements/design
C) パフォーマンスを測定する / Measure performance
D) バグを修正する / Fix bugs

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Prototype (試作品) hoặc mock-up dùng để **xác nhận với khách hàng** rằng requirements/design đúng ý họ TRƯỚC khi code thật. Tránh "phải sửa lớn sau khi đã code xong". Có 2 dạng: throwaway prototype, evolutionary prototype.

---

### Q25.
**【日本語】** 「再利用」のうち「ブラックボックス的な再利用」の例は？
**【English】** Which is an example of "black-box-like reuse"?

A) ソースコードをコピー＆ペースト / Copy-paste source code
B) C 言語の標準ライブラリの scanf や printf を呼ぶ / Calling stdlib functions like scanf, printf in C
C) 既存のコードを書き換える / Modify existing code
D) チームメンバーがコードをレビューする / Team members review code

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
- **Black-box reuse**: dùng qua API/library, không quan tâm code bên trong (`scanf`, `printf`...).
- **White-box reuse**: copy-paste code và sửa (gây code clone).

C/A là white-box reuse. D không phải tái sử dụng.

---

### Q26.
**【日本語】** 受入れテスト（acceptance testing）の主な実施者は誰か？
**【English】** Who mainly conducts acceptance testing?

A) 開発者 / Developers
B) コンパイラ / Compiler
C) 顧客（ユーザ）/ Customers (users)
D) プロジェクトマネージャ / Project manager

✓ **答え / Answer: C**

**Giải thích (Tiếng Việt):**
Acceptance test = khách hàng/người dùng test trên môi trường thật để **chấp nhận** sản phẩm. Khác với system test do developer thực hiện. Đây là pha cuối trong V-model, đối ứng với requirements analysis.

---

### Q27.
**【日本語】** 「組込みソフトウェア」（embedded software）の特徴として正しいのはどれか？
**【English】** Which is true about embedded software?

A) 汎用 PC で動作する / Runs on general-purpose PCs
B) 特定の機器に組込まれ、ハードウェアと一体化して動作 / Embedded in specific devices, operates with hardware
C) 簡単にバージョンアップできる / Easy to upgrade
D) 信頼性は重要ではない / Reliability is not important

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Embedded software có 4 đặc điểm:
1. Tích hợp vào thiết bị cụ thể (máy giặt, ô tô, thang máy).
2. Khó update (không như app trên PC/mobile).
3. Cần độ tin cậy **rất cao** (lỗi → tai nạn).
4. Môi trường vận hành đa dạng (nhiệt độ, độ ẩm...).

---

### Q28.
**【日本語】** 直交表（orthogonal array）テストの利点は何か？
**【English】** What is the advantage of orthogonal array testing?

A) すべてのテストケースを実行する / Executes all test cases
B) 効率的に組合せを作ることができる / Can efficiently create combinations
C) バグを 100% 検出する / Detects 100% of bugs
D) ランダムにテストケースを生成 / Generates test cases randomly

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Orthogonal array giúp **giảm số tổ hợp** mà vẫn cover được mọi cặp 2-chức năng. Ví dụ: 4 chức năng có thể cần `C(4,2)·4 = 24` test → chỉ cần 8 test với orthogonal array. Nghiên cứu Kuhn 2004 cho thấy 70-95% bug được phát hiện chỉ với tổ hợp 1-2 chức năng → giá trị thực tế của orthogonal array.

---

### Q29.
**【日本語】** ソフトウェアのライフサイクルで通常一番長いのはどの段階か？
**【English】** Which phase of the software lifecycle is usually the longest?

A) 要求分析 / Requirements analysis
B) 設計 / Design
C) 実装 / Implementation
D) 運用・保守 / Operation/Maintenance

✓ **答え / Answer: D**

**Giải thích (Tiếng Việt):**
Operation/Maintenance (運用・保守) thường kéo dài **10-30 năm** sau khi phát triển xong, lâu hơn tất cả các pha phát triển cộng lại. Đó là lý do **maintainability** (保守性) là yêu cầu cực kỳ quan trọng. Ví dụ kinh điển: hệ thống ngân hàng viết bằng COBOL từ thập niên 70 vẫn chạy.

---

### Q30.
**【日本語】** テストで最も重要なことは何か？
**【English】** What is the most important thing in testing?

A) すべての入力値をテストすること / Test all possible input values
B) 結果を記録し、適切に伝えること / Record results and communicate properly
C) バグを開発者にすぐ報告すること / Report bugs to developers immediately
D) テストを長時間行うこと / Perform tests for a long time

✓ **答え / Answer: B**

**Giải thích (Tiếng Việt):**
Giáo trình nhấn mạnh 2 điểm:
1. **Ghi lại kết quả** (記録): test case nào, ai tìm, khi nào, bug gì → cần khi sửa.
2. **Truyền đạt rõ ràng** (適切に伝える): "không chạy được" là vô nghĩa; phải nói cụ thể condition + steps reproduce.

Ngoài ra giáo trình lưu ý cả **thái độ**: đừng "khoe" bug vừa tìm với developer, tôn trọng người làm code (yếu tố con người trong test).

A bất khả thi (số input vô hạn). C/D không phản ánh điểm cốt lõi.

---

## PHÂN BỐ CÂU HỎI

| Chủ đề | Số câu | Câu |
|---|---|---|
| Software Engineering tổng quan | 5 | Q1, Q2, Q3, Q20, Q21 |
| Đặc trưng phần mềm, Reuse | 3 | Q4, Q25, Q29 |
| Requirements & Phân loại | 2 | Q5, Q27 |
| Development process | 3 | Q6, Q7, Q12 |
| Error/Fault/Failure | 1 | Q8 |
| Process models | 3 | Q9, Q10, Q11, Q24 |
| Module, Test case khái niệm | 3 | Q22, Q13, Q26 |
| Black-box techniques | 5 | Q14, Q15, Q16, Q17, Q18 |
| Triangle problem | 1 | Q19 |
| Test importance, Testability | 2 | Q23, Q30 |
| Orthogonal array | 1 | Q28 |
