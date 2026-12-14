# Phân tích và thiết kế: mẫu in Sapo

## 1. Input / Output

Quy ước: vị trí ký tự đếm từ `1` sau khi bỏ khoảng trắng hai đầu (`clean`).

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **Menu chính** | `choice` (`str`: `"1"`..`"4"`) | Thực hiện chức năng tương ứng | Nhập ngoài `"1"`..`"4"` (Bẫy 5): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |
| **1. Xem các mẫu in** | Chọn `1` | Danh sách đánh số từ `1. <mẫu>` đến `<k>. <mẫu>` | Không có lỗi |
| **2. Thêm mẫu in** | Chuỗi `raw_text` (`str`, 1..200 ký tự sau `strip()`) | Thêm vào `templates` và in `Đã thêm mẫu <số lượng>.` | Bẫy 5 (rỗng hoặc > 200 ký tự): `Lỗi: Mẫu in phải có từ 1 đến 200 ký tự`<br>Bẫy 1–4 (lỗi ngoặc / nháy kép): `Lỗi: <thông báo lỗi đầu tiên của check_template>` (không thêm vào danh sách) |
| **3. Kiểm tra một mẫu — 1. Chỉ báo đúng/sai** | Chọn `3` -> cách kiểm tra `1` -> chuỗi `raw_text` (`str`) | `Hợp lệ` nếu cân bằng (kể cả ngoặc trong `"..."`, Bẫy 2), ngược lại in `Không hợp lệ` | Menu phụ nhập sai (Bẫy 5): `Lựa chọn không hợp lệ.`<br>Mẫu rỗng / > 200 ký tự (Bẫy 5): `Lỗi: Mẫu in phải có từ 1 đến 200 ký tự` |
| **3. Kiểm tra một mẫu — 2. Chi tiết lỗi** | Chọn `3` -> cách kiểm tra `2` -> chuỗi `raw_text` (`str`) | `Hợp lệ` nếu không có lỗi; nếu lỗi in đúng thông báo lỗi đầu tiên | - Bẫy 1 (`([)]`): `Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2`<br>- Bẫy 2 (nháy kép chưa đóng): `Vị trí <q>: dấu nháy kép chưa được đóng`<br>- Bẫy 3 (`a)(`): `Vị trí 2: dấu ')' không có dấu mở` (báo lỗi đầu tiên, không báo `(`)<br>- Bẫy 4 (`{[(`): `Vị trí 3: dấu '(' chưa được đóng` (ngoặc mở gần cuối nhất)<br>- Bẫy 5 (rỗng / > 200 ký tự): `Lỗi: Mẫu in phải có từ 1 đến 200 ký tự` |
| **4. Thoát** | Chọn `4` | `Đã lưu các mẫu in. Tạm biệt!` rồi kết thúc vòng lặp | Không có lỗi |

---

## 2. Luồng chương trình

```text
Bắt đầu:
  templates <- make_templates()

  Lặp vô hạn:
    In menu chính (1..4)
    Đọc choice (bỏ khoảng trắng 2 đầu)

    Nếu choice == "1":
      Duyệt templates với chỉ số từ 1 -> in "<i >. <mẫu>"

    Ngược lại nếu choice == "2":
      Đọc raw_text
      Thử gọi add_template(templates, raw_text):
        cleaned <- clean(raw_text)                   # kiểm tra độ dài 1..200
        err <- check_template(cleaned)               # kiểm tra ngoặc & nháy kép bằng LinkedStack
        Nếu err != None -> báo ValueError(err)
        Thêm cleaned vào templates
        In "Đã thêm mẫu <len(templates)>."
      Nếu gặp ValueError(e) -> in "Lỗi: <e>"

    Ngược lại nếu choice == "3":
      In "1. Chỉ báo đúng/sai  2. Chi tiết lỗi"
      Đọc mode
      Nếu mode không thuộc {"1", "2"}:
        In "Lựa chọn không hợp lệ."
      Ngược lại:
        Đọc raw_text
        Thử cleaned <- clean(raw_text); nếu ValueError(e) -> in "Lỗi: <e>"
        Nếu mode == "1":
          In "Hợp lệ" nếu is_balanced(cleaned) ngược lại "Không hợp lệ"
        Nếu mode == "2":
          err <- check_template(cleaned)
          In "Hợp lệ" nếu err == None ngược lại in err

    Ngược lại nếu choice == "4":
      In "Đã lưu các mẫu in. Tạm biệt!"
      Thoát vòng lặp

    Ngược lại:
      In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."
```

---

## 3. Chạy tay check_template

### Trường hợp 1: `Giảm (10%]` (độ dài 10)
Các vị trí: `G(1) i(2) ả(3) m(4)  (5) ((6) 1(7) 0(8) %(9) ](10)`

| Mẫu | Ký tự (vị trí) | Ngăn xếp (đáy -> đỉnh) | Kết luận |
|---|---|---|---|
| `Giảm (10%]` | `(` (vị trí 6) | `('(', 6)` | Đẩy ngoặc mở vào ngăn xếp |
| `Giảm (10%]` | `]` (vị trí 10) | Pop `('(', 6)` -> rỗng | `']'` cần `'['` nhưng đỉnh là `'('` ở vị trí 6 -> dừng ngay, trả: `Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6` |

### Trường hợp 2: `([)]` (độ dài 4)

| Mẫu | Ký tự (vị trí) | Ngăn xếp (đáy -> đỉnh) | Kết luận |
|---|---|---|---|
| `([)]` | `(` (vị trí 1) | `('(', 1)` | Đẩy `(` vào ngăn xếp |
| `([)]` | `[` (vị trí 2) | `('(', 1), ('[', 2)` | Đẩy `[` lên đỉnh |
| `([)]` | `)` (vị trí 3) | Pop `('[', 2)` -> `('(', 1)` | `')'` cần `'('` nhưng đỉnh là `'['` ở vị trí 2 -> dừng ngay, trả: `Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2` |

---

## 4. Big-O, bộ nhớ

- **Vì sao chỉ đếm số ngoặc mở và đóng là không đủ?**
  - Đếm số lượng chỉ biết tổng số `(` bằng `)` và `[` bằng `]`, hoàn toàn **không kiểm tra được thứ tự lồng nhau (LIFO)**.
  - Ví dụ `([)]` có 1 `(`, 1 `)`, 1 `[`, 1 `]` (bộ đếm đều về 0) nhưng ngoặc bị cắt chéo nhau; hoặc `)(` có số lượng bằng nhau nhưng đóng trước khi mở. Ngăn xếp `LinkedStack` lưu ngoặc mở gần nhất ở đỉnh giúp kiểm tra đúng nguyên tắc **mở sau phải đóng trước** và ghi nhớ chính xác vị trí ngoặc mở để báo lỗi.
- **Độ phức tạp thời gian (Big-O):**
  - Gọi $n$ là độ dài chuỗi mẫu `text`.
  - `check_template(text)` duyệt qua mỗi ký tự đúng **1 lần**. Tại mỗi ký tự, các thao tác `push`, `pop`, `is_empty` trên `LinkedStack` và tra cứu `PAIRS` đều là $O(1)$.
  - Do đó tổng thời gian là **$O(n)$**.
- **Bộ nhớ ngăn xếp nhiều nhất khi nào?**
  - Ngăn xếp chứa nhiều phần tử nhất khi **tất cả $n$ ký tự của mẫu đều là ngoặc mở** (ví dụ `"((((...("` hoặc `"{[({[..."` không có ngoặc đóng và không nằm trong nháy kép).
  - Khi đó `LinkedStack` chứa đúng $n$ nút -> độ phức tạp không gian xấu nhất là **$O(n)$**.
