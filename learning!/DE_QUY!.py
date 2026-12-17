import time
"""học hàm đệ quy"""



# ! Lưu ý quan trọng → chữ đỏ (dễ thấy lỗi/cảnh báo)


# * Ý chính / công thức → chữ xanh lá (rất hợp để highlight note ôn bài)


# ? Câu hỏi / cần check lại → chữ xanh dương


# TODO việc cần làm → chữ cam


# // phần đã bỏ → gạch ngang mờ đi

import math

"""I. Khái niệm. """
# Đệ quy gồm hai phần:
# 1: Điểm dừng: là điều kiện để vòng lăp dừng lại, nếu không có thì s văng lỗi:
#               RecursionError: maximum recursion depth exceeded
# 2: Điểm lặp: cho dần về cuối
# các bước tư duy là:
# 1: Làm sao để kết thúc vòng lặp?
# 2: Làm sao để bài toán giảm đi một nấc
# 3: Niềm tin để nó thật sự hoạt động
"""II.thực"""
"""300 bài đệ quy cơ bản"""


# ví dụ 1:
def dem_nguoc(n):  # cho đếm ngược từ số n về 0:
    # 1. Điểm dừng nếu n == 0:
    if n == 0:
        print("hết rồi bro")
        return
    print(n)
    # 2. gọi lại chính nó nhưng biến lần này là n - 1
    dem_nguoc(n - 1)


print(dem_nguoc(3))


# ví dụ 2:
def dao_chuoi(s: str) -> str:
    # 1. Điểm dừng (Base case): chuỗi rỗng hoặc còn 1 ký tự thì khỏi đảo nữa
    if len(s) <= 1:
        return s

    # 2. Bước đệ quy: bốc chữ cái đầu tiên (s[0]) đẩy ra sau cùng, phần đuôi (s[1:]) xử lý tiếp
    return dao_chuoi(s[1:]) + s[0]
    ### Ví dụ đoạn này là chữ p bóc ra cuối rồi để ython để đoạn sau xử lí tiếp
    ### = > ythonp


print(dao_chuoi("python"))  # -> "nohtyp"


# ví dụ 3:
def tong(n):
    if n == 1:
        return 1
    return n + tong(n - 1)


print(tong(3))


# ví dụ 4: Luy thua (x, n)
def luy_thua(x, n):
    if n == 0:
        return 1
    return x * luy_thua(x, n - 1)


print(luy_thua(5, 0))


# ví dụ 5: Tổng các chữ số đã cho
def tong_chu_so(n):
    if n < 10:
        return n
    digit = n % 10  # phép chia lấy phần dư! nghĩa là nếu 1234 thì chia 10 dư 4
    n = n // 10  # trừ 1 đi số đã lấy
    return tong_chu_so(n) + digit


print(tong_chu_so(1234))

# ví dụ 6: kiểm tra đối xứng:


def la_doi_xung(s) -> bool:
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return la_doi_xung(s[1:-1])


print(la_doi_xung("AAIAA"))

# ví dụ 7: đếm chữ số


def dem_chu_so(n):
    if n < 10:
        return 1
    n = n // 10
    return 1 + dem_chu_so(n)


# ví dụ 8: số lớn nhất trong n


def max_chu_so(n):
    if n < 10:
        return n
    digit = n % 10
    return max(digit, max_chu_so(n // 10))


# ví dụ 9: tổng phân số:


def tong_phan_so(n):
    if n == 1:
        return n
    digit = 1 / n
    return digit + tong_phan_so(n - 1)


# ví dụ 10: căn lòng nhau!
def can_long_nhau(n):
    if n == 1:
        return math.sqrt(2)
    return math.sqrt(2 + can_long_nhau(n - 1))


# ví dụ 11: ucln
def ucln(a, b):
    if b == 0:
        return a
    return ucln(b, a % b)


##### ! 2. đệ quy + list! #####
# kĩ thuật slicing list !
# ? = > ds[0] = > lấy phần tử đầu tiên !
# ? = > ds[1:]= > cắt thk cu đầu tiên, lấy tất cả bọn còn lại, tương tự n
# ? = > ds[:1] = ds[0]
# *ĐỐI VỚI LIst trong đệ quy:
# TODO Ví dụ: [4, 9, 2, 7] → Đầu 4, Đuôi [9, 2, 7] → [2, 7] → [7] → [] ===== ds[1:]
# vậy thì nguyên tắc cốt lõi là xử lí giá trị đầu(ds[0]) => rồi để ĐQ làm vc
# còn lại: len == 0 cho bài cộng
# len <= 1 Dùng cho bài so sánh (như tim_max — không thể trả 0 khi rỗng vì lỡ list toàn số âm [-5, -2, -9]; hoặc la_tang_dan vì cần ít nhất 2 phần tử mới so được ds[0] với ds[1]).
# // ví dụ 12:
def tich_list(ds: list[int | float]) -> int | float:  # ( này key )
    if len(ds) == 0:
        return 1
    return ds[0] * tich_list(ds[1:])


def dao_list(ds: list[int | float]):  # ( này key )
    if len(ds) == 0:
        return []
    return dao_list(ds[1:]) + [ds[0]]


def tong_list(ds: list[int | float]) -> int | float:  # ( này key )
    if len(ds) == 0:
        return 0
    return ds[0] + tong_list(ds[1:])


print(tich_list([1, 2, 3, 4]))


# ? Đề bài: Đếm xem giá trị x xuất hiện bao nhiêu lần trong ds (không dùng .count()). Ví dụ: dem_x([1, 2, 1, 3, 1], 1) -> 3.
def dem_x(ds: list[int | float], x: int | float) -> int:  # ( này key )
    if len(ds) == 0:
        return 0
    if x == ds[0]:
        return 1 + dem_x(
            ds[1:], x
        )  # * Nếu có ý chính thì cộng 1 vào kết quả đệ quy của phần còn lại
    return dem_x(ds[1:], x)
    # không thì return danh sách và bỏ lại giá trị n tại đó


print("dem x trong khoang:", dem_x([1, 2, 1, 3, 1], 1))


# ? Đề bài: Trả về True nếu các phần tử trong ds xếp theo thứ tự không giảm, ngược lại False. Ví dụ: la_tang_dan([1, 3, 5, 4]) -> False.
def la_tang_dan(ds: list[int | float]) -> bool:  # ( này key )
    if len(ds) <= 1:
        return True
    if ds[0] > ds[1]:
        return False
    return la_tang_dan(ds[1:])


print("la tang dan:", la_tang_dan([1, 5, 6, 9]))  # ? là True!


# ? Đề bài: lọc chẳn
def loc_chan(ds: list[int | float]):
    if len(ds) == 0:
        return []
    if ds[0] % 2 == 0:
        return [ds[0]] + loc_chan(ds[1:])
    return loc_chan(ds[1:])


print("loc chan:", loc_chan([1, 2, 3, 4, 5, 6, 8, 120312]))


def loc_le(ds: list[int | float]):
    if len(ds) == 0:
        return []
    if ds[0] % 2 != 0:
        return [ds[0]] + loc_le(ds[1:])
    return loc_le(ds[1:])


def tong_list_long(ds):
    tong = 0
    for x in ds:
        if isinstance(x, list):
            tong += tong_list_long(x)
        else:
            tong += x
    return tong


print("tong list long:", tong_list_long([1, 2, [3, 4], 5, [6, 7, 9]]))


# ?Đề bài: Đếm có bao nhiêu chữ cái thuộc nhóm 'ueoai' (không phân biệt hoa thường) trong s. Ví dụ: dem_nguyen_am("Python") - > 1.
def dem_nguyen_am(s):
    if len(s) == 0:
        return 0
    if s[0].lower() in "aeiou":
        return 1 + dem_nguyen_am(s[1:])
    return dem_nguyen_am(s[1:])


print("dem nguyen am:", dem_nguyen_am("Python"))


# ? Đề bài: Trả về chuỗi mới sau khi loại bỏ hết ký tự ch (không dùng .replace()). Ví dụ: xoa_ky_tu("banana", "a") -> "bnn".
def xoa_ky_tu(s, c):
    if len(s) == 0:
        return ""
    if s[0] == c:
        return xoa_ky_tu(s[1:], c)
    return s[0] + xoa_ky_tu(s[1:], c)


print("xoa ky tu:", xoa_ky_tu("banana", "a"))


def rut_gon(s):
    # TODO: Điểm dừng: Nếu s chỉ còn 1 kí tự => trả về s
    if len(s) <= 1:
        return s
    # TODO: Nếu như
    if s[0] == s[1]:
        return rut_gon(s[1:])
    return s[0] + rut_gon(s[1:])


print("rut gon ki tu", rut_gon("coogaiiitoithuoonggggnayyyhoaaatheomayyyygioo"))


# ! ==>> Bản chất của return trong đệ quy: khi return thực thi, nó mang giá trị về cho nơi gọi ngay trước đó và đóng đúng lần thực thi hiện tại của hàm:
# ! Trong lúc đang chờ lời gọi đệ quy chạy xong (đi xuống):  RAM vẫn giữ chỗ cho tầng hiện tại trên một vùng nhớ gọi là Call Stack (ngăn xếp lời gọi hàm). Mỗi lần gọi hàm tạo ra một khung nhớ riêng (stack frame) để lưu biến cục bộ (s, s[0]), vị trí dòng code đang tạm dừng và phép toán còn dang dở.
# ! khi đang chờ lời gọi hàm con thì giữ chỗ trên Call Stack; khi return thực thi xong thì trả giá trị lên trên và xóa chỗ của tầng đó.
# TODO Pha 1 — Gọi đệ quy (Push: vào sau lên đỉnh)                Pha 2 — Trả kết quả (Pop: đỉnh ra trước)

# TODO  [Đỉnh]        rut_gon("h")   <-- vào sau cùng             rut_gon("h")                                                 ──► trả "h" (ra trước tiên)
# TODO                rut_gon("ch")      (đang chờ)               rut_gon("ch")                                                ──► 'c' + "h" = "ch"
# TODO  [Đáy]         rut_gon("ech") <-- vào đầu tiên             rut_gon("ech")                                               ──► 'e' + "ch" = "ech" ──► print
# TODO  KẾT Luận:              vào đầu tiên; nhưng phải đợi để phần các tầng dưới gửi dữ liệu lên để print

print("rut gon ki tu 2:", rut_gon("ech"))


# ? 300 bài đệ quy nâng cao
# ? ví dụ 1: Đề yêu cầu trả về số Fibonacci thứ n, với dãy bắt đầu từ chỉ số 0:
# ! Công thức: F(n) = F(n - 1) + F(n - 2)
def fibonacci(n):
    try:
        if n <= 1:
            return n
        return fibonacci(n - 1) + fibonacci(n - 2)
    except ValueError:
        print("sai")


# ?                fib(4)
# ?            /            \
# ?         fib(3)         fib(2)
# ?        /     \         /    \
# ?     fib(2)  fib(1)  fib(1)  fib(0)
# ?     /    \
# ?  fib(1)  fib(0)
print("siêu cấp test máy", fibonacci(42))
start = time.perf_counter()
ket_qua = fibonacci(35)
end = time.perf_counter()

print(f"Kết quả: {ket_qua}")
print(f"Thời gian chạy: {end - start:.4f} giây")
#? Đề bài: chuyển đỗi số nguyên dương int sang mã nhị phân
def sang_nhi_phan():
    pass
#? Lũy thừa nhanh
def luy_thua_nhanh(x, n):
    if n == 0:
        return x
    if n % 2 == 0:
        half = luy_thua_nhanh(x, n // 2)
        return half * half
    return x * luy_thua_nhanh(x, n - 1)
# ? tim_max(ds): Tìm số lớn nhất trong list (cấm dùng max(), nhớ lưu max_duoi vào biến 1 lần tránh gọi đệ quy 2 lần!).
def tim_max(ds: list[int | float]):  # ( này key )
    if len(ds) == 1:
        return ds[0]
    max_con = tim_max(ds[1:])
    if ds[0] > max_con:
        return ds[0]
    return max_con
# ? tim_vi_tri(ds, x, i=0): Tìm vị trí đầu tiên của x bằng tham số đếm i=0, không thấy trả -1.
def tim_vi_tri(ds, x, i=0):
    if len(ds) == 0:
        return -1
    if ds[0] == x:
        return i
    return tim_vi_tri(ds[1:], x, i + 1)
def tim_vi_tri_2(ds, x):
    if len(ds) == 0:
        return -1
    if ds[0] == x:
        return 0
    vi_tri_con = tim_vi_tri_2(ds[1:], x)
    if vi_tri_con == -1:
        return -1
    return vi_tri_con + 1
# ? lam_phang(ds): Biến list lồng nhiều tầng [1, [2, [3, 4]], 5] → [1, 2, 3, 4, 5].
def lam_phang(ds):
    ket_qua = []
    for x in ds:
        if isinstance(x, list):
            ket_qua.extend(lam_phang(x))  # Đệ quy bóc vỏ rồi nối các phần tử ra
        else:
            ket_qua.append(x)  # Không phải list thì nhặt bỏ vô
    return ket_qua


print(lam_phang([1, [2, 3], [4, [5, [6]]]]))
# Output: [1, 2, 3, 4, 5, 6]