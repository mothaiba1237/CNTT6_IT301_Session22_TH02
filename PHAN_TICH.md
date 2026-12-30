# Phân tích và thiết kế: số vé theo khoảng ngày Galaxy Cinema

## 1. Input / Output và các trường hợp biên

| Chức năng | Input | Output khi hợp lệ | Trường hợp biên / thông báo |
|---|---|---|---|
| 1. Xem số vé từng ngày | Không có | Mỗi ngày in `Ngày d: x vé`, cuối cùng `Có n ngày` | Hiển thị toàn bộ dữ liệu hiện có, kể cả ngày vừa thêm |
| 2. Tổng vé khoảng ngày | Ngày đầu `a`, ngày cuối `b` | `Ngày a đến b: tổng vé` | Ngày phải từ 1 đến n; nếu a > b báo `Khoảng ngày không hợp lệ: a - b`; khoảng một ngày vẫn tính đúng |
| 3. Trung bình khoảng ngày | Ngày đầu `a`, ngày cuối `b` | `Trung bình ngày a đến b: x.x vé/ngày` | Cùng quy tắc kiểm tra ngày và khoảng; kết quả làm tròn 1 chữ số thập phân |
| 4. Thêm ngày mới | Số vé dạng chuỗi | `Đã thêm ngày d: x vé` | Chỉ nhận số nguyên từ 0 đến 100000; 0 hợp lệ; dữ liệu sai báo `Số vé phải là số nguyên từ 0 đến 100000` và không thêm |
| 5. Thoát | Lựa chọn 5 | `Tổng t vé trong n ngày. Tạm biệt!` | Dừng vòng lặp |
| Lựa chọn khác | Chuỗi lựa chọn menu | Không thực hiện chức năng | In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và tiếp tục |

Ngày được đánh số từ 1, hai đầu khoảng đều được tính. Hàm nghiệp vụ không đọc input và không in output; việc nhập và hiển thị thuộc `main.py`.

## 2. Luồng chương trình (mã giả)

1. Tạo danh sách số vé bằng `make_sales()`.
2. Dựng mảng cộng dồn đúng một lần bằng `build_prefix(sales)`.
3. Lặp và in menu:
   - Chọn 1: duyệt danh sách để hiển thị từng ngày.
   - Chọn 2: kiểm tra hai ngày, tính bằng `prefix[b] - prefix[a - 1]`.
   - Chọn 3: tính tổng như chức năng 2 rồi chia cho số ngày `b - a + 1`.
   - Chọn 4: kiểm tra số vé; thêm vào `sales` và nối tổng mới vào `prefix`.
   - Chọn 5: in tổng cộng dồn cuối cùng và thoát.
   - Lựa chọn hoặc dữ liệu sai: in thông báo lỗi, không kết thúc chương trình.

## 3. Mảng cộng dồn của 14 ngày mẫu; công thức và chạy tay

Mảng số vé đầu vào:

`sales = [120, 95, 80, 150, 210, 340, 310, 130, 90, 85, 160, 230, 360, 330]`

Định nghĩa: `prefix[0] = 0`; với i từ 1 đến n, `prefix[i] = prefix[i - 1] + sales[i - 1]`.

| Ngày i | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Số vé | – | 120 | 95 | 80 | 150 | 210 | 340 | 310 | 130 | 90 | 85 | 160 | 230 | 360 | 330 |
| Prefix | 0 | 120 | 215 | 295 | 445 | 655 | 995 | 1305 | 1435 | 1525 | 1610 | 1770 | 2000 | 2360 | 2690 |

Tổng vé từ ngày a đến ngày b (tính cả hai đầu):

`tickets = prefix[b] - prefix[a - 1]`

Dùng ô `a - 1` vì `prefix[b]` chứa tổng từ ngày 1 đến b, trong khi cần loại bỏ các ngày trước a (tức ngày 1 đến a-1). Nếu trừ `prefix[a]`, sẽ loại cả vé ngày a và bị thiếu ngày đầu.

**Chạy tay ngày 5 đến ngày 7:**

`prefix[7] - prefix[4] = 1305 - 445 = 860 vé`

Tương đương `210 + 340 + 310 = 860`.

**Chạy tay ngày 7 đến ngày 7:**

`prefix[7] - prefix[6] = 1305 - 995 = 310 vé`

Khoảng một ngày vẫn trả đúng số vé của ngày đó.

## 4. Thêm ngày mới; sửa ngày cũ

Khi thêm một ngày có `x` vé:
- Nối `x` vào cuối danh sách: `sales.append(x)`.
- Nối đúng một phần tử cộng dồn vào cùng mảng: `prefix.append(prefix[-1] + x)`.

Do phần tử mới đứng sau toàn bộ ngày cũ, tổng mới chỉ bằng tổng cũ cộng số vé vừa thêm. Không cần dựng lại mảng. `add_day` cập nhật chính đối tượng `prefix` bằng một lần `append`, nên các chức năng truy vấn sử dụng được ngày mới ngay.

Nếu sửa số vé của một ngày cũ tại vị trí k, phải cập nhật `sales[k - 1]` và tính lại các phần tử `prefix[k]` đến `prefix[n]` (hoặc dựng lại toàn bộ prefix). Những tổng cộng dồn phía sau ngày bị sửa đều thay đổi.

## 5. Số phép cộng và Big-O

Với 300.000 ngày và 200.000 câu hỏi, trường hợp xấu nhất:
- Cách duyệt cộng từng ngày: mỗi câu hỏi có thể cộng 300.000 phần tử, tổng tối đa `200.000 × 300.000 = 60.000.000.000` phép cộng.
- Cách mảng cộng dồn: dựng prefix một lần với khoảng 300.000 phép cộng; mỗi câu hỏi chỉ cần một phép trừ, tức 200.000 phép trừ cho 200.000 câu hỏi.

| Thao tác | Độ phức tạp |
|---|---|
| Dựng mảng cộng dồn | O(n) thời gian, O(n) bộ nhớ |
| Tính tổng một khoảng | O(1) |
| Tính trung bình một khoảng | O(1) |
| Thêm một ngày | O(1) khấu hao (append) |
| Hiển thị tất cả ngày | O(n) |

Tối ưu chính: tiền xử lý tuyến tính một lần để đổi mỗi truy vấn từ O(n) xuống O(1).
