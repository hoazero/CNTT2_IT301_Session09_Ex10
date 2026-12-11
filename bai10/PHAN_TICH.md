# Phân tích và thiết kế: kiểm tra thẻ định dạng

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `find_tags(text)` | `text`: chuỗi (`str`) chứa mô tả sản phẩm. | Danh sách các bộ `(vị trí, thẻ)`. | Không nhận diện những dấu `<` không tạo thành thẻ hợp lệ, ví dụ `Giá < 100k`. |
| `check_tags(text)` | `text`: chuỗi (`str`) chứa mô tả sản phẩm. | `None` nếu tất cả thẻ đều hợp lệ. | Trả về chuỗi thông báo lỗi đầu tiên: thẻ đóng không khớp, thẻ đóng không có thẻ mở hoặc thẻ mở chưa đóng. |
| `review_message(text)` | `text`: chuỗi (`str`) chứa mô tả sản phẩm. | Chuỗi `Hợp lệ (n thẻ).`, trong đó `n` là tổng số thẻ, kể cả thẻ tự đóng. | Chuỗi `Từ chối: <dòng lỗi>` nếu mô tả có thẻ không hợp lệ. |

Các trường hợp cần xử lý:

- **Lồng sai thứ tự:** Khi thẻ đóng không trùng với thẻ mở trên đỉnh Stack, trả về lỗi không khớp ngay tại thẻ đóng đó.
- **Thẻ đóng không có thẻ mở:** Trả về lỗi không có thẻ mở.
- **Thẻ chưa đóng:** Khi duyệt hết mô tả mà Stack vẫn còn phần tử, báo thẻ mở nằm trên đỉnh Stack.
- **Thẻ tự đóng:** Không cần đưa vào Stack và vẫn được tính vào tổng số thẻ.
- **Chữ hoa, chữ thường:** Chuyển tên thẻ về chữ thường khi so sánh, nhưng giữ nguyên cách viết của thẻ đóng trong thông báo lỗi.

## 2. Ngăn xếp lưu gì; chạy tay

Ngăn xếp sử dụng cấu trúc dữ liệu Stack (LIFO).

Mỗi phần tử trong Stack là một bộ gồm:

`(tên_thẻ, vị_trí_mở)`

Trong đó:
- `tên_thẻ`: tên thẻ mở đã chuyển thành chữ thường.
- `vị_trí_mở`: vị trí xuất hiện dấu `<` của thẻ mở trong mô tả.

Việc lưu vị trí giúp xác định chính xác vị trí lỗi khi thẻ đóng không khớp hoặc khi kết thúc mô tả vẫn còn thẻ chưa đóng.

**Chạy tay với mô tả:**

`<b>Giảm <i>50%</b></i>`

| Thẻ (vị trí) | Thao tác | Ngăn xếp sau thẻ |
|---|---|---|
| `<b>` (0) | Push `('b', 0)` | `[('b', 0)]` |
| `<i>` (8) | Push `('i', 8)` | `[('b', 0), ('i', 8)]` |
| `</b>` (14) | So sánh với đỉnh Stack: `b != i`, phát hiện lỗi | `[('b', 0), ('i', 8)]` |
| `</i>` (18) | Không xử lý tiếp vì đã tìm thấy lỗi đầu tiên | `[('b', 0), ('i', 8)]` |

**Kết quả:**

`Thẻ </b> ở vị trí 14 không khớp với <i> ở vị trí 8`

## 3. Ba kiểu sai và ba thông báo

| Kiểu sai | Điều kiện phát hiện | Thông báo |
|---|---|---|
| Thẻ đóng không khớp | Stack không rỗng nhưng tên thẻ đóng khác tên thẻ mở trên đỉnh Stack. | `Thẻ </b> ở vị trí 14 không khớp với <i> ở vị trí 8` |
| Thẻ đóng không có thẻ mở | Gặp thẻ đóng khi Stack đang rỗng. | `Thẻ </u> ở vị trí 12 không có thẻ mở` |
| Thẻ mở chưa đóng | Duyệt hết danh sách thẻ nhưng Stack vẫn còn phần tử. | `Thẻ <i> ở vị trí 8 chưa đóng` |

Thứ tự kiểm tra rất quan trọng: phải phát hiện lỗi ngay khi gặp thẻ sai đầu tiên, không tiếp tục duyệt để tìm lỗi phía sau.

## 4. Thẻ chưa đóng: báo thẻ nào

Khi duyệt hết danh sách thẻ mà Stack vẫn còn phần tử, cần báo thẻ mở nằm trên đỉnh Stack.

Lý do:

- Stack hoạt động theo nguyên tắc LIFO (Last In, First Out).
- Thẻ mở sau cùng phải được đóng trước.
- Nếu thẻ mở sau cùng chưa được đóng thì cấu trúc lồng thẻ vẫn chưa hoàn chỉnh.
- Vì vậy, thẻ nằm trên đỉnh Stack chính là thẻ cần thông báo.

Ví dụ:

`<b>Hàng <i>mới`

Stack sau khi duyệt:

`[('b', 0), ('i', 8)]`

Kết quả:

`Thẻ <i> ở vị trí 8 chưa đóng`

## 5. Bộ dữ liệu thử

Bảng dưới đây bao gồm các trường hợp hợp lệ và không hợp lệ, phủ đủ 5 bẫy của đề bài.

| Mô tả | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `<b>Giảm <i>50%</i></b><br/>` | `Hợp lệ (5 thẻ).` | `Hợp lệ (5 thẻ).` |
| `<b>Giảm <i>50%</b></i>` | `Từ chối: Thẻ </b> ở vị trí 14 không khớp với <i> ở vị trí 8` | Chưa chạy |
| `Giá < 100k, </u>bảo hành` | `Từ chối: Thẻ </u> ở vị trí 12 không có thẻ mở` | Chưa chạy |
| `<b>Hàng <i>mới</i></b>` | `Hợp lệ (4 thẻ).` | Chưa chạy |
| `<ul><li>Màu đen<li>Màu trắng</ul>` | `Từ chối: Thẻ </ul> ở vị trí 28 không khớp với <li> ở vị trí 15` | Chưa chạy |
| `Giá dưới 100k` | `Hợp lệ (0 thẻ).` | Chưa chạy |
| `<B>Sản phẩm</b>` | `Hợp lệ (2 thẻ).` | Chưa chạy |
| `<b>Hàng <i>mới` | `Từ chối: Thẻ <i> ở vị trí 8 chưa đóng` | Chưa chạy |
| `<b><b><b></b></b></b>` | `Hợp lệ (6 thẻ).` | Chưa chạy |
| `<b><br/><i>Đẹp</i></b>` | `Hợp lệ (5 thẻ).` | Chưa chạy |

Lưu ý: Cột kết quả chạy thật cần được cập nhật sau khi thực thi chương trình và chạy `pytest -q`.

## 6. Độ phức tạp

Gọi:
- `n`: độ dài chuỗi mô tả sản phẩm.
- `t`: tổng số thẻ được tìm thấy trong mô tả.

**Độ phức tạp thời gian:**

- Hàm `find_tags(text)` duyệt chuỗi để tìm thẻ: O(n).
- Hàm `check_tags(text)` duyệt danh sách thẻ đúng một lần. Mỗi thẻ chỉ thực hiện thao tác Push, Pop hoặc so sánh đỉnh Stack: O(t).
- Tổng thời gian: **O(n + t) = O(n)** vì số thẻ không vượt quá độ dài chuỗi.

**Độ phức tạp bộ nhớ phụ:**

- Danh sách thẻ do `find_tags` trả về cần O(t) bộ nhớ.
- Stack lưu các thẻ mở chưa được đóng, trường hợp xấu nhất có t thẻ: O(t).
- Tổng bộ nhớ phụ: **O(t)**.

**Kết luận:**

Giải pháp sử dụng Stack có độ phức tạp thời gian O(n) và bộ nhớ phụ O(t). Thuật toán không sử dụng đệ quy nên có thể xử lý mô tả dài và lồng sâu đến 20.000 thẻ mà không gặp lỗi tràn ngăn xếp lời gọi hàm.

Nếu sau này cho phép thuộc tính trong thẻ, ví dụ `<a href=...>`, cần thay đổi phần nhận diện và phân tích cú pháp thẻ trong `find_tags`. Phần Stack, nguyên tắc Push/Pop, kiểm tra thứ tự lồng nhau và phát hiện thẻ chưa đóng vẫn được giữ nguyên.