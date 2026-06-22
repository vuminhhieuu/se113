# SE113 — Kiểm chứng phần mềm (Software Testing)

Ứng dụng web ôn tập và mô phỏng thi cho môn **SE113 — Kiểm chứng phần mềm** (Software Testing / ソフトウェアテスト).

## Tính năng

- **Tài liệu ôn tập**: 11 phần lý thuyết chi tiết bằng tiếng Việt — gồm định nghĩa, công thức, ví dụ tính toán step-by-step, bảng thuật ngữ Anh-Nhật-Việt.
- **Phòng thi mô phỏng**: 5 bộ đề trắc nghiệm (150 câu), đếm ngược 60 phút, tự động lưu tiến trình.
- **Đề random tổng hợp**: 30 câu rải đều từ 5 bộ, mỗi lần random đề khác nhau.
- **In / Lưu PDF**: Chọn nội dung muốn in (tài liệu, cheat sheet, đề thi, kết quả) — hỗ trợ KaTeX math, format sạch.
- **Từ điển thuật ngữ**: Tra cứu Anh → Nhật → Việt tức thì.
- **Dark / Light mode**: Chuyển đổi theme cho mắt.

## Cấu trúc dự án

```
se113/
├── index.html                  # File chạy chính (tất cả trong 1 file)
├── build.py                    # Build pipeline: src/ → index.html
├── README.md                   # Hướng dẫn dự án
├── src/                        # Thư mục chứa mã nguồn nội dung học tập
│   ├── study/
│   │   └── on_tap.md           # Source tài liệu ôn tập (Markdown)
│   ├── quizzes/
│   │   ├── set1.md             # Bộ đề 1 (Foundations & Process)
│   │   ├── set2.md             # Bộ đề 2 (White-box & Reliability)
│   │   ├── set3.md             # Bộ đề 3 (Programming & Quality)
│   │   ├── set4.md             # Bộ đề 4 (Bug Prediction & Mixed)
│   │   └── set5.md             # Bộ đề 5 (Trilingual Practice)
│   └── glossary/
│       └── glossary.json       # Từ điển thuật ngữ
└── docs/                       # Slide bài giảng và tài liệu tham khảo (PDF, text)
    ├── lecture/                # Slide bài giảng gốc (PDF)
    ├── lecture_txt/            # Transcript text từ slide
    └── slide_outlines.txt      # Outline tổng hợp các bài giảng
```

## Cách sử dụng

### Chạy trực tiếp

Mở `index.html` bằng trình duyệt — không cần server.

```bash
# Hoặc dùng live server
python3 -m http.server 8080
# Sau đó mở http://localhost:8080
```

### Build lại (khi thay đổi nội dung)

```bash
python3 build.py
```

**Yêu cầu**: Python 3.8+, không cần cài thêm thư viện.

## Thêm nội dung mới

### Thêm/sửa tài liệu ôn tập

1. Bạn có thể chỉnh sửa tệp `src/study/on_tap.md` hiện tại hoặc **tạo thêm bất kỳ tệp Markdown mới nào** trong thư mục `src/study/` (ví dụ: `phan_nang_cao.md`).
2. Nếu thêm tệp mới, các phần phân tách bởi dòng bắt đầu bằng `## PHẦN N` hoặc `## Tiêu đề` sẽ được coi là một mục lớn. Tên các tệp được sắp xếp theo thứ tự bảng chữ cái (alphabetical) khi gộp.
3. Chạy lệnh:
   ```bash
   python3 build.py
   ```
   *Hệ thống sẽ tự động gộp tất cả tệp `.md` trong thư mục `src/study/`, sinh ra thanh Mục lục (TOC) động ở sidebar bên trái và các liên kết tương ứng.*

**Cú pháp Markdown được hỗ trợ**:
- Headings: `#` đến `######` (H1 → H6)
- Bold / Italic / Inline code
- Tables (GFM style)
- Code fences (có syntax highlighting)
- Blockquotes, GitHub Alerts (`[!NOTE]`, `[!TIP]`, `[!WARNING]`)
- Ordered / Unordered lists
- KaTeX math: `$...$` (inline), `$$...$$` (display)
- Horizontal rules `---`

### Thêm bộ đề thi mới

1. Tạo một tệp Markdown mới trong thư mục `src/quizzes/` (ví dụ: `set6.md`).
2. Khai báo YAML Front Matter ở đầu tệp để định nghĩa các thông tin tiêu đề:
   ```yaml
   ---
   key: set6
   title: Bộ 6 — Tiêu đề bộ đề mới của bạn
   subtitle: Các chuyên đề bổ sung hoặc nâng cao
   ---
   ```
3. Soạn thảo các câu hỏi theo đúng cú pháp (xem phần **Format bộ đề (Quiz Set)** bên dưới).
4. Chạy lệnh build:
   ```bash
   python3 build.py
   ```
   *Hệ thống build sẽ tự động quét, phân tích và tích hợp bộ đề mới vào toàn bộ giao diện (chọn đề, phòng thi, bộ đếm, và tính năng in ấn/lưu PDF) mà không cần chỉnh sửa bất kỳ dòng mã JavaScript hay Python nào.*

### Thêm/sửa thuật ngữ từ điển

1. Bạn có thể sửa `src/glossary/glossary.json` hoặc **tạo tệp JSON mới** trong thư mục `src/glossary/` (ví dụ: `glossary_bo_sung.json`).
2. Nội dung các tệp này có cấu trúc dạng mảng:
   ```json
   [
     {
       "en": "English Term",
       "ja": "日本語",
       "romaji": "romaji",
       "vi": "Tiếng Việt",
       "def": "Định nghĩa thuật ngữ"
     }
   ]
   ```
3. Chạy lệnh build:
   ```bash
   python3 build.py
   ```
   *Hệ thống sẽ tự động gộp tất cả tệp `.json` trong `src/glossary/` và sắp xếp các thuật ngữ theo thứ tự bảng chữ cái tiếng Anh (A-Z).*

## Build Pipeline

```
src/study/*.md              ──► md_to_html() ──► STUDY_HTML block
src/quizzes/*.md            ──► parse_quiz_md() ──► QUIZZES block
src/glossary/*.json         ──► render_glossary_js() ──► GLOSSARY block
                                       │
                                       ▼
                                 index.html (in-place)
```

`build.py` là **idempotent** — chạy lại nhiều lần không gây lỗi nếu source không đổi.

## Format bộ đề (Quiz Set)

Mỗi câu hỏi trong file `QUIZ_SET_*.md` có format:

```markdown
### Q1.

**【日本語】** Câu hỏi tiếng Nhật
**【English】** Câu hỏi tiếng Anh

A) Đáp án A JP / Answer A EN
B) Đáp án B JP / Answer B EN
C) Đáp án C JP / Answer C EN
D) Đáp án D JP / Answer D EN

答え / Answer: B

**Giải thích:** Nội dung giải thích bằng tiếng Việt...

---
```

## Tech Stack

- **HTML/CSS/JS** — Single-page app, không framework
- **KaTeX** — Render công thức toán (CDN)
- **Mermaid** — Flowchart (CDN)
- **Python** — Build pipeline (`build.py`)

## License

Tài liệu học tập — chỉ dùng cho mục đích ôn thi cá nhân.
