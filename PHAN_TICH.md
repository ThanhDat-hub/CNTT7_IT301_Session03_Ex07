# PHÂN TÍCH LỖI – BÀI TIẾT KIỆM ONLINE

## 1. Phân tích lỗi hàm balance_after

Dữ liệu:

- Tiền gửi ban đầu: 10.000.000đ
- Lãi suất: 6%/năm
- Thời gian: 3 năm

Mã cũ:

```python
def balance_after(principal, rate, years):
    if years == 1:
        return principal + principal * rate // 100
    return balance_after(principal, rate, years - 1) + principal * rate // 100
```

Chạy tay từng tầng:

| Tầng | years | Phép tính | Giá trị trả về |
|---|---:|---|---:|
| 1 | 1 | 10.000.000 + 10.000.000 × 6 // 100 | 10.600.000 |
| 2 | 2 | 10.600.000 + 600.000 | 11.200.000 |
| 3 | 3 | 11.200.000 + 600.000 | 11.800.000 |

**Nguyên nhân:**

Lãi mỗi năm đều được tính trên số tiền gửi ban đầu `principal`, không phải số dư của năm trước.

Năm 1 vẫn đúng vì số dư đầu năm 1 chính là tiền gửi ban đầu 10.000.000đ.

Từ năm 2 trở đi, cách tính sai vì không áp dụng lãi kép.

## 2. Sửa phần ghép của balance_after

Cần lấy số dư năm trước để tính lãi cho năm hiện tại.

Code sửa:

```python
def balance_after(principal, rate, years):
    if years == 0:
        return principal

    previous_balance = balance_after(principal, rate, years - 1)

    interest = previous_balance * rate // 100

    return previous_balance + interest
```

Kiểm tra 3 năm:

- Năm 0: 10.000.000đ
- Năm 1: 10.000.000 + 600.000 = 10.600.000đ
- Năm 2: 10.600.000 + 636.000 = 11.236.000đ
- Năm 3: 11.236.000 + 674.160 = 11.910.160đ

Kết quả đúng là **11.910.160đ**.

## 3. Phân tích trường hợp years = 0

Mã cũ chỉ có điều kiện:

```python
if years == 1:
    return ...
```

Khi gọi:

```python
balance_after(10000000, 6, 0)
```

Điều kiện không đúng, chương trình tiếp tục gọi:

```python
balance_after(10000000, 6, -1)
balance_after(10000000, 6, -2)
balance_after(10000000, 6, -3)
```

Số năm ngày càng giảm và không bao giờ gặp điều kiện cơ sở.

Kết quả là chương trình báo `RecursionError`.

**Cách sửa:**

```python
if years == 0:
    return principal
```

Vì 0 năm là trường hợp nhỏ nhất hợp lệ, số dư phải bằng số tiền gửi ban đầu.

## 4. Phân tích lỗi hàm history

Gọi:

```python
history(10000000, 6, 2)
```

Mã cũ:

```python
def history(principal, rate, years):
    if years == 0:
        return [principal]
    return history(principal, rate, years - 1).append(balance_after(principal, rate, years))
```

Chạy từng tầng:

**Tầng 1: years = 0**

```python
return [10000000]
```

Trả về danh sách `[10000000]`.

**Tầng 2: years = 1**

```python
return [10000000].append(10600000)
```

Phương thức `append()` chỉ thêm phần tử vào danh sách và trả về `None`.

Do đó tầng 2 trả về `None`.

**Tầng 3: years = 2**

Chương trình thực hiện:

```python
None.append(11236000)
```

Không thể gọi `append()` trên `None`, nên xuất hiện lỗi:

```text
AttributeError: 'NoneType' object has no attribute 'append'
```

**Cách sửa:** Tách việc thêm phần tử và việc trả về danh sách thành hai câu lệnh riêng.

## 5. Sửa hàm history và phân tích số lần gọi

Có thể viết:

```python
def history(principal, rate, years):
    if years == 0:
        return [principal]

    result = history(principal, rate, years - 1)

    next_balance = result[-1] + result[-1] * rate // 100

    result.append(next_balance)

    return result
```

Hàm này lấy số dư cuối cùng trong lịch sử năm trước để tính số dư năm hiện tại.

**Ưu điểm:**

- Không cần gọi lại `balance_after()` ở mỗi tầng.
- Mỗi năm chỉ cần tính lãi một lần.
- Không cần tính lại số dư từ năm đầu tiên.
- Trả về danh sách đúng từ năm 0 đến năm cần tính.

Với `years = n`:

- Hàm `history` có n + 1 lần được gọi, tính cả trường hợp cơ sở.
- Có n bước tính toán và thêm số dư.
- Không cần gọi thêm `balance_after()`.

Nếu gọi `balance_after()` ở mỗi tầng như một cách khác, tổng số lần gọi hàm này (tính cả các tầng cơ sở) sẽ là:

```text
2 + 3 + 4 + ... + (n + 1)
= n(n + 3) / 2
```

Vì vậy, cách dùng số dư cuối trong danh sách hiệu quả hơn, tránh tính toán lặp lại.

## 6. Vì sao phải làm tròn xuống từng năm?

Theo quy định ngân hàng, lãi phải được làm tròn xuống tới đồng ngay trong từng năm trước khi cộng vào số dư.

Không thể đợi đến cuối kỳ mới làm tròn vì số dư đầu năm tiếp theo phụ thuộc vào số dư đã được làm tròn của năm trước.

Ví dụ:

- Tiền gửi: 1đ
- Lãi suất: 50%/năm
- Thời gian: 2 năm

**Cách 1: Làm tròn từng năm**

Năm 1:

```text
Lãi = 1 × 50 // 100 = 0đ
Số dư = 1đ
```

Năm 2:

```text
Lãi = 1 × 50 // 100 = 0đ
Số dư = 1đ
```

Kết quả: 1đ.

**Cách 2: Chỉ làm tròn ở cuối**

```text
1 × 1,5 × 1,5 = 2,25đ
```

Làm tròn xuống cuối kỳ được 2đ.

Hai cách cho kết quả khác nhau:

- Làm tròn từng năm: 1đ.
- Chỉ làm tròn cuối kỳ: 2đ.

Vì vậy phải sử dụng phép chia nguyên `//` trong từng năm.

## 7. Kết luận

Chương trình ban đầu có ba lỗi chính:

1. Tính lãi trên tiền gốc ban đầu thay vì số dư năm trước, khiến sai kết quả lãi kép.
2. Thiếu trường hợp cơ sở `years == 0`, gây lỗi `RecursionError`.
3. Sử dụng `return list.append(x)`, khiến hàm trả về `None` và gây lỗi `AttributeError`.

Sau khi sửa, hai hàm đều thực hiện đúng quy tắc lãi kép, làm tròn xuống từng năm và trả về lịch sử số dư chính xác.