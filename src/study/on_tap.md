# TÀI LIỆU ÔN THI MÔN KIỂM CHỨNG PHẦN MỀM (Software Testing)

---

## MỤC LỤC

- PHẦN 0 — TỔNG QUAN MÔN HỌC
- PHẦN 1 — CÔNG NGHỆ PHẦN MỀM (Software Engineering) — Lec 02
- PHẦN 2 — QUY TRÌNH PHÁT TRIỂN PHẦN MỀM — Lec 03
- PHẦN 3 — BLACK-BOX TESTING — Lec 04
- PHẦN 4 — WHITE-BOX TESTING & RANDOM TESTING — Lec 06
- PHẦN 5 — ĐÁNH GIÁ TEST & ĐỘ TIN CẬY — Lec 08
- PHẦN 6 — KỸ THUẬT LẬP TRÌNH (XP, TDD) — Lec 09
- PHẦN 7 — QUẢN LÝ CHẤT LƯỢNG & METRICS — Lec 12
- PHẦN 8 — DỰ ĐOÁN LỖI & LẬP KẾ HOẠCH TEST — Lec 13
- PHẦN 9 — CÔNG THỨC TÓM TẮT (CHEAT SHEET)
- PHẦN 10 — CÁC DẠNG BÀI TẬP MẪU
- PHẦN 11 — THUẬT NGỮ ANH-NHẬT-VIỆT

---

## PHẦN 0 — TỔNG QUAN MÔN HỌC

Môn học này tên là **Software Testing** (Kiểm thử phần mềm — テスト = test).
Tuy gọi là "Testing" nhưng thực ra bao quát rất rộng: từ **Software Engineering cơ bản** → **quy trình phát triển** → **các phương pháp kiểm thử** → **đánh giá độ tin cậy** → **quản lý chất lượng** → **dự đoán lỗi bằng học máy**.

### Lộ trình 15 buổi (cấu trúc khoá học)

| Buổi | Chủ đề | Đã có file? |
|---|---|---|
| 1 | Giới thiệu khoá học | ✓ |
| 2 | Tổng quan Software Engineering | ✓ |
| 3 | Quy trình phát triển phần mềm | ✓ |
| 4 | **Black-box testing — thiết kế test case** | ✓ |
| 5 | Bài tập black-box | (không có file) |
| 6 | **White-box testing** | ✓ |
| 7 | Bài tập white-box | (không có file) |
| 8 | **Đánh giá test & độ tin cậy** | ✓ |
| 9 | Kỹ thuật lập trình phục vụ test | ✓ |
| 10 | Code review & refactoring | (không có file) |
| 11 | Test-driven development | (không có file) |
| 12 | **Quản lý chất lượng & Software Metrics** | ✓ |
| 13 | **Dự đoán lỗi & lập kế hoạch test** | ✓ |
| 14-15 | Final project | (không có file) |

→ **Các phần in đậm là trọng tâm chắc chắn ra thi**.

---

## PHẦN 1 — CÔNG NGHỆ PHẦN MỀM (Software Engineering) — Lec 02

### 1.1. Software Engineering là gì?
> "Bộ môn khoa học nhằm **phát triển phần mềm chất lượng cao một cách hiệu quả**".

Bao gồm:
- **Lý thuyết & kỹ thuật**: requirements analysis, design, programming, testing, …
- **Quản lý dự án phát triển** (development management).

### 1.2. Khái niệm "Người-tháng" (Man-month = 人月)
- 1 Người-tháng = công sức 1 người làm trong 1 tháng.
- Ví dụ: 6 người-tháng = 3 kỹ sư × 2 tháng.
- **Sai lầm cổ điển**: thêm người vào dự án trễ deadline → còn hỗn loạn hơn. → Phải có **quy trình phát triển tổ chức bài bản**.

### 1.3. Đặc trưng của phần mềm (4 đặc điểm)

1. **Khó nắm bắt hiện trạng (logical, not physical)**
   Phần mềm là thực thể *logic*, không nhìn thấy được tiến độ như công trình xây dựng.
2. **Công việc tập trung ở giai đoạn phát triển (development phase)**
   - Phần cứng: làm xong → sản xuất hàng loạt.
   - Phần mềm: "sản xuất" chỉ là copy. Nếu thiết kế sai → toàn bộ sản phẩm sai.
3. **Vận hành – bảo trì kéo dài rất lâu**
   Phần mềm sống 10-30 năm là bình thường (ví dụ: COBOL ngân hàng).
   → **Maintainability** (保守性 — tính dễ bảo trì) là cực kỳ quan trọng.
4. **Khó tái sử dụng (low reuse)**
   - **Black-box reuse**: dùng library qua API (vd: `scanf`, `printf`).
   - **White-box reuse**: copy-paste mã nguồn rồi sửa → dễ tạo *code clone* (mã trùng lặp).

### 1.4. Code Clone là gì? (Câu hỏi điển hình)
- **Code clone** = đoạn code được copy-paste, hoặc copy rồi sửa nhẹ.
- **Vấn đề**: khi cần fix một bug ở 1 chỗ → phải sửa tất cả 50 nơi copy. Quên một chỗ là dính bug.
- **Giải pháp**: gom đoạn code lặp thành 1 *function* → chỉ sửa 1 chỗ.

### 1.5. Phần mềm "tốt" được nhìn từ 2 góc

| Góc người dùng | Góc developer |
|---|---|
| Đáp ứng đúng yêu cầu (requirements) | Code & maintain dễ |
| Dễ sử dụng (usability) | Chi phí & thời gian phát triển hợp lý |

**Requirements** chia 2 loại:
- **Functional**: chức năng phải có (ví dụ: cho phép đăng nhập).
- **Non-functional**: cách thực hiện (ví dụ: đăng nhập 500 user trong ≤3s).

### 1.6. Phân loại phần mềm
- **Basic software** (システム phần mềm cơ sở): OS, compiler, utility.
- **Application software**: Excel, PowerPoint, ứng dụng nghiệp vụ.
- **Middleware**: nằm giữa OS và app — DBMS, web server, application server.
- **Embedded software** (組込み): trong thiết bị (máy giặt, ô tô, thang máy) → đòi hỏi độ tin cậy cao.

### 1.7. Vòng đời phần mềm (Lifecycle)
```
Kế hoạch phát triển → Yêu cầu → Thiết kế ngoài → Thiết kế trong
                  → Code → Test → Vận hành/Bảo trì → Loại bỏ
```
(Phần dài nhất thường là **Vận hành/Bảo trì**.)

### 1.8. "Khủng hoảng phần mềm" (Software Crisis — 1968)
3 vấn đề:
1. Phần mềm phát triển không kịp → cản tiến bộ máy tính.
2. Phần mềm phức tạp + bug nhiều → ảnh hưởng xã hội (điện, ga, nước, giao thông, tài chính).
3. Chi phí phát triển tăng vọt.

→ Sinh ra **Software Engineering** để hệ thống hoá việc phát triển phần mềm.

### 1.9. QCD & KKD (thường gặp trong tiếng Nhật)
- **QCD** = Quality, Cost, Delivery — 3 cột trụ của sản xuất.
- **KKD** = Kan (cảm tính), Keiken (kinh nghiệm), Dokyo (gan dạ) → quản lý kiểu cảm tính, **xấu**.

---

## PHẦN 2 — QUY TRÌNH PHÁT TRIỂN PHẦN MỀM — Lec 03

### 2.1. Sáu giai đoạn (Development Process)

| # | Giai đoạn | Sản phẩm chính (Deliverable) |
|---|---|---|
| 0 | Kế hoạch phát triển | Bản kế hoạch, ước lượng (estimation) |
| 1 | **Phân tích yêu cầu** | Requirements specification |
| 2-1 | **Thiết kế ngoài** (external design) | External spec — chia subsystem, interface |
| 2-2 | **Thiết kế trong** (internal design) | Internal spec — cấu trúc function, data |
| 3 | **Lập trình (implementation)** | Source code, program spec |
| 4 | **Kiểm thử (testing)** | Test spec, test report |
| 5 | **Vận hành – Bảo trì** | Manual, troubleshooting report |

### 2.2. Thuật ngữ về lỗi (RẤT QUAN TRỌNG, dễ ra thi)
- **Error (誤り)**: lỗi của con người (lập trình viên sai logic, gõ sai…).
- **Fault / Defect (欠陥, フォールト)**: đoạn mã bị lỗi (nguyên nhân trực tiếp).
- **Failure / Bug (障害, 不具合, 故障)**: hiện tượng phần mềm chạy sai khi thực thi.
- "Bug" là từ thông dụng, dùng lẫn cả 3 — không chính xác về mặt khoa học.

**Quan hệ nhân quả**: Error → tạo ra Fault → khi chạy gây Failure.

### 2.3. Các loại test theo mức (4 mức tương ứng V-Model)
- **Unit test** (単体テスト): test 1 module/function riêng.
- **Integration test** (結合テスト): test các module gắn với nhau.
- **System test**: test toàn hệ thống có đúng spec.
- **Acceptance test** (受入れ): khách hàng test trên môi trường thật.

### 2.4. Process Models (Mô hình quy trình)

#### a) Waterfall (thác nước)
Đi tuần tự từ trên xuống. **Ưu điểm**: dễ quản lý tiến độ, dễ phân công, dễ dạy. **Nhược điểm**:
1. Requirements khó hoàn chỉnh ngay từ đầu.
2. Trễ ở giai đoạn trên kéo theo dưới.
3. Khó quay ngược lên sửa.
4. Test ở cuối → phát hiện bug muộn → tốn kém.

#### b) V-Model (biến thể của Waterfall)
Đối xứng giữa thiết kế và test:
```
Requirements ←──────→ Acceptance/Operation test
   External design ←──────→ System test
       Internal design ←──→ Integration test
              Implementation ←→ Unit test
```

#### c) Prototyping
Tạo prototype để khách xác nhận requirements/design rồi mới làm thật.

#### d) Spiral model
Lặp lại các vòng Waterfall mini + Prototyping. **Risk-driven**, phù hợp dự án lớn.

#### e) Incremental
Làm core trước, mở rộng các phần phụ sau.

---

## PHẦN 3 — BLACK-BOX TESTING — Lec 04

### 3.1. Khái niệm cơ bản

- **Test case** = 1 cặp (đầu vào cụ thể, đầu ra mong muốn).
- **Test suite** = tập hợp nhiều test case.
- **Testing domain** = tập tất cả test case đủ để chứng minh chương trình không có lỗi (lý tưởng, không thể đạt thực tế).

### 3.2. Mục đích, nội dung & khó khăn

- **Mục đích**: tìm error/fault tồn tại trong phần mềm.
- **Nội dung**: chạy phần mềm, kiểm tra đúng spec; đồng thời cố gắng kiểm tra trường hợp ngoài spec không gây failure.
- **Khó khăn**: trường hợp "ngoài spec" thường là *unexpected* → dễ bỏ sót.

### 3.3. Bài học lịch sử (case study nổi tiếng)
- **AT&T 1990**: thêm 1 dòng code → toàn mạng sập, 7,5 triệu cuộc điện thoại không thực hiện.
- **Ariane 5 (1996)**: số 64-bit xử lý bằng 16-bit → tên lửa nổ giữa không trung. (Mất ~8 tỷ USD).
- **Mars Climate Orbiter (1999)**: pound vs newton → tàu rơi xuống Sao Hoả.

### 3.4. Test classification (3 loại lớn)

1. **Black-box testing**: chỉ dựa vào spec, không xem code bên trong.
2. **White-box testing**: dựa vào cấu trúc code (flowchart).
3. **Random testing**: sinh test case ngẫu nhiên.

### 3.5. Testability — Tính dễ test
- Giảm chi phí (effort) → giảm thời gian test → tăng chất lượng.
- Có được nhờ: thiết kế tách rõ chức năng, chia function tốt, **luôn nghĩ tới test khi viết code**.

### 3.6. Module là gì?
- "Đơn vị có thể tách rời/thay thế".
- Trong C: function (hoặc tập function).
- Trong Java: class.

---

### 3.7. BLACK-BOX KỸ THUẬT 1 — **Equivalence Partitioning** (同値分割法)

#### Ý tưởng
Chia không gian input thành các **lớp tương đương** (equivalence class) — các giá trị trong cùng 1 lớp sẽ được chương trình xử lý giống nhau.

- **Valid equivalence class** (有効): input hợp lệ.
- **Invalid equivalence class** (無効): input không hợp lệ.

#### Quan hệ tương đương (math review)
Quan hệ R là tương đương nếu thoả mãn:
- **Reflexivity**: xRx
- **Symmetry**: xRy ⇒ yRx
- **Transitivity**: xRy ∧ yRz ⇒ xRz

Ví dụ: =, // (song song), "chia cho 10 dư bằng nhau" — là quan hệ tương đương.
Ví dụ KHÔNG phải: <, "biết nhau".

#### Ví dụ điểm số (S/A/B/C/D/NA)
| Spec | Valid class | Invalid class |
|---|---|---|
| 90-100 → S | {90..100} | ≥101 |
| 80-89 → A | {80..89} | ≤ -2 |
| 70-79 → B | {70..79} | |
| 60-69 → C | {60..69} | |
| 0-59 → D | {0..59} | |
| -1 → NA | {-1} | |

→ Mỗi lớp chọn 1 giá trị đại diện để test.

#### Quy trình (3 bước)
1. Liệt kê valid + invalid class cho **từng input condition**.
2. Tạo tất cả tổ hợp valid (cross product).
3. Tạo tổ hợp **chỉ chứa đúng 1 invalid** ở 1 condition.

---

### 3.8. BLACK-BOX KỸ THUẬT 2 — **Boundary Value Analysis** (境界値分析)

#### Ý tưởng
Bug thường nằm ở **chỗ điều kiện đổi giá trị** (boundary). Test ở:
- Cận hợp lệ nhỏ nhất / lớn nhất.
- Ngay bên ngoài cận (invalid).
- Các điểm chuyển đổi trong spec.

#### Ví dụ
Spec: `if (score > 90) → "S"`
- Test 90 → phát hiện sai (đáng lẽ S, lại không).
- Test 101 → phát hiện sai (đáng lẽ ERROR, lại S).

Đúng phải là: `if (score >= 90 && score <= 100)`.

#### Ví dụ chuyển 10 → 2 (0 ≤ x < 16)
| Boundary | Edge & ngoài |
|---|---|
| 0,1 (1 bit) | 0 (min valid) |
| 2,3 (2 bit) | 15 (max valid) |
| 4,7 (3 bit) | -1 (invalid) |
| 8,15 (4 bit) | 16 (invalid) |

---

### 3.9. (Tham khảo) **Orthogonal Array** (直交表)
Cho n chức năng cần tổ hợp: thay vì test C(n,2) tổ hợp, dùng bảng trực giao để giảm số test mà vẫn cover tổ hợp 2 chức năng.

3 bước tạo:
1. Nhân đôi mỗi hàng.
2. Thêm cột mới với 0/1 luân phiên.
3. XOR cột cũ với cột mới → tạo cột mới.

**Ý nghĩa**: nghiên cứu của Kuhn (2004) chỉ ra ~70-95% bug được phát hiện chỉ với tổ hợp 1 hoặc 2 chức năng.

---

## PHẦN 4 — WHITE-BOX TESTING & RANDOM TESTING — Lec 06

### 4.1. Triết lý White-box

- **Định nghĩa**: phương pháp test dựa vào **cấu trúc bên trong** của source code (chủ yếu là flowchart, control flow graph) để thiết kế test case.
- **Điểm khác biệt với Black-box**:
  - Black-box: nhìn spec, không quan tâm code → kiểm tra "phần mềm có làm đúng spec không?"
  - White-box: nhìn code, không quan tâm spec → kiểm tra "mọi đường đi trong code đã được chạy chưa?"
- Lưu ý: White-box **KHÔNG kiểm tra** "có đúng spec hay không" — chỉ kiểm tra "có chạy hết các đường code hay không". Vì vậy white-box **chỉ là bổ trợ** cho black-box.

#### Tại sao cần White-box dù đã có Black-box?
- Black-box dễ bỏ sót **tổ hợp điều kiện phức tạp** (ví dụ: kết hợp các flag, các case đặc biệt mà spec không nêu rõ).
- Black-box không phát hiện được lỗi do **chính code gây ra** (ví dụ: nhánh dead code, biến chưa khởi tạo).
- Thực tế: làm black-box trước → đo C0, C1 → nếu thấp thì bổ sung test case white-box.

---

### 4.2. Ba kỹ thuật White-box (cần thuộc lòng)

| Ký hiệu | Tên (JP) | Tên (EN) | Yêu cầu |
|---|---|---|---|
| **C0** | 命令網羅 | Statement coverage | Mọi câu lệnh được thực thi ít nhất 1 lần |
| **C1** | 分岐網羅 | Branch / Decision coverage | Mọi nhánh điều kiện được đi cả T và F ít nhất 1 lần |
| **C2** | 条件網羅 | Condition coverage | Mọi tổ hợp T/F của các điều kiện con được kiểm tra |

#### Công thức tính (CỐT LÕI)

```
C0 = (số statement đã chạy) / (tổng số statement executable)
C1 = (số nhánh T/F đã đi qua) / (tổng số nhánh T/F của mọi condition)
C2 = (số tổ hợp T/F đã chạy) / (tổng số tổ hợp T/F khả thi)
```

---

### 4.3. ★ ĐỊNH NGHĨA "STATEMENT EXECUTABLE" — DÒNG NÀO TÍNH, DÒNG NÀO KHÔNG

Đây là phần **rất hay gây nhầm lẫn**. Trước khi tính C0, bạn PHẢI **định nghĩa rõ** dòng nào là một "executable statement".

#### Quy ước phổ biến (mà giảng viên dùng trong các bài tập)

| Loại dòng | Có tính là statement? | Ghi chú |
|---|---|---|
| Lệnh gán (`x = 5;`) | ✓ Có | Là statement điển hình |
| Lệnh khai báo (`int x;`) | ✓ Có | (giáo trình lec 06 đếm là statement, có thể tuỳ định nghĩa) |
| Lệnh khai báo + gán (`int x = 0;`) | ✓ Có | Tính 1 statement |
| `printf(...)`, gọi hàm | ✓ Có | Là statement |
| `return ...;` | ✓ Có | Khi chạy đến → thoát hàm ngay |
| Header của `if`, `for`, `while` | ✓ Có | Là statement chứa condition |
| Body của `if/else/for/while` | ✓ Có (mỗi lệnh trong body) | Đếm riêng từng dòng |
| Dấu `}` đóng block | ✗ KHÔNG | Không phải statement (giáo trình ghi rõ) |
| `else { ` (riêng từ khoá `else`) | ✗ KHÔNG | Phần `else` không phải statement độc lập |
| Dòng trống, comment | ✗ KHÔNG | Bỏ qua |

Lưu ý: **Khi làm bài thi**: bạn nên đếm `int sum;` và `sum = 0;` là 2 statement riêng nếu khai báo và gán nằm trên 2 dòng. Nếu là `int sum = 0;` thì đếm là 1.

#### Ý nghĩa "đã chạy" (executed)

Một statement được coi là "đã chạy" khi:
- Có ít nhất 1 test case làm cho luồng điều khiển đi qua statement đó.
- Với `for`/`while`: dòng condition được tính chạy NẾU vòng lặp được tiến vào (kiểm tra điều kiện ≥ 1 lần).
- Với `return` giữa hàm: các dòng sau `return` **không được chạy** trong test case đó.

---

### 4.4. ★ VÍ DỤ TỪNG BƯỚC — TÍNH C0 & C1 CHI TIẾT

#### Code mẫu (giống lecture 06):
```c
void foo(int x, int y){       // (a) header hàm
    int sum, n;               // (1) khai báo
    sum = 0;                  // (2) gán
    for (n = 0; n < x; n++){  // (3) header for - điều kiện n<x
        sum += n;             // (4) body for
    }                         // - } đóng for: KHÔNG đếm
    if (sum < y){             // (5) condition sum<y
        printf("%d\n", sum);  // (6) body của T-branch
    }                         // - } KHÔNG đếm
    else{                     // - else KHÔNG đếm riêng
        printf("%d\n", y);    // (7) body của F-branch
    }                         // - } KHÔNG đếm
}                             // - } đóng hàm: KHÔNG đếm
```

#### Tổng kết
- **Tổng statement executable** = 7 (đánh số (1)-(7))
- **Tổng condition** = 2 (`n < x` ở dòng 3, `sum < y` ở dòng 5)
- **Tổng nhánh T/F** = 2 × 2 = 4

#### Bước 1 — Test case #1: `x=1, y=0`

Mô phỏng thực thi:
| Dòng | Có chạy không? | Vì sao? |
|---|---|---|
| (1) `int sum, n;` | ✓ | Luôn chạy đầu hàm |
| (2) `sum = 0;` | ✓ | Luôn chạy |
| (3) `for (n=0; n<x; n++)` | ✓ | Vào kiểm tra cond: 0<1=T → vào body; sau đó n=1, 1<1=F → thoát |
| (4) `sum += n;` | ✓ | Chạy 1 lần (n=0) → sum=0 |
| (5) `if (sum < y)` | ✓ | Kiểm tra: 0<0 = **F** |
| (6) `printf sum` | ✗ | F-branch → bỏ qua |
| (7) `printf y` | ✓ | Vào else |

**Statement đã chạy**: 6/7 → **C0 = 6/7 ≈ 85.7%**

**Phân tích nhánh**:
- Cond `n<x` (dòng 3): đã đi cả T (n=0<1) và F (n=1<1 fail). → **T:✓, F:✓**
- Cond `sum<y` (dòng 5): chỉ đi F. → **T:✗, F:✓**

→ **C1 = 3/4 = 75%**

#### Bước 2 — Bổ sung test case #2: `x=1, y=1`

| Dòng | Chạy? |
|---|---|
| (1)-(4) | ✓ (tương tự case 1) |
| (5) `if (sum<y)` | ✓ - 0<1 = **T** |
| (6) `printf sum` | ✓ |
| (7) `printf y` | ✗ |

**Hợp 2 test case**:
- Statement: tất cả 7 dòng đều đã chạy ít nhất 1 lần → **C0 = 7/7 = 100%** ✓
- Nhánh: cond `n<x` đủ T+F (từ case 1); cond `sum<y` đủ T (case 2) + F (case 1) → **C1 = 4/4 = 100%** ✓

#### Bước 3 — Tính C2 (condition coverage)

Tổng tổ hợp T/F của 2 condition `n<x` và `sum<y` = 4 (TT, TF, FT, FF). Nhưng trong code này, 2 condition không nằm cùng 1 if (chúng ở 2 chỗ khác nhau), nên C2 thường chỉ tính cho **các condition ghép trong cùng 1 expression** (kiểu `if (A && B)`).

Trong ví dụ trên, mỗi condition độc lập → **C2 ≈ C1** trong trường hợp này.

---

### 4.4-bis. ★ VÍ DỤ BỔ SUNG — HÀM `is_prime` (return giữa hàm)

Ví dụ này nhấn mạnh điểm bẫy: khi gặp `return` ở giữa, **các dòng sau KHÔNG được chạy** trong test case đó.

```c
int is_prime(int n){
    int k;                          // khai báo — không đếm
    if ( n < 2 ){                   // điều kiện 1
        return 0;                   // S1
    }
    for ( k = 2; k < n; k++ ){      // điều kiện 2
        if ( n % k == 0 ){          // điều kiện 3
            return 0;               // S2
        }
    }
    return 1;                       // S3
}
```

**Test case A: `is_prime(1)`**

| Bước | Dòng | Chạy? | Kết quả |
|---|---|---|---|
| 1 | `if (1 < 2)` | ✓ | **T** → vào nhánh return |
| 2 | `return 0` (S1) | ✓ | Hàm KẾT THÚC ngay |
| — | S2, S3 | ✗ | Không bao giờ chạy sau return |

**Test case B: `is_prime(2)`**

| Bước | Dòng | Chạy? | Kết quả |
|---|---|---|---|
| 1 | `if (2 < 2)` | ✓ | **F** → bỏ qua |
| 2 | `for (k=2; 2<2)` | ✓ | **F** → không vào loop |
| 3 | `return 1` (S3) | ✓ | — |

**Tổng hợp 2 test case**:

| Statement | n=1 | n=2 | Tổng |
|---|---|---|---|
| S1 (return 0 đầu hàm) | ✓ | ✗ | ✓ |
| S2 (return 0 trong for) | ✗ | ✗ | ✗ |
| S3 (return 1) | ✗ | ✓ | ✓ |

→ **C0 = 2/3 ≈ 66.7%** (S2 chưa được chạy).

| Condition | n=1 | n=2 | T | F |
|---|---|---|---|---|
| `n<2` | T | F | ✓ | ✓ |
| `k<n` (for) | — | F | ✗ | ✓ |
| `n%k==0` | — | — | ✗ | ✗ |

→ **C1 = 3/6 = 50%** (đáp án lecture).

> Lưu ý: **Bẫy thi**: Để tăng C1 → cần thêm `is_prime(4)`: vào for (T) → gặp `4%2==0` (T) → return 0 (S2 chạy).

---

### 4.4-tris. ★ VÍ DỤ BỔ SUNG — Password check (tổ hợp infeasible)

Code logic check password:
```
START → [length(password) ≥ 6?]
  F → print "No" → END
  T → [password ≠ username?]
      F → print "No" → END
      T → print "OK" → END
```

**Tổ hợp T/F cho 2 condition** (length≥6, pass≠user):

| # | length≥6 | pass≠user | Kết quả | Có khả thi? | Test case |
|---|---|---|---|---|---|
| 1 | F | — | "No" | ✓ | `("taro", "")` |
| 2 | T | F | "No" | ✓ | `("momotaro", "momotaro")` |
| 3 | T | T | "OK" | ✓ | `("taro12", "foobar")` |
| 4 | **F** | **F** | — | ✗ KHÔNG | (length đã F thì không kiểm tra điều kiện 2) |

→ Tổ hợp (F, F) là **infeasible** (không thể thực thi do short-circuit / cấu trúc luồng). **Bỏ qua khi tính C2**.

→ **C2 = 3/3 = 100%** (chỉ tính 3 tổ hợp khả thi).

> Nguyên tắc: **Quy tắc khi gặp tổ hợp infeasible**: Mẫu số của C2 = số tổ hợp **khả thi**, không phải `2ⁿ` máy móc. Phải đọc luồng để xác định tổ hợp nào không thể xảy ra.

---

### 4.5. ★ PHÂN BIỆT C1 vs C2 — KHI NÀO KHÁC NHAU?

C1 và C2 chỉ **khác nhau rõ rệt** khi 1 if/while có **nhiều condition con ghép bằng && hoặc ||**.

#### Ví dụ (giáo trình lec 06)
```c
if (x > 0) {
    A;
} else {
    B;
}
if (y > 0) {
    C;
} else {
    D;
}
```

Có **2 condition độc lập** (`x>0` và `y>0`) → tổng 4 tổ hợp T/F.

| Test case | x>0 | y>0 |
|---|---|---|
| ① x=1, y=1 | T | T |
| ② x=0, y=0 | F | F |

- **C1 = 100%** (mỗi if đều thấy cả T và F).
- **C2 = 50%** (chỉ test 2/4 tổ hợp: TT và FF, còn thiếu TF và FT).

#### Ví dụ khác — 2 condition trong 1 if
```c
if (x > 0 && y > 0) {
    A;
} else {
    B;
}
```

- C1: chỉ cần đi vào A và vào B 1 lần → 2 test case là đủ.
- C2: cần test cả 4 tổ hợp (T,T), (T,F), (F,T), (F,F) → 4 test case.

**Lưu ý lập trình**: ngôn ngữ C dùng **short-circuit evaluation**. Khi `x>0 = F` thì `y>0` không được tính → tổ hợp (F,T) và (F,F) thực tế không khác nhau về luồng. Trong bài thi, ta thường **bỏ qua short-circuit** và đếm đủ 4 tổ hợp.

---

### 4.6. ★ QUAN HỆ BAO HÀM — RẤT DỄ RA THI

```
        C2 = 100%  ⇒  C1 = 100%  ⇒  C0 = 100%
        (mạnh nhất)                  (yếu nhất)
```

#### Diễn giải bằng tập hợp
```
{test case đạt C2=100%} ⊂ {test case đạt C1=100%} ⊂ {test case đạt C0=100%}
```

#### ✗ SAI LẦM PHỔ BIẾN
> "C1 ≤ C0 luôn đúng" — **SAI**!

Quan hệ bao hàm trên CHỈ áp dụng khi coverage = 100%. Với coverage <100%, không có quan hệ thứ tự cố định.

**Phản ví dụ**:
```c
if (x > 0) {
    A;       // 1 statement
} else {
    B;       // 1 statement
    C;       // 1 statement
}
```
- Test case `x = -1` (chỉ đi F):
  - Statements chạy: header if (1) + B (1) + C (1) = 3/4 → **C0 = 75%**
  - Nhánh đã đi: F (chưa đi T) = 1/2 → **C1 = 50%**

Test khác `x = 1`:
  - Statements chạy: header if (1) + A (1) = 2/4 → **C0 = 50%**
  - Nhánh đã đi: T = 1/2 → **C1 = 50%**

→ Tùy test case mà C0 có thể > hay < C1.

---

### 4.7. Tính phức tạp tính toán & Path Coverage

#### C2 bùng nổ tổ hợp
- Với n condition độc lập → 2ⁿ tổ hợp.
- 10 condition → 1024 tổ hợp → khó khả thi.
- **Smartphone state transition**: mỗi màn hình có nhiều icon tap được → tổ hợp tăng theo cấp số nhân.

#### (Tham khảo) Path Coverage
- Yêu cầu mạnh hơn C2: đi qua **mọi path** trong control flow.
- Với vòng lặp có thể chạy 0,1,2,...,n lần → vô hạn path → **không khả thi** ngoại trừ code rất nhỏ.

#### Cyclomatic Number — đo độ phức tạp test
- **Cyclomatic = số condition + 1**.
- Là **số path độc lập tối thiểu** cần test để đạt branch coverage cao.
- Cyclomatic > 10 → code khó test, khó bảo trì.

---

### 4.8. ★ NGUYÊN TẮC CHỌN COVERAGE NÀO TRONG THỰC TẾ

| Tình huống | Coverage tối thiểu |
|---|---|
| Code thông thường, ưu tiên cơ bản | **C0 = 100%** (tối thiểu phải đạt) |
| Có if/else, switch nhiều | **C1 = 100%** (đảm bảo mọi nhánh) |
| Hệ thống critical (medical, aviation) | **C2 = 100%** hoặc cao hơn (MC/DC) |
| Hệ thống lớn | C2 không khả thi → chấp nhận C1 |

**Trong giáo trình**: nhấn mạnh **C0 phải đạt 100%** trước. Còn statement không chạy bao giờ → có thể là dead code hoặc test thiếu nghiêm trọng.

---

### 4.9. Random Testing — Kiểm thử ngẫu nhiên

#### Ý tưởng
Sinh test case **ngẫu nhiên** theo một phân phối xác suất:
- **Uniform distribution** (一様分布): mọi input đều như nhau.
- **Normal distribution** (正規分布): tập trung quanh giá trị TB.
- **Poisson distribution** (ポアソン分布): sự kiện hiếm trong đơn vị thời gian (ví dụ: số request/giây đến server).

#### Vì sao chọn Poisson?
- Mô phỏng tải thực: số request đến server, số khách hàng đến quầy, … đều theo Poisson.
- Giúp test gần với **vận hành thực tế** hơn là chỉ uniform.

#### Ưu - Nhược

| Ưu điểm | Nhược điểm |
|---|---|
| Tự động sinh số lượng lớn test case | Không kiểm theo spec |
| Có thể tìm case mà test designer không nghĩ ra | Coverage thấp/test case (so với có chủ đích) |
| Mô phỏng tải thực | Cần định nghĩa "expected output" → khó tự động |

---

### 4.10. Các loại test phi chức năng (tham khảo)
- **Performance test**: response time, processing speed.
- **Storage test**: dung lượng memory, disk cần thiết.
- **Stress test**: dưới tải quá mức (overload state).
- **Security test**: kiểm thử bảo mật.

---

### 4.11. Phạm vi áp dụng các kỹ thuật

| Phương pháp | Phạm vi áp dụng |
|---|---|
| **Black-box** | Unit → Integration → System → Acceptance (rộng nhất) |
| **White-box** | Unit + integration nhỏ (system: C1/C2 không khả thi vì code lớn) |
| **Random** | Tìm lỗi bất ngờ, mô phỏng vận hành thực |

---

### 4.12. ★ CHECKLIST KHI LÀM BÀI TÍNH COVERAGE (đề thi)

1. **Đánh số** từng dòng code có thể là statement.
2. **Loại bỏ** `}`, `else` đơn, dòng comment, dòng trống.
3. **Đếm tổng số condition** (mỗi `if`, `while`, `for` là 1).
4. **Tổng nhánh** = 2 × số condition (T + F mỗi cái).
5. Với MỖI test case → mô phỏng từng dòng → đánh dấu chạy/không.
6. **Hợp các test case** lại → đếm số dòng/nhánh đã chạy.
7. Áp dụng công thức.
8. Kiểm tra lại: C0 dùng số statement, C1 dùng số nhánh, đừng nhầm.

---

### 4.13. ★ 7 LỖI HAY SAI KHI TÍNH COVERAGE

Tổng hợp các bẫy thường gặp trong đề thi — đọc kỹ trước khi làm bài:

1. **`}` KHÔNG phải statement** — đừng đếm dấu đóng ngoặc, dấu `else` đơn, comment, dòng trống.
2. **`return` kết thúc hàm** — mọi dòng phía sau `return` trong test case đó đều **không được chạy** (ảnh hưởng cả C0 lẫn C1).
3. **`for` header tạo 2 slot T/F** — vào loop = T, thoát loop = F. Đừng quên slot F khi loop đã thực thi.
4. **Khai báo biến** (`int k;`) — quy ước trong lecture có thể đếm hoặc không đếm tuỳ giáo viên; trong bài thi hãy ghi rõ giả định.
5. **C2 bùng nổ tổ hợp** — `n` condition độc lập → `2ⁿ` tổ hợp; với code thực tế khó đạt 100%.
6. **Tổ hợp infeasible** — phải BỎ QUA khi tính C2; mẫu số là số tổ hợp **khả thi**, không phải `2ⁿ` máy móc (xem ví dụ Password check).
7. **Quan hệ bao hàm chỉ đúng ở 100%** — `C2 ⇒ C1 ⇒ C0` chỉ đúng khi cả ba = 100%. Ở mức partial, có thể `C1 > C0` (xem phản ví dụ ở mục 4.6).

> Mẹo: **Mẹo**: Khi đề thi đưa ra code có `return` giữa hàm hoặc `if (A && B)` → khả năng cao là đề muốn bẫy về **bỏ sót statement** hoặc **infeasible combination**.

---

## PHẦN 5 — ĐÁNH GIÁ TEST & ĐỘ TIN CẬY — Lec 08

### 5.1. Vì sao phải đánh giá hoạt động test?

Test là **hoạt động đảm bảo chất lượng** (quality assurance) cho phần mềm. Lý tưởng:
> Test hoàn hảo ⇒ không còn fault ⇒ không xảy ra failure.

Nhưng thực tế **không bao giờ đạt được sự hoàn hảo**. Do đó cần một cách **đo lường** xem hoạt động test đến đâu đã đủ tốt, đã sẵn sàng release chưa.

#### Ba góc nhìn đánh giá

| Góc nhìn | Đo bằng | Câu hỏi |
|---|---|---|
| **Bao phủ** (coverage) | C0/C1/C2 | "Đã chạy hết các đường code chưa?" |
| **Tỷ lệ giải quyết bug** | bug đã fix / tổng bug | "Đã sửa bao nhiêu % bug?" |
| **Vận hành** | MTBF | "Hệ thống chạy được bao lâu mà không lỗi?" |

```
Bug resolution rate = (số bug đã fix) / (tổng số bug)
```

#### Vấn đề mấu chốt
> Lưu ý: **KHÔNG ai biết "tổng số bug" thực sự là bao nhiêu**.

Giáo sư so sánh: cũng như **không ai biết 1 đời người mắc bệnh mấy lần**. Bệnh = failure, fault = vi khuẩn/virus, error = hành vi nhiễm bệnh.

→ Vì không biết, ta phải **ước lượng bằng thống kê**.

---

### 5.2. ★ PHƯƠNG PHÁP ① — **Capture-Recapture** (捕獲・再捕獲)

#### Nguyên tắc: Ý tưởng thống kê cốt lõi

Đây là phương pháp **kinh điển của sinh thái học**, dùng để đếm cá trong hồ mà không cần bắt hết.

**Giả định cốt lõi**: Tỷ lệ trong mẫu = tỷ lệ trong tổng thể.

#### Ví dụ trực quan (cá hồ Biwa)
1. Bắt 10 con cá → đánh dấu → thả lại hồ.
2. Đợi chúng "trộn lẫn" với đàn cá còn lại.
3. Bắt lần 2 (giả sử bắt 10 con). Đếm thấy 2/10 con có dấu.

**Lập luận**:
```
Tỷ lệ cá có dấu trong lần 2 = Tỷ lệ cá có dấu trong toàn hồ
     2/10                  =      10/N
N = 10 × 10 / 2 = 50
```
→ Trong hồ có ~50 con; trừ 10 con đã bắt lần 1 → còn ~40 con chưa bắt.

#### Áp dụng cho phần mềm (chuyển ẩn dụ)

| Sinh thái | Phần mềm |
|---|---|
| Cá có dấu | Bug nhân tạo do dev cài vào |
| Cá không dấu | Bug thật |
| Bắt lần 2 | Test |
| Tổng cá trong hồ | Tổng bug thật + bug nhân tạo |

**Công thức**:
- Cài **n** bug nhân tạo (như "đánh dấu" n con cá).
- Test phát hiện: x bug nhân tạo (trong tổng n) + y bug thật.
- Giả định: **tỷ lệ phát hiện bug nhân tạo = tỷ lệ phát hiện bug thật**.

```
n      ?         (n: tổng bug nhân tạo, ? : tổng bug thật)
─  =  ───        (x: NT đã phát hiện, y: thật đã phát hiện)
x      y

→  Tổng bug thật ước lượng = n × y / x
```

#### Vì sao phương pháp này **ước lượng THẤP HƠN** thực tế?

Nguyên tắc: **Bug nhân tạo do dev cố ý tạo ra → thường "không tự nhiên"**:
- Quá rõ ràng, dễ phát hiện hơn bug thật.
- Tester (đặc biệt nếu biết có bug nhân tạo) sẽ tìm thấy nhanh.

→ Kết quả: **x lớn hơn thực tế** (NT bị phát hiện nhiều), **y nhỏ hơn thực tế** (bug thật vẫn ẩn).
→ Ước lượng `n × y / x` bị **thấp hơn** thực tế.

#### Tâm lý kỹ sư (vấn đề thực tế)
- Kỹ sư không thích "tự cài bug" — cảm thấy phản logic công việc.
- Bug giả thường bị làm "qua loa" → càng dễ phát hiện → bias mạnh hơn.

---

### 5.3. ★ PHƯƠNG PHÁP ② — **Two-Stage Edit** (２段階エディット法)

Đây là **cải tiến** của capture-recapture: không cần cài bug nhân tạo.

#### Nguyên tắc: Ý tưởng chuyển hoá

Thay vì cài bug nhân tạo, ta dùng **chính bug team A đã tìm** làm "đánh dấu" cho team B.

#### Thuật toán

1. **Team A** test trước → tìm **a** bug, ghi nhật ký, **giấu khỏi team B**.
2. **Team B** test sau (không biết A đã tìm gì) → tìm **b** bug.
3. So sánh: trong b bug của team B, có **c** bug trùng với team A.

#### Phép suy luận thống kê

Team A đã "đánh dấu" `a` bug. Team B tìm được `b` bug; trong đó `c` đã "có dấu" (đã được A tìm).

Áp dụng cùng nguyên lý capture-recapture:
```
a         T          (T = tổng bug thật)
─   =   ─────
c         b

→  T = a × b / c
```

#### Công thức (THUỘC LÒNG)

```
Tổng bug ước lượng     T = (a × b) / c
Bug A chưa tìm thấy    = T − a       = ab/c − a
Bug còn chưa phát hiện = T − a − b + c   (vì A và B đã tìm a + b − c bug riêng biệt)
```

**Trừ +c ở cuối** là để tránh đếm 2 lần các bug trùng (inclusion-exclusion).

#### Ví dụ tính (đề bài lec 08)

**Ví dụ 1**: a=10, b=50, c=5
- T = 10 × 50 / 5 = **100 bug**.
- Đã tìm tổng cộng = 10 + 50 − 5 = 55 bug (loại trùng).
- Còn lại = 100 − 55 = **45 bug**.

**Ví dụ 2**: a=100, b=80, c=20
- T = 100 × 80 / 20 = **400 bug**.
- Đã tìm = 100 + 80 − 20 = 160.
- Còn lại = 400 − 160 = **240 bug**.

#### Đặc điểm

| Ưu | Nhược |
|---|---|
| Không cần bug nhân tạo | Cần 2 team độc lập → tốn 2× chi phí |
| Dùng bug thật → ước lượng đáng tin hơn | Vẫn ước lượng *thấp hơn* thực tế |
| Đơn giản công thức | Cần 2 team test độc lập (giấu kết quả với nhau) |

#### Vì sao vẫn underestimate?
Vì 2 team thường **có cùng skill bias**: chỗ A khó phát hiện thì B cũng khó. Bug **khó phát hiện cho cả 2 team** vẫn ẩn → c không phản ánh đầy đủ overlap thực sự.

---

### 5.4. ★★ PHƯƠNG PHÁP ③ — **Software Reliability Growth Model (SRGM)**

Đây là phương pháp **nâng cao nhất** trong chương 8, dùng **lý thuyết xác suất** để fit đường cong tăng trưởng số bug phát hiện theo thời gian.

#### Nguyên tắc: Tại sao gọi là "Growth"?

Vẽ đồ thị **số bug tích luỹ phát hiện vs. thời gian test**, ta thấy có **3 pha**:

```
Bug
tích luỹ
   ↑
   │              ___________ ← Pha hội tụ (saturation): bug khó tìm dần
   │           ↗
   │       ↗     ← Pha tăng nhanh (growth): tìm thấy nhiều
   │    ↗
   │ ↗            ← Pha chuẩn bị (preparation): mới bắt đầu, chậm
   └────────────────→ Thời gian test
```

Đường cong này gọi là **growth curve** (成長曲線).

#### Mô hình Gompertz

Lịch sử: được dùng từ thế kỷ 19 cho dân số, sự sống.

```
E(t) = K · a^(b^t)       với 0 < a < 1, 0 < b < 1, K > 0
```

- **K** = giá trị tới hạn (tổng số bug khi t → ∞).
- a, b: tham số hình dạng.

Dùng để **dự đoán**: bao giờ đạt 95% × K thì có thể release.

---

#### Mô hình NHPP (Non-Homogeneous Poisson Process)

##### Vì sao chọn Poisson?

Nguyên tắc: **Quá trình Poisson** mô hình hoá các "sự kiện hiếm trong thời gian":
- Cuộc gọi đến tổng đài.
- Tai nạn giao thông trong 1 phút.
- **Bug phát hiện trong 1 đơn vị thời gian test**.

Trong Poisson **đồng nhất (HPP)**: số sự kiện trong thời gian t có **xác suất**:
```
P(N(t) = n) = (λt)ⁿ · e^(−λt) / n!
```
- E[N(t)] = λt → tăng tuyến tính.
- **Vấn đề**: nếu thật sự tuyến tính → bug vô hạn theo thời gian. Vô lý!

##### NHPP — biến λ thành hàm theo thời gian h(t)

Đổi λ thành **intensity function** h(t):
```
H(t) = ∫₀ᵗ h(x) dx    (mean value function — số bug TB tới thời điểm t)

P(N(t) = n) = H(t)ⁿ · e^(−H(t)) / n!
```

→ H(t) có thể **bão hoà** (saturation) khi t lớn → khắc phục được vấn đề HPP.

##### Giả định cốt lõi của hầu hết NHPP

> **Tốc độ phát hiện bug tỷ lệ thuận với số bug còn lại** (chưa phát hiện).

```
h(t) = b(t) · (a − H(t))

Trong đó:
- a: tổng bug khi t → ∞
- a − H(t): số bug còn lại
- b(t): hệ số tỷ lệ (proportionality coefficient)
```

Nguyên tắc: **Trực giác**: càng còn nhiều bug → càng dễ tìm; càng test lâu → bug còn ít → tìm ngày càng khó.

#### Giải phương trình → ra mô hình cụ thể

##### Mô hình 1 — **Exponential SRGM** (指数形)

**Giả định**: b(t) = b (hằng số) → tốc độ phát hiện bug/đơn vị thời gian không đổi.

Giải `dH/dt = b(a − H)` với điều kiện đầu H(0) = 0:
```
H(t) = a · (1 − e^(−bt))
```

- **a** = tổng số bug khi t → ∞.
- **b** = bug detection rate.

Đồ thị: **Hình dạng**: tăng nhanh ngay từ đầu, sau đó bão hoà về a.

##### Mô hình 2 — **Delayed S-shaped SRGM** (遅延S字形)

**Giả định khác biệt**: trong phần mềm phức tạp, tìm bug có **3 bước**:
1. Phát hiện *failure* (thấy hiện tượng sai).
2. Điều tra *nguyên nhân*.
3. Xác định *fault* (bug thực sự).

→ Có **độ trễ** giữa "phát hiện failure" và "tìm ra fault".

Mô hình hoá:
- Số failure phát hiện theo exponential: `m(t) = a(1 − e^(−bt))`.
- Tốc độ tìm fault tỷ lệ với hiệu `m(t) − H(t)` (failure đã thấy nhưng chưa tìm được fault).

Giải PT vi phân:
```
H(t) = a · (1 − (1 + bt) · e^(−bt))
```

Đồ thị: **Hình dạng**: hình **chữ S** — đầu chậm, giữa tăng nhanh, cuối bão hoà.

##### So sánh 2 mô hình

| | Exponential | Delayed S-shaped |
|---|---|---|
| Hình dạng | Lõm xuống ngay từ đầu | Hình chữ S |
| Phù hợp | Phần mềm đơn giản | Phần mềm phức tạp |
| Lý do | Phát hiện = tìm fault | Có độ trễ tìm fault |

#### Ứng dụng thực tế

1. **Thu thập data**: ghi (thời gian test, số bug tích luỹ) theo định kỳ.
2. **Fit model** bằng R: dùng `nls()` (non-linear least squares) hoặc maximum likelihood.
3. **Ước lượng a, b**.
4. **Tính khoảng tin cậy 90%**: `a ± 1.645 × √a` (do Poisson có σ = √μ).
5. Quyết định: khi đường cong **gần bão hoà** → đủ test → có thể release.

Lưu ý: **Ước lượng đáng tin** chỉ khi đã test xong ≥ 50-60% (đường cong đã rõ hình dạng).

#### Ví dụ R (lec 08)
```r
model.e = nls(FAULT ~ a*(1-exp(-b*TIME)),
              data=d1, start=list(a=200, b=0.2))
# Kết quả: a ≈ 136, b ≈ 0.138
# Khoảng tin cậy 90%: [117, 155]
# Hiện tại t=25 đã có 136 bug → ước lượng 19 bug nữa chưa tìm
```

---

### 5.5. ★ PHƯƠNG PHÁP ④ — **Bug Density**

#### Nguyên tắc: Ý tưởng đơn giản — dựa vào kinh nghiệm quá khứ

Nếu các dự án **tương tự** trước đây có mật độ bug X bug/KLOC, thì dự án hiện tại có **quy mô Y KLOC** sẽ có khoảng X × Y bug.

#### Công thức
```
Tổng bug ước lượng = (bug density quá khứ, bug/KLOC) × (quy mô hiện tại, KLOC)
```

#### Vì sao phương pháp đơn giản này lại **đủ tốt**?
- LOC tương quan mạnh với số bug (đây là phát hiện thực nghiệm có cơ sở).
- Nếu cùng team, cùng domain, cùng quy trình → mật độ bug ổn định.
- Không cần data phức tạp như SRGM.

#### Vì sao không nên dùng làm cách duy nhất?
- Chỉ chính xác khi dự án mới **rất giống** dự án quá khứ (team, công nghệ, domain…).
- Không phản ánh **chất lượng test** hiện tại.

#### Ví dụ (đề tủ — bài tập 2 lec 08)
- Dự án mới: 20 KLOC. Mật độ quá khứ: 2.5 bug/KLOC.
- Tổng bug ước lượng = 2.5 × 20 = **50 bug**.
- Đã tìm 38 bug → còn lại 50 − 38 = **12 bug** (24%).

---

### 5.6. ★ MTBF — Mean Time Between Failure

#### Định nghĩa
**Thời gian trung bình giữa 2 lần failure liên tiếp**.

```
[Failure] ── khoảng t1 ── [Failure] ── khoảng t2 ── [Failure] ...

MTBF = (t1 + t2 + ... + tn) / n
```

#### Vì sao MTBF quan trọng?
- Đo từ **góc vận hành** (operability): người dùng quan tâm "chạy bao lâu thì lỗi", không quan tâm coverage.
- MTBF dài → user tin cậy hệ thống.

#### Điều kiện sử dụng đúng
Nguyên tắc: **MTBF chỉ có ý nghĩa nếu môi trường test = môi trường vận hành thực**.
- Nếu test theo input "lý thuyết" (uniform) mà thực tế vận hành theo Poisson → MTBF không phản ánh đúng.
- → Cần **Random testing với phân phối phù hợp** (ví dụ Poisson cho server load).

---

### 5.7. ★ TỔNG QUAN — KHI NÀO DÙNG PHƯƠNG PHÁP NÀO?

| Phương pháp | Khi dùng | Độ chính xác | Chi phí |
|---|---|---|---|
| Capture-recapture | Có khả năng cài bug nhân tạo | Thấp (underestimate) | Trung bình |
| **Two-stage edit** | Có 2 team test độc lập | Trung bình | Cao (2× test) |
| **Exponential SRGM** | Phần mềm đơn giản, có data theo thời gian | Cao | Thấp (chỉ cần data) |
| **Delayed S-shaped SRGM** | Phần mềm phức tạp | Cao | Thấp |
| **Bug density** | Có data dự án tương tự trong quá khứ | Trung bình | Rất thấp |
| **MTBF** | Đánh giá độ tin cậy vận hành | - | Cao (test lâu) |

#### Logic chọn phương pháp
1. **Có data lịch sử?** → Bug density (nhanh, đơn giản).
2. **Có ngân sách 2 team?** → Two-stage edit.
3. **Có data theo thời gian?** → SRGM (đáng tin nhất).
4. **Quan tâm trải nghiệm vận hành?** → MTBF.

---

## PHẦN 6 — KỸ THUẬT LẬP TRÌNH (XP, TDD) — Lec 09

### 6.1. 6 nguyên tắc viết code

1. **Dễ đọc, dễ hiểu**: indent, blank line tách block.
2. **Phòng tránh lỗi**: dùng `{}` cả khi 1 lệnh; tránh tái sử dụng biến.
3. **Cấu trúc đơn giản**: không `goto`; ít rẽ nhánh.
4. **Không phụ thuộc môi trường**: `sizeof(int)`, `#ifdef`.
5. **Comment hợp lý**: meaningful chunk, không cần với code đã đủ rõ.
6. **Dễ thay đổi**: không hard-coding → dùng macro.

### 6.2. Snake case vs Camel case
- **snake_case**: dùng `_`. Phổ biến trong C (`file_name`, `get_file_size`).
- **camelCase**: chữ in hoa ở từ kế. Phổ biến trong Java (`fileName`, `getFileSize`).

### 6.3. Tên hàm — chú ý chức năng & return value
- Yes/No → `is_xxx`, `has_xxx`.
- Verb-noun: `get_length()`, `move_to()`, `sort()`, `copy_array()`, `is_leap_year()`.

### 6.4. **Cyclomatic Number** (サイクロマティック数) ★ — RẤT DỄ HỎI

Định nghĩa: **số vòng lặp độc lập trong flowchart** = **số condition + 1**.

- = 1: code không có nhánh (đơn giản nhất).
- > 10: bảo trì xấu (nghiên cứu thực nghiệm).
- Là chỉ số đo độ phức tạp của McCabe.

### 6.5. Hard-coding & Macro

**Hard-coding** = viết trực tiếp số/chuỗi vào source.

**Ưu điểm của macro/constant**:
1. **Dễ thay đổi**: sửa 1 chỗ.
2. **Dễ nắm bắt ý nghĩa**: số `256` có thể mang nhiều ý nghĩa khác nhau.
3. **Dễ quản lý cấu hình**: gom mọi setting lên đầu file.

Quy ước: macro VIẾT HOA, biến viết thường (phân biệt rõ).

### 6.6. **Refactoring**
- "Cải thiện code mà không thay đổi chức năng".
- Phát hiện qua "code smell" (mùi xấu): vd. *duplicated code*.

#### Ví dụ refactor (bài tập 3 - Lec 09)
Trước:
```c
x = 0;
for (i = 0; i < 4; i++) {
    if (i == 0) p = 1;
    if (i == 1) p = 2;
    if (i == 2) p = 4;
    if (i == 3) p = 8;
    x += bin[i] * p;
}
```
Sau (đơn giản hơn):
```c
x = 0; p = 1;
for (i = 0; i < 4; i++) {
    x += bin[i] * p;
    p *= 2;
}
```

### 6.7. **XP** (eXtreme Programming) — 12 practices

| # | Tên | Ghi chú |
|---|---|---|
| 1 | Planning game | Kế hoạch nhỏ, lặp |
| 2 | Small releases | Vài tháng/release |
| 3 | **Metaphor** | Hình tượng hoá để team hiểu chung |
| 4 | Simple design | Không over-design |
| 5 | **Testing** (test first) | Viết test trước code |
| 6 | **Refactoring** | Liên tục cải thiện |
| 7 | **Pair programming** | 2 người 1 máy |
| 8 | Collective ownership | Ai cũng sửa được code |
| 9 | Continuous integration | Tích hợp nhiều lần/ngày |
| 10 | 40-hour week | Không OT |
| 11 | On-site customer | Khách hàng gần dev |
| 12 | Coding standards | Quy ước thống nhất |

### 6.8. **Test-Driven Development (TDD)** ★

Vòng lặp:
```
① Viết test case (ban đầu sẽ thất bại)
② Chạy test → fail
③ Code đủ để test pass
④ Test lại → pass
⑤ Refactor (giữ chức năng)
↩︎ Quay lại ①
```

**Đặc điểm**:
- Mục tiêu rõ ràng (test = spec cụ thể).
- Khó bỏ sót bug do test chạy thường xuyên.

---

## PHẦN 7 — QUẢN LÝ CHẤT LƯỢNG & METRICS — Lec 12

### 7.1. Khái niệm chất lượng
> "Mức độ đáp ứng requirements" — bao gồm cả "must-be" (đương nhiên phải có).

### 7.2. **6 loại Maintenance** (theo ISO 14764-2006) ★ — DỄ RA THI

| Loại | Khi nào? |
|---|---|
| **Adaptive** (適応) | Khi môi trường (OS, lib, hardware) thay đổi |
| **Corrective** (是正) | Sửa bug đã xảy ra sau khi vận hành |
| **Emergency** (緊急) | Corrective khẩn cấp, không kế hoạch |
| **Enhancement** (改良) | Thêm chức năng / cải tiến chức năng cũ |
| **Perfective** (完全化) | Cải tiến tương lai (chưa có vấn đề) |
| **Preventive** (予防) | Phát hiện vấn đề TRƯỚC KHI thành failure |

**Câu hỏi điển hình**: Phân biệt **Corrective** vs **Preventive**?
- Corrective: vấn đề ĐÃ xuất hiện rồi xử lý.
- Preventive: xử lý TRƯỚC khi vấn đề biểu hiện.

### 7.3. **Regression Test** (回帰テスト)
- Khi sửa code, có thể gây bug ở module khác → phải test lại cả các module liên quan, không chỉ module vừa sửa.

### 7.4. TQC (Total Quality Control) — 6 đặc trưng

1. **Trọng điểm quản lý** (重点管理) - ưu tiên theo QCD.
2. **Quản lý nguồn** (源流管理) - xử lý từ thượng nguồn.
3. **Phòng tái phát** (再発防止) - rút kinh nghiệm.
4. **Dùng data nắm sự thật** (見える化) - đối lập với KKD.
5. **Chuẩn hoá** (標準化) - manual, rule.
6. **PDCA cycle**: Plan → Do → Check → Action.

### 7.5. **Pareto Principle** (80:20 rule) ★

> "80% bug nằm ở 20% module."

- Vẽ **Pareto chart**: bar (số lượng từng item, sắp giảm dần) + đường tích luỹ.
- Dùng để chọn ưu tiên cải thiện.

### 7.6. Software Metrics — 2 metric quan trọng nhất

#### a) **LOC** (Lines Of Code)
- Đo *quy mô* code (không tính comment, blank line).
- Dùng để đo bug density (bug/KLOC).

#### b) **Cyclomatic Number** (McCabe)
- Đo *độ phức tạp*.
- = số nhánh độc lập trong flowchart = số condition + 1.
- Lớn → khó test, khó bảo trì.

### 7.7. Phân tích data với R (cần biết khái niệm)
- **Histogram** & **kernel density estimation**: xem phân phối.
- Phân phối LOC/CC thường "**right-skewed**" → mean > median.
- **Log transformation** (`log(x)` hoặc `log(x+1)`) để dễ phân tích phân phối lệch.

#### Ví dụ thực tế (Lec 12 - dataset CM1):
- LOC trung bình toàn bộ = 29.6; trung vị = 16.
- LOC modules có bug: mean = 62.8, median = 42.5 → **module có bug lớn hơn nhiều**.

---

## PHẦN 8 — DỰ ĐOÁN LỖI & LẬP KẾ HOẠCH TEST — Lec 13

### 8.1. **Fault-Prone Module Analysis**
- Mục đích: dự đoán module nào có khả năng chứa bug → test ưu tiên.
- Dựa trên Pareto: 80% bug ở 20% module → tìm 20% đó.

### 8.2. Quy trình dự đoán đơn giản (1 metric)

```
IF CC > τ (threshold)  THEN  predict "có bug"
                       ELSE  predict "không có bug"
```

### 8.3. Confusion matrix & **Recall / Precision / F-value** ★★★ (CHẮC CHẮN RA THI)

| | Thực: Buggy | Thực: Non-Buggy |
|---|---|---|
| **Predict Buggy** | TP (đúng) | FP (sai) |
| **Predict Non-Buggy** | FN (sai) | TN (đúng) |

#### 3 công thức cốt lõi

```
Recall    = TP / (TP + FN) = TP / (số module thực sự buggy)
Precision = TP / (TP + FP) = TP / (số module dự đoán buggy)
F-value   = 2 · Recall · Precision / (Recall + Precision)
          = trung bình điều hoà (harmonic mean) của Recall & Precision
```

#### Ví dụ (lecture 13)
- Dự đoán `CC > 10 ⇒ buggy`, train có:
  - Số dự đoán buggy = 41
  - Số dự đoán đúng (thực sự buggy) = 10
  - Tổng thực sự buggy = 30
- Recall = 10/30 ≈ 0.333
- Precision = 10/41 ≈ 0.244
- F = 2·(10/30)·(10/41) / (10/30 + 10/41) ≈ **0.282**

### 8.4. Vì sao là "trung bình điều hoà" mà không phải arithmetic?
- Trung bình điều hoà *trừng phạt* trường hợp 1 trong 2 chỉ số quá thấp.
- Ví dụ kinh điển: đi 30 km/h, về 50 km/h → tốc độ TB **không phải** 40 mà là `2/(1/30 + 1/50) = 37.5 km/h`.

### 8.5. Test Prioritization

Sắp xếp module theo CC giảm dần → test theo thứ tự đó → đo:
> "Cần test bao nhiêu % module để tìm 80% bug?"

- **Càng nhỏ càng tốt** (ví dụ 0.42 nghĩa là chỉ cần test 42% module đã tìm được 80% bug).

### 8.6. **Logistic Regression** — dùng nhiều metric

Đầu ra ban đầu của hồi quy tuyến tính nằm trong (−∞, +∞), nhưng xác suất p ∈ [0,1] → cần **logit transformation**:

```
y = log( p / (1−p) ) = a₁·x₁ + a₂·x₂ + a₃·x₃ + b
```

Biến đổi ngược (sigmoid):
```
p = 1 / (1 + e^(−y))
```

Đây là **logistic regression model** — cùng dạng activation function trong neural network.

Trong R:
```r
model = glm(BUG ~ CC + CALL + LOC, d.train, family="binomial")
```

### 8.7. Vấn đề **imbalanced data**
- Bug-free modules thường nhiều hơn rất nhiều bug-prone modules (vd: 270 vs 30).
- Mô hình sẽ thiên về dự đoán "non-buggy" → recall thấp.

#### 2 cách xử lý
1. Thay đổi trọng số học (weight): tăng cost cho lớp thiểu số.
2. Cân bằng training data (50:50).

#### Kỹ thuật cụ thể (chỉ cần biết khái niệm)
- **Undersampling**: bỏ bớt mẫu lớp đa số.
- **Oversampling**: nhân bản mẫu lớp thiểu số.
- **SMOTE** (Synthetic Minority Over-sampling Technique): sinh **dữ liệu nhân tạo** cho lớp thiểu số bằng các điểm lân cận.

---

## PHẦN 9 — CÔNG THỨC TÓM TẮT (CHEAT SHEET)

### 9.1. Coverage (Lec 06)

$$ C_0 = \frac{\text{số lệnh đã chạy}}{\text{tổng số lệnh executable}} \qquad C_1 = \frac{\text{số (T,F) đã chạy}}{2 \cdot \text{số condition}} \qquad C_2 = \frac{\text{tổ hợp T/F đã chạy}}{\text{tổ hợp khả thi}} $$

Quan hệ bao hàm: $C_2 = 100\% \;\Rightarrow\; C_1 = 100\% \;\Rightarrow\; C_0 = 100\%$ *(chỉ đúng khi cả ba đạt 100%)*.

### 9.2. Ước lượng bug (Lec 08)

- **Capture-Recapture**: $\displaystyle N \approx \frac{n \cdot y}{x}$ (n: bug nhân tạo, x: NT phát hiện, y: bug thật phát hiện)
- **Two-Stage Edit**: $\displaystyle N \approx \frac{a \cdot b}{c}$, còn lại $= \frac{ab}{c} - (a + b - c)$
- **Exponential SRGM**: $\displaystyle H(t) = a\left(1 - e^{-bt}\right)$
- **Delayed S-shaped SRGM**: $\displaystyle H(t) = a\left(1 - (1 + bt)\,e^{-bt}\right)$
- **Khoảng tin cậy 90%**: $a \pm 1.645 \cdot \sqrt{a}$ (NHPP: $\sigma = \sqrt{\mu}$)
- **Bug density**: $N \approx (\text{bug}/\text{KLOC}) \times \text{KLOC}$

### 9.3. Metrics (Lec 12)

LOC = số dòng code (không tính comment, blank). Cyclomatic Complexity: $CC = (\text{số condition}) + 1$. McCabe đề xuất $CC \le 10$.

### 9.4. Prediction metrics (Lec 13)

$$ \text{Recall} = \frac{TP}{TP + FN} \qquad \text{Precision} = \frac{TP}{TP + FP} \qquad F\text{-value} = \frac{2 \cdot R \cdot P}{R + P} $$

$$ \text{logit}(p) = \log\frac{p}{1-p} \qquad \text{sigmoid}(y) = \frac{1}{1 + e^{-y}} $$

> [!TIP]
> Bản ASCII gọn cho ghi chú (tiện copy):
>
> ```
> COVERAGE: C0 = lệnh / tổng; C1 = (T,F) / 2·cond; C2 = tổ hợp / khả thi
> SRGM exp: H(t) = a·(1 − e^(−bt));  delayed-S: H(t) = a·(1 − (1+bt)·e^(−bt))
> CI 90%:   a ± 1.645·√a       Two-Stage Edit: N = a·b/c
> McCabe:   CC = #conditions + 1   Recall = TP/(TP+FN)   Precision = TP/(TP+FP)
> F-value:  2·R·P/(R+P)            Logit: log(p/(1−p))   Sigmoid: 1/(1+e^(−y))
> ```

---

## PHẦN 10 — CÁC DẠNG BÀI TẬP MẪU

### Dạng 1 — Phân loại giai đoạn phát triển
> Cho công việc X, nó thuộc giai đoạn nào (requirements / external design / internal design / implementation / test / operation)?

**Mẹo**: nhớ deliverable của từng giai đoạn.

### Dạng 2 — Equivalence Partitioning + Boundary

**Đề mẫu (Lec 04, ex 2)**: Hai số nguyên (0..10), in tổng dạng hex. ERROR nếu invalid.
- Boundary 1 chữ số: 0+0 (min), 9+9 (max).
- Boundary 2 chữ số: 8+8, 10+0 (invalid), -1+10 (invalid)…

### Dạng 3 — Tính C0, C1, C2

Cho 1 đoạn code + 1 vài test case → tính 3 coverage.

**Lưu ý vàng**:
- `}` không phải lệnh.
- `return` thoát hàm ngay → các dòng sau không chạy.
- Đếm executable statements trước, mark T/F của từng condition.

### Dạng 4 — Two-Stage Edit

**Đề mẫu (Lec 08, ex 1)**:
- a=10, b=50, c=5 → Tổng bug = 100.
- a=100, b=80, c=20 → Tổng = 400, còn lại = 240.

### Dạng 5 — Bug density

**Đề mẫu (Lec 08, ex 2)**: 38 bug đã tìm, 20 KLOC, mật độ 2.5 bug/KLOC → Tổng 50 → Còn lại 12.

### Dạng 6 — Cyclomatic Number của 1 function

**Quy tắc đơn giản**: đếm số if/while/for/case + 1.

Ví dụ (Lec 12, ex 2):
- `find_max`: LOC=10, CC=3.
- `selection_sort`: LOC=9, CC=2.
- `main`: LOC=21, CC=4.

### Dạng 7 — Tính Recall / Precision / F-value

**Đề mẫu (Lec 13)**:
- TP=10, FP=31, FN=20
- Recall = 10/30 = 0.333
- Precision = 10/41 = 0.244
- F = 2·0.333·0.244/(0.333+0.244) ≈ 0.282

### Dạng 8 — Phân biệt khái niệm (multiple choice / essay ngắn)
- Error vs Fault vs Failure.
- Black-box vs White-box vs Random.
- Corrective vs Preventive maintenance.
- Statement / Branch / Condition coverage.
- Equivalence partitioning vs Boundary value analysis.
- Waterfall vs V-model vs Spiral.

---

## PHẦN 11 — THUẬT NGỮ ANH-NHẬT-VIỆT

| English | 日本語 (Japanese) | Tiếng Việt |
|---|---|---|
| Software Engineering | ソフトウェア工学 | Công nghệ phần mềm |
| Requirements Analysis | 要求分析 | Phân tích yêu cầu |
| External Design | 外部設計 | Thiết kế ngoài |
| Internal Design | 内部設計 | Thiết kế trong |
| Implementation | 実装 | Cài đặt/lập trình |
| Maintenance | 保守 | Bảo trì |
| Specification | 仕様 | Đặc tả |
| Test Case | テストケース | Test case |
| Test Suite | テストスイート | Bộ test |
| Black-box Testing | ブラックボックステスト | Kiểm thử hộp đen |
| White-box Testing | ホワイトボックステスト | Kiểm thử hộp trắng |
| Random Testing | ランダムテスト | Kiểm thử ngẫu nhiên |
| Equivalence Partitioning | 同値分割法 | Phân lớp tương đương |
| Boundary Value Analysis | 境界値分析法 | Phân tích giá trị biên |
| Statement Coverage (C0) | 命令網羅 | Bao phủ câu lệnh |
| Branch Coverage (C1) | 分岐網羅 | Bao phủ nhánh |
| Condition Coverage (C2) | 条件網羅 | Bao phủ điều kiện |
| Unit Testing | 単体テスト | Kiểm thử đơn vị |
| Integration Testing | 結合テスト | Kiểm thử tích hợp |
| System Testing | システムテスト | Kiểm thử hệ thống |
| Acceptance Testing | 受入れテスト | Kiểm thử chấp nhận |
| Regression Testing | 回帰テスト | Kiểm thử hồi quy |
| Error | 誤り / エラー | Lỗi của con người |
| Fault / Defect | 欠陥 / フォールト | Lỗi trong code |
| Failure / Bug | 障害 / 不具合 / 故障 | Sự cố khi chạy |
| Reliability | 信頼性 | Độ tin cậy |
| Maintainability | 保守性 | Khả năng bảo trì |
| Usability | 操作性 | Tính khả dụng |
| Testability | テスト容易性 | Khả năng test |
| MTBF | MTBF | Thời gian TB giữa các failure |
| Capture-Recapture | 捕獲・再捕獲 | Bắt-bắt lại |
| Two-Stage Edit | ２段階エディット | Hai-pha edit |
| Software Reliability Growth Model | ソフトウェア信頼度成長モデル | Mô hình tăng trưởng độ tin cậy |
| NHPP | 非同次ポアソン過程 | Quá trình Poisson không thuần nhất |
| Bug Density | バグ密度 | Mật độ bug |
| LOC | Lines Of Code | Số dòng code |
| Cyclomatic Number | サイクロマティック数 | Độ phức tạp McCabe |
| Refactoring | リファクタリング | Tái cấu trúc code |
| Test-Driven Development | テスト駆動開発 | Phát triển hướng test |
| XP (eXtreme Programming) | XP | Lập trình cực hạn |
| Pair Programming | ペア・プログラミング | Lập trình theo cặp |
| Code Clone | コードクローン | Mã trùng lặp |
| Hard-coding | ハードコーディング | Mã cứng |
| Quality Management | 品質管理 | Quản lý chất lượng |
| Adaptive Maintenance | 適応保守 | Bảo trì thích ứng |
| Corrective Maintenance | 是正保守 | Bảo trì sửa lỗi |
| Emergency Maintenance | 緊急保守 | Bảo trì khẩn cấp |
| Enhancement Maintenance | 改良保守 | Bảo trì nâng cấp |
| Perfective Maintenance | 完全化保守 | Bảo trì hoàn thiện |
| Preventive Maintenance | 予防保守 | Bảo trì phòng ngừa |
| Pareto Principle | パレートの原理 | Nguyên lý Pareto |
| TQC | TQC | Tổng kiểm soát chất lượng |
| PDCA Cycle | PDCAサイクル | Chu trình PDCA |
| Software Metrics | ソフトウェアメトリクス | Độ đo phần mềm |
| Fault-Prone Module | フォールトプローン | Module có nguy cơ lỗi |
| Recall | 再現率 | Độ phủ |
| Precision | 適合率 | Độ chính xác |
| F-value | F値 | Giá trị F |
| Logit Transformation | ロジット変換 | Biến đổi logit |
| Logistic Regression | ロジスティック回帰 | Hồi quy logistic |
| SMOTE | SMOTE | Sinh dữ liệu thiểu số |
| Undersampling | アンダーサンプリング | Lấy mẫu giảm |
| Oversampling | オーバーサンプリング | Lấy mẫu tăng |

---

## KHUYẾN NGHỊ CHIẾN LƯỢC ÔN THI

### Mức độ ưu tiên (cao → thấp)

1. **MỨC SỐNG CÒN** (bắt buộc biết):
   - 3 loại coverage C0/C1/C2 + tính toán.
   - Two-stage edit (công thức `a·b/c`).
   - Cyclomatic number.
   - Recall / Precision / F-value.
   - Phân biệt Error vs Fault vs Failure.
   - 6 loại maintenance.

2. **MỨC QUAN TRỌNG**:
   - Equivalence partitioning + Boundary value.
   - 2 mô hình NHPP (exponential & delayed S-shaped).
   - V-model, Waterfall vs Spiral.
   - LOC, bug density.
   - Pareto principle.

3. **MỨC TỐT HƠN NẾU BIẾT**:
   - Orthogonal array.
   - Capture-recapture method.
   - Logistic regression.
   - SMOTE / imbalanced data.
   - XP practices.
   - TDD cycle.

### Lời khuyên cuối
- **Học thuộc các công thức** trong Cheat Sheet (Phần 9).
- **Luyện tay** các bài tập mẫu (Phần 10) — đặc biệt: tính coverage, tính F-value, two-stage edit.
- Khi thấy một câu hỏi tiếng Nhật → tra Phần 11 để biết khái niệm tương ứng.
- Đề thi thường có cả **trắc nghiệm khái niệm** + **tính toán** + **phân tích code/flowchart**.

Mục tiêu: **Chúc bạn thi tốt!**
