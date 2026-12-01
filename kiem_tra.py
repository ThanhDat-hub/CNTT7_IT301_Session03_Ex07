
from tiet_kiem_online import balance_after, history

assert balance_after(10000000, 6, 1) == 10600000

assert balance_after(10000000, 6, 3) == 11910160

assert history(10000000, 6, 3) == [
    10000000,
    10600000,
    11236000,
    11910160
]

assert balance_after(10000000, 6, 0) == 10000000

assert history(10000000, 6, 0) == [10000000]

print("Đã vượt qua cả 5 bài kiểm tra!")
