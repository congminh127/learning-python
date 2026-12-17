'''THƯ VIỆN PANDAS '''
import pandas as pd

print("HỌC PANDAS")
"""là công cụ giúp đọc file excel dưới dạng code của python!"""
'''#! 1 : Series'''
print("=" * 20, "Series", "=" * 20)
# bảng 1 chiều - 1 cột duy nhất !
# vd như 45 bạn có 45 cái điểm toán của riêng mình vậy
diem_toan = pd.Series([8.5, 7.0, 9.2], index=["minh", "nam", "hai"])            
print(diem_toan + 0.2)
# Kết quả:
# 0    8.7
# 1    7.2
# 2    9.4
# dtype: float64
print("=" * 20, "DataFrame", "=" * 20)
'''# 2 : DataFrame'''
# Bảng 2 chiều - gồm Hàng và cột!
# là 1 bảng điểm hoàn chỉnh gồm nhiều bạn, điểm và môn
# 1 bảng dataFrame là gồm 1 đống rác series gom lại
"""Khác với OOP, pd tư duy theo cột dọc vì mỗi cột chứa của riêng 
 mình thay vì là mỗi em học sinh mỗi con chữ như HĐT."""
data_1 = {'toan': [1, 2, 3],
          'van': [4, 5, 6], }
df_1 = pd.DataFrame(data_1, index=["minh", "nam", "hai"])
#                  a  b
#               x  1  4
#               y  2  5
#               z  3  6
print(df_1)
data_2 = [
    {"ten": "minh", "toan": 9.2, "van": 5},
    {"ten": "nam", "toan": 3.5, "van": 7},
    {"ten": "hai", "toan": 5, "van": 8},
]

df_2 = pd.DataFrame(data_2)
print(df_2)
'''# 3 : Thao tác cơ bản'''
print("=" * 20, "thao tác cơ bản", "=" * 20)
print(df_2.head(1))  # df.head(n) in n hàng dữ liệu trong df coi thử.
print(df_2.tail(1))  # tương tự nhưng từ dưới đếm lên !
print(df_2.shape)  # trả về tuple (số_hàng, số_cột), ví dụ (3, 3).
print(df_2[["ten", "toan"]])  # trả về series hoặc dataframe
print(df_2["ten"],
      [df_2["toan"] < 8.0])  # lọc dòng cơ bản.
print(df_2["toan"] >= 8.0)  # lọc dòng trả về true/false(bool).
df_2["dtb"] = (df_2["toan"] + df_2["van"]) / 2
print(df_2)
'''# 4 : Cắt tọa độ với .iloc (theo số) và .loc (theo tên)

tuân theo 1 quy luật cơ bản:
                    df.iloc[vùng_hàng, vùng_cột]

'''
print("=" * 20, "iloc & loc", "=" * 20)
data_3 = [
    {"ten": "minh", "toan": 9.2, "van": 5, "li": 8},
    {"ten": "nam", "toan": 3.5, "van": 7, "li": 2},
    {"ten": "hai", "toan": 5, "van": 8, "li": 3},
    {"ten": "tam", "toan": 9, "van": 2, "li": 7}
]
# ! b) Giả lập bảng điểm đọc từ Excel (header=None)
df_3 = pd.DataFrame(data_3)
# a) iloc - lọc interger(số). =========================================> sẽ áp đảo và dùng phần lớn đ tạo ra bd sạch
# đọc là vậy cho đễ hiêu là iloc[x,y] là gọi ng đứng ở vị tri x ở cột y theo index gốc 

print(df_3)

print("1/df_3.iloc[0]")  # => in ra bảng điểm của minh

print(df_3.iloc[0])

print("2/df_3.iloc[1]")  # => in ra bảng điểm của nam

print(df_3.iloc[1])

print("3/df_3.iloc[2]")  # = > in  ra bảng điêm của hải

print(df_3.iloc[2])

print("4/df_3.iloc[2,3]")

print(df_3.iloc[2, 3])  # = > in ra điểm lí của hải
# b) loc - lọc theo str(tên) ===================================> phần lớn lọc phần dữ liệu còn lại
# tương tự là loc[x,y] là người đeo bảng tên số x, y là ten hãn của coojt

print("5/df_3.loc[0]")  # = > giống print(df_3.iloc[0])
# bởi vì minh đều là thằng mang cái bảng số 0 cũng là thằng đứng ở 0
# à do không đặt index nên giống nhau
df_3_ten = df_3.set_index("ten")  # ?
print("in ra đểm lí của mih")
print(df_3_ten.loc["minh", "li"])  # in ra điểm lí của thk minh
# Giả lập bảng thô đọc từ Excel (header=None)
df_tho = pd.DataFrame([
    ["Uel", None, None, None, None],  # Hàng 0: tuất
    ["BẢNG ĐIỂM LỚP 12A16", None, None, None, None],  # Hàng 1: gay
    ["STT", "Tên", "Toán", "Văn", "Thể dục"],  # Hàng 2: tiêu đề cột
    [1, "Minh", 9.0, 7.5, "Đ"],  # Hàng 3: học sinh đầu tiên (dong_bat_dau = 3)
    [2, "Nam", 6.5, 8.0, "Đ"],  # Hàng 4: học sinh thứ hai
])

print("bảng điêm thô")

print(df_tho)
# Cắt từ hàng 3 tới hết, và lấy từ cột 0 tới trước cột 4 (bỏ cột Thể dục)
df_sach = df_tho.iloc[2:, :4].reset_index(drop=True)

print("bảng điểm sạch")

print(df_sach)

'''# 5 : Sức mạnh của Index'''
'''NÓI BỐ NÓ RA THÌ THẰNG CU NÀY LÀ CÁI PHỤC LỤC THÔI!'''
print("=" * 20, "Index", "=" * 20)
# 1. Đưa cột "ten" ra làm index để tra cứu gọn bằng .loc
df_index = df_3.set_index("ten")

print(df_index.loc["hai"])  # Bốc thẳng hồ sơ của Hải

# 2. Tự động khớp đúng tên khi cộng 2 danh sách xếp lộn xộn thứ tự
s_toan = pd.Series([9, 4, 5], index=["minh", "nam", "hai"])
s_van = pd.Series([8, 5, 7], index=["hai", "minh", "nam"])

print(s_toan + s_van)

# Pandas tự khớp: hai=13, minh=14, nam=11 (không bị cộng lệch người!)

# 3. Reset lại số thứ tự 0, 1, 2... sạch sẽ
df_reset = df_index.reset_index()
print(df_reset)
'''# 6 : Ép kiểu số an toàn & xuất ngược về list[dict]'''
print("=" * 5, "Ép kiểu số an toàn & xuất ngược về list[dict]", "=" * 5)

df_loi = pd.DataFrame([
    {"ten": "Minh", "toan": "8.5"},
    {"ten": "Nam",  "toan": "chưa thi"},  # Ô dính chữ gây lỗi nếu ép float() thường
])
print("danh sách loi")
print(df_loi)
# 1. Ép sang số, lỗi tự biến thành NaN, sau đó thay NaN bằng 0.0 ( có thể fill 0.o bằng fillna(0.0)
df_loi["toan"] = pd.to_numeric(df_loi["toan"], errors="coerce").fillna(0.0)

# 2. Chuyển bảng thành list các dict để truyền vào class OOP
danh_sach_hs = df_loi.to_dict(orient="records")
print("danh sach hs")
print(danh_sach_hs)
# Kết quả: [{'ten': 'Minh', 'toan': 8.5}, {'ten': 'Nam', 'toan': 0.0}]
#### kĩ thuật quét bản của iloc và loc đ tách dữ liệu ####
for i in df_1.iloc[:6].stack():
    # đi i qua từ 1 - > 6 dòng đầu trong excel
    text = str(i).strip().lower()
    # đống gói hết tất cả i qua từng dòng
    if "học kỳ" in text and "năm học" in text:  # chỉ lấy i thuộc học kì hoặc năm học
        clean = text.replace(",", " ").replace("-", " ")  # cắt gọt
        nums = []  # = >> khởi tạo danh sách
        for tu in clean.split():  # ['học', 'kỳ', '2', 'năm', 'học', '2025', '2026'].
            if tu.isdigit():
                nums.append(tu)  # lấy số [2 , 2025 , 2026]
        semester = f"HK{nums[0]}"
        # học kì lấy số 2 đầu tiên
        school_year = f"{nums[1]}-{nums[2]}"
        # năm học lấy hai số theo thứ tự thứ 1 và