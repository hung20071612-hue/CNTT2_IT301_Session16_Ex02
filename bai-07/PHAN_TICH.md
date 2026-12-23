# Phân tích và thiết kế: lịch hẹn Vinmec

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lịch hẹn | Lựa chọn `"1"` (`str`) | Từng dòng `<stt>. <HH:MM> \| <mã>` theo giờ tăng dần, cùng giờ mã nhỏ hơn trước | Lịch trống: `Không còn lịch hẹn` |
| 2. Thêm lịch hẹn | Mã hẹn, giờ khám (`str`) | `Đã thêm, đứng thứ <k> trong lịch` (`k` đếm từ 1; cả khi chèn giữa nhóm cùng giờ) | Mã sai dạng: `Lỗi: Mã hẹn phải có dạng VM và 4 chữ số`; mã trùng: `Lỗi: Mã hẹn đã có: <mã>`; giờ sai/ngoài 07:00–17:00: `Lỗi: Giờ khám phải có dạng HH:MM từ 07:00 đến 17:00` |
| 3. Gọi bệnh nhân tiếp theo | Lựa chọn `"3"` (`str`) | Xóa lịch sớm nhất và in `Mời bệnh nhân <mã> (hẹn <HH:MM>)` | Lịch trống: `Lỗi: Không còn lịch hẹn` |
| 4. Chọn giải pháp | `"1"` hoặc `"2"` (`str`) | Đổi sang `ScheduleV1` / `ScheduleV2`, giữ nguyên lịch và tập mã đã dùng; in `Đang dùng giải pháp <1\|2>` | Nhập sai: `Lỗi: Giải pháp phải là 1 hoặc 2` |
| 5. Đo so sánh hai giải pháp | Lựa chọn `"5"` (`str`) | Bảng `n \| giải pháp 1 (ms) \| giải pháp 2 (ms)` với `n = 100, 200, 400` | Dùng cùng chuỗi `n` lịch ngẫu nhiên (hạt giống 7) cho cả hai |
| 6. Thoát / nhập sai | `"6"` hoặc khác (`str`) | `Tạm biệt!` và thoát | Menu sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

## 2. Luồng chương trình

1. Khởi tạo `lich = make_schedule()` (mặc định dùng `ScheduleV2`).
2. Lặp vô hạn: gọi `show_menu()`, đọc lựa chọn.
3. Nhánh `"1"`: gọi `lich.snapshot()` (bản chép) và in từng dòng; rỗng thì báo `Không còn lịch hẹn`.
4. Nhánh `"2"`: nhập mã và giờ; gọi `lich.add(ma, gio)` trong `try/except ValueError`.
5. Nhánh `"3"`: gọi `lich.pop_next()` trong `try/except ValueError`.
6. Nhánh `"4"`: nhập `"1"` hoặc `"2"`; gọi `switch(lich, chon_gp)` trong `try/except ValueError`.
7. Nhánh `"5"`: gọi `benchmark()` và in bảng so sánh.
8. Nhánh `"6"`: in `Tạm biệt!` rồi `break`. Nhánh khác in thông báo lỗi lựa chọn.

## 3. Hai giải pháp: ý tưởng, hình, mã giả

- **Giải pháp 1 (`ScheduleV1`):** lưu list `_lich` các cặp `(gio, ma)` và set `_ma_da_co`. Mỗi lần thêm: kiểm tra dữ liệu → `append` vào cuối → xếp lại toàn bộ `_lich` bằng Selection sort → trả vị trí `index + 1`.
- **Giải pháp 2 (`ScheduleV2`):** giữ nguyên bất biến `_lich` luôn có thứ tự. Mỗi lần thêm: kiểm tra dữ liệu → tìm vị trí chèn bằng tìm kiếm nhị phân → `insert(trai, cap)` → trả `trai + 1`.

**Hình lịch mẫu trước và sau khi thêm `VM1005` lúc `07:00`:**

- Trước: `[("07:45", "VM1002"), ("08:30", "VM1001"), ("08:30", "VM1004"), ("10:15", "VM1003")]`
- Sau:   `[("07:00", "VM1005"), ("07:45", "VM1002"), ("08:30", "VM1001"), ("08:30", "VM1004"), ("10:15", "VM1003")]` (`VM1005` đứng thứ 1)

**Mã giả:**
```text
add_V1(code, time):
  cap = validate(code, time)
  lich.append(cap); ma_da_co.add(cap.ma)
  selection_sort(lich)
  return index_of(lich, cap) + 1

add_V2(code, time):
  cap = validate(code, time)
  l = 0, r = len(lich)
  while l < r:
    m = (l + r) // 2
    if lich[m] < cap: l = m + 1 else: r = m
  lich.insert(l, cap); ma_da_co.add(cap.ma)
  return l + 1
```

## 4. Số phép so sánh mỗi lần thêm

- **Giải pháp 1 (`ScheduleV1`):** sau khi lịch có `n` phần tử, Selection sort luôn thực hiện $\frac{n(n - 1)}{2} = O(n^2)$ phép so sánh mỗi lần thêm (tổng khi thêm `n` lịch là $O(n^3)$).
- **Giải pháp 2 (`ScheduleV2`):** tìm kiếm nhị phân chỉ thực hiện tối đa $\lceil \log_2(n + 1) \rceil = O(\log n)$ phép so sánh mỗi lần thêm (dời phần tử trong `list.insert` chạy ở mức C, tổng số phép so sánh cho `n` lịch là $O(n \log n)$).

## 5. So sánh 5 tiêu chí và số đo

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ | Rất chậm khi lịch dài ($O(n^2)$/lần thêm) | Nhanh ($O(\log n)$ so sánh/lần thêm, 5.000 lịch < 2s) |
| Bộ nhớ | $O(n)$ (list lịch + set mã đã dùng) | $O(n)$ (tương đương GP1) |
| Độ dễ đọc | Rất dễ đọc (thêm cuối rồi sắp xếp lại) | Dễ đọc (chỉ thêm vòng lặp tìm kiếm nhị phân ngắn) |
| Dễ bảo trì | Tốt, logic tách biệt | Tốt, dùng chung giao diện và kế thừa `ScheduleV1` |
| Phù hợp bối cảnh | Chỉ hợp khi lịch rất ít (vài chục lượt) | Phù hợp bệnh viện đông (hàng nghìn lượt/ngày) |

| n | giải pháp 1 (ms) | giải pháp 2 (ms) |
|---|---|---|
| 100 | 36.0 | 0.4 |
| 200 | 286.4 | 0.8 |
| 400 | 2604.9 | 2.2 |

Phiên bản Python, máy đo: Python 3.10.16, Linux x86_64 (chạy qua môi trường kiểm thử; khi nộp từ máy cá nhân có thể chạy lại chức năng 5 để cập nhật số máy bạn).

## 6. Lựa chọn

Chọn **Giải pháp 2 (`ScheduleV2`)** vì giữ cùng bộ nhớ và giao diện nhưng nhanh hơn khoảng 1184 lần ở `n = 400` (tăng chậm khi `n` gấp đôi, thay vì tăng ~8 lần như GP1), đáp ứng tốt tần suất lịch hẹn liên tục hàng nghìn lượt mỗi ngày tại Vinmec.
