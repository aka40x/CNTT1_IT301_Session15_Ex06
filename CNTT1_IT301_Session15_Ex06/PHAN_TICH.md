# PHAN_TICH.md - Bài 6: Lỗi làm sạch mã khuyến mãi (Xanh SM)

- Họ tên: Trinh Huy Hoang
- Lớp: CNTT1
- Máy đo: Python 3.14.5

## 1. Chạy 3 lần mã cũ, thứ tự có giống nhau không?

Không. Ba lần chạy cùng một đợt ví dụ cho ba thứ tự khác nhau, ví dụ:

```text
['', 'Giam20', 'xanhtet', 'GIAM20', 'SANBAY', 'XANH50']
['', 'xanhtet', 'Giam20', 'GIAM20', 'XANH50', 'SANBAY']
['', 'xanhtet', 'Giam20', 'XANH50', 'GIAM20', 'SANBAY']
```

Lý do (Lesson 01): `hash()` của chuỗi trong Python được "muối" ngẫu nhiên mỗi lần khởi động chương trình
(PYTHONHASHSEED), nên cùng một chuỗi có số băm khác nhau giữa các lần chạy. `set` xếp phần tử vào ô theo số băm,
nên thứ tự duyệt `list(set(...))` đổi theo. Set cũng vốn không cam kết giữ thứ tự thêm vào.

## 2. Chạy tay `clean_codes` cũ trên đợt ví dụ

Mã cũ chỉ `strip()`, không `upper()`, rồi bỏ vào set. Tập kết quả (6 phần tử, thứ tự không xác định):

`{"XANH50", "xanhtet", "GIAM20", "", "Giam20", "SANBAY"}`

Còn sai đặc tả:
- `""` vẫn còn: mã cũ không lọc mã rỗng (ô trống và `"   "` sau `strip()` thành `""`).
- `GIAM20` và `Giam20` cùng có mặt: không đổi hoa nên coi là hai khóa khác nhau.
- `xanhtet` còn chữ thường: không `upper()`.
- Thứ tự không còn là thứ tự xuất hiện lần đầu (do `set`).

`new_codes` cũ kéo theo sai: so sánh mã chưa đổi hoa nên `SANBAY` (đợt mới) không khớp `sanbay` (hệ thống),
`giam20` không khớp `GIAM20`, kết quả thành 4 mã thay vì 2 (`DEMMUA`, `MUAXUAN`).

## 3. Thiết kế lại `clean_codes`: set "đã gặp" + list kết quả

Với từng mã: `strip()`, `upper()`; nếu rỗng hoặc đã có trong set thì bỏ qua; ngược lại thêm vào set và list.

| Mã đọc vào | Sau chuẩn hóa | `da_gap` sau bước | `ket_qua` sau bước |
|---|---|---|---|
| "XANH50" | XANH50 | {XANH50} | [XANH50] |
| " xanhtet " | XANHTET | {XANH50, XANHTET} | [XANH50, XANHTET] |
| "GIAM20" | GIAM20 | {XANH50, XANHTET, GIAM20} | [XANH50, XANHTET, GIAM20] |
| "" | "" (rỗng, bỏ) | không đổi | không đổi |
| "XANH50" | XANH50 (đã gặp, bỏ) | không đổi | không đổi |
| "Giam20 " | GIAM20 (đã gặp, bỏ) | không đổi | không đổi |
| "SANBAY" | SANBAY | {XANH50, XANHTET, GIAM20, SANBAY} | [XANH50, XANHTET, GIAM20, SANBAY] |
| "   " | "" (rỗng, bỏ) | không đổi | không đổi |

Kết quả: `['XANH50', 'XANHTET', 'GIAM20', 'SANBAY']`, đúng đặc tả và đúng thứ tự lần đầu.

## 4. Độ phức tạp của `new_codes`

- Mã cũ: `code not in old` với `old` là list m phần tử tốn O(m) bước (so sánh lần lượt). Làm cho n mã mới
  tốn O(n x m). Với 60.000 và 60.000 mã, khoảng 3,6 tỉ phép so sánh nên chạy hàng chục phút.
- Sửa: đổi `old` sang `set` một lần trước vòng lặp (O(m)), mỗi lần tra `in set` trung bình O(1), n lần là O(n).
  Cả hàm (gồm hai lần `clean_codes`) là O(n + m) trung bình.

## 5. Đo thời gian (m = n)

Đợt cũ lấy n mã, đợt mới lấy n mã, một nửa trùng. "Trước" là bản chỉ giữ cách tìm bằng list (`not in list`)
để đo riêng ảnh hưởng của lỗi tìm kiếm; "sau" là bản đã sửa. Lấy lần chạy nhanh nhất trong 3 lần.

| n = m | Trước (list) | Sau (set) |
|---|---|---|
| 5.000 | 137 ms | 1,5 ms |
| 10.000 | 665 ms | 3,7 ms |
| 20.000 | 2.280 ms | 7,3 ms |

Khi kích thước gấp đôi: bản trước tăng khoảng 3,5 đến 5 lần (xấp xỉ 4 lần, đúng O(n²)); bản sau tăng khoảng 2 lần
(O(n)). Đợt 60.000/60.000 sau khi sửa xong trong vài chục mili giây, dưới mốc 2 giây.

## 6. Vì sao không sắp xếp kết quả của set theo bảng chữ cái?

Thứ tự cần giữ là thứ tự xuất hiện lần đầu, vì đó là thứ tự hiển thị trên ứng dụng khách (mã chính XANH50 đứng đầu).
Sắp theo bảng chữ cái là một thứ tự khác: ví dụ GIAM20 sẽ đứng trước XANH50, sai thứ tự đợt. Sắp xếp cũng tốn
O(k log k) mà không phục hồi được thông tin "ai đến trước".

## 7. Năm bộ dữ liệu thử

| # | Dữ liệu vào | Kết quả mong đợi |
|---|---|---|
| 1 | `clean_codes([])` | `[]` |
| 2 | `clean_codes(["", "  ", "\t"])` | `[]` |
| 3 | `clean_codes(["abc", "ABC", " Abc "])` | `["ABC"]` |
| 4 | `new_codes(["GIAM20", "sanbay"], ["SANBAY", "giam20", "DEMMUA"])` | `["DEMMUA"]` |
| 5 | `new_codes(["a", "b"], ["A", "B", " "])` | `[]` |

## 8. Bộ nhớ phụ

- `clean_codes`: một set và một list, tối đa k phần tử mỗi cái với k là số mã đầu vào, nên O(k) (O(n) với n mã).
- `new_codes`: set của `existing` (O(m)) và list đã làm sạch của `incoming` (O(n)), tổng O(n + m).
