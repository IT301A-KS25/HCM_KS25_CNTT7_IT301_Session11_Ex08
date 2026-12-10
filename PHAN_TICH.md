# Phân tích và thiết kế: công thức khuyến mãi Haravan

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| --------- | ------------------- | ------------------------ | ----------------------- |
| 1. Xem giá khuyến mãi | Không có | Hiển thị công thức và giá khuyến mãi của 3 sản phẩm | Nếu công thức không hợp lệ hoặc chia 0 thì báo lỗi |
| 2. Đổi công thức | Công thức dạng hậu tố (str) | Kiểm tra công thức cho cả 3 sản phẩm, sau đó cập nhật công thức | `Biểu thức không hợp lệ`; `Không chia được cho 0`; `Giá sau khuyến mãi của SP03 bị âm` |
| 3. Thử công thức | Giải pháp (1 hoặc 2), công thức (str), giá gốc (int) | Hiển thị kết quả tính tiền | `Biểu thức không hợp lệ`; `Không chia được cho 0`; lựa chọn giải pháp sai |
| 4. Đo so sánh | Danh sách số toán tử: 1000, 2000, 4000 | Hiển thị thời gian chạy của hai giải pháp (ms) | Không có dữ liệu nhập |
| 5. Thoát | Lựa chọn 5 | In thông báo và kết thúc chương trình | Không có |


## 2. Luồng chương trình
1. Khởi tạo đối tượng Shop, gồm 3 sản phẩm và công thức ban đầu là `gia`.
2. Hiển thị menu chính.
3. Người dùng chọn chức năng:
   - Chọn 1: Tính và hiển thị giá khuyến mãi.
   - Chọn 2: Nhập công thức mới, kiểm tra với tất cả sản phẩm rồi cập nhật.
   - Chọn 3: Chọn giải pháp, nhập công thức và giá gốc để thử tính.
   - Chọn 4: Đo thời gian chạy của hai giải pháp.
   - Chọn 5: Thoát chương trình.
4. Nếu xảy ra lỗi dữ liệu, hiển thị thông báo và quay lại menu.
5. Lặp lại cho đến khi chọn 5.

## 3. Hai giải pháp

### Giải pháp 1
Ý tưởng:
- Chuyển công thức thành danh sách token.
- Tìm toán tử đầu tiên trong danh sách.
- Lấy hai toán hạng đứng trước toán tử.
- Thực hiện phép tính.
- Thay ba phần tử bằng kết quả.
- Lặp lại đến khi còn một kết quả.

Mã giả:
tokens = chuyển công thức thành danh sách
while danh sách còn nhiều hơn 1 phần tử:
    tìm toán tử đầu tiên
    nếu không tìm thấy hoặc thiếu hai toán hạng:
        báo lỗi
    lấy hai toán hạng
    tính kết quả
    thay hai toán hạng và toán tử bằng kết quả
nếu danh sách không còn đúng một kết quả:
    báo lỗi
trả về kết quả

Chạy tay với gia = 1.000:
Công thức: gia 3 + 2 * 1 - 4 /
| Lượt | Phép tính | Kết quả |
|---|---|---:|
| 1 | 1000 + 3 | 1003 |
| 2 | 1003 * 2 | 2006 |
| 3 | 2006 - 1 | 2005 |
| 4 | 2005 / 4 | 501 |

Kết quả cuối cùng: 501
Độ phức tạp:
- Duyệt tìm toán tử nhiều lần: O(n²).
- Thay thế và dịch chuyển phần tử trong list: O(n²).
- Bộ nhớ phụ: O(n).
- Số phần tử được duyệt và sao chép: khoảng O(n²).

### Giải pháp 2
Ý tưởng:
- Chuyển công thức thành danh sách token.
- Duyệt từng token từ trái sang phải.
- Nếu là số thì đưa vào Stack.
- Nếu là toán tử thì lấy hai số trên cùng ra tính.
- Đưa kết quả trở lại Stack.
- Cuối cùng Stack phải còn đúng một phần tử.

Mã giả:
tokens = chuyển công thức thành danh sách
stack = []
for từng token:
    nếu token là số:
        push token vào stack
    ngược lại:
        nếu stack có ít hơn 2 phần tử:
            báo lỗi
        b = pop()
        a = pop()
        result = a op b
        push result vào stack
nếu stack không có đúng 1 phần tử:
    báo lỗi
trả về phần tử còn lại

Chạy tay với gia = 1.000:
Công thức: gia 3 + 2 * 1 - 4 /
| Token | Thao tác | Stack |
|---|---|---|
| gia | Đưa 1000 vào | [1000] |
| 3 | Đưa 3 vào | [1000, 3] |
| + | 1000 + 3 | [1003] |
| 2 | Đưa 2 vào | [1003, 2] |
| * | 1003 * 2 | [2006] |
| 1 | Đưa 1 vào | [2006, 1] |
| - | 2006 - 1 | [2005] |
| 4 | Đưa 4 vào | [2005, 4] |
| / | 2005 // 4 | [501] |

Kết quả cuối cùng: 501
Độ phức tạp:
- Chuyển công thức thành token: O(n).
- Duyệt token và tính toán: O(n).
- Mỗi token được xử lý một lần.
- Bộ nhớ phụ: O(n).

## 4. So sánh

| Tiêu chí              | Giải pháp 1 | Giải pháp 2 |
| --------------------- | ----------- | ----------- |
| Tốc độ | O(n²), chậm khi công thức dài | O(n), nhanh hơn |
| Bộ nhớ phụ | O(n) | O(n) |
| Độ dễ đọc | Dễ hiểu cách thay thế trong list | Dễ hiểu khi nắm được Stack |
| Dễ bảo trì | Phải xử lý việc tìm và thay thế nhiều lần | Tách biệt thao tác push, pop và tính toán |
| Phù hợp công thức dài | Không phù hợp vì phải duyệt và thay thế nhiều lần | Phù hợp vì chỉ duyệt token một lần |

Phiên bản Python, máy đo:
Python: 3.14.5
CPU: Intel64 Family 6 Model 140 Stepping 1, GenuineIntel
Máy: AMD64
Hệ điều hành: Windows-11-10.0.22631-SP0

| n     | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
| ----- | ---------------- | ---------------- |
| 1.000 |     2.260        |    0.398         |
| 2.000 |     9.475        |    0.789         |
| 4.000 |     77.865       |    3.064         |

Lựa chọn và lý do:
chọn giải pháp 2 sử dụng Stack
Vì giải pháp 2 chỉ cần duyệt mỗi token một lần, có độ phức tạp O(n). Giải pháp 1 phải tìm toán tử và thay thế phần tử nhiều lần nên có độ phức tạp O(n²).
Với công thức dài, giải pháp 2 tiết kiệm thời gian xử lý hơn và phù hợp với hệ thống khuyến mãi Haravan.