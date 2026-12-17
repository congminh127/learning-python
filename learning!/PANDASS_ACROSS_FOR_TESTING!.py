from pathlib import Path
import pandas as pd
import numpy as np

"""FILE TEST_PANDAS!"""
base_path = Path(__file__).resolve().parent.parent
excel_path = base_path / "self_project" / "dataset" / "bang_diem_hoc_ky_2025_2026.xls"
# thì lúc này nó đang chỉ vào NGUYENCONGMINH_K264111426_K26411E\self_project\dataset\ =>>>

# gọi thằng em df_raw ra
df_raw = pd.read_excel(
    excel_path, engine="calamine", header=None
)  # ! dùng calamity,xlrd lỗi cmn thời
# lọc bớt cái phần đầu bản
df_clean = df_raw.iloc[8:, :14].copy()
df_clean.columns = [
    "stt",
    "ma_hs",
    "ho_ten",
    "ngay_sinh",
    "gioi_tinh",
    "lop",
    "toan",
    "ly",
    "hoa",
    "sinh",
    "tin",
    "van",
    "su",
    "anh",
]
# xét key phục lục là stt học sinh
# thực ra thì loc và iloc sẽ xét đi theo index từ đầu đến cuối
# bắt nó kiếm str mà index là "stt" th nó sẽ nOOOR
# khắc chế cái cl này thì dùng df[df["ho_ten"] == "Nguyễn Công Minh"] là oke ngay, nó sẽ mò đến tên thay vì index
df_clean_index = df_clean.set_index("stt")

pd.set_option("display.max_columns", None)

pd.set_option("display.width", 10 * 10)

print(df_clean_index)
print("\nTra thử 1 bạn:", df_clean_index.loc[22])
print(df_clean[df_clean["ho_ten"] == "Nguyễn Công Minh"])
#### KĨ THUẬT QUÉT CỦA PANDAS ####
for i in df_clean.iloc[:6].stack():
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
##########################################################################################################
#### LÔI HẾT ĐIỂM VĂN RA VÀ NUMPY! ####
diem_van = df_clean["van"].to_numpy()
diem_van = pd.to_numeric(
    df_clean["van"], errors="coerce"
).to_numpy()  # đm qeeen ép điểm là bay màu ngay
print(" Numpy!")
print(diem_van)
print("điểm trung bình", np.mean(diem_van))
print("Trung vị:", np.median(diem_van))
print("std:", np.std(diem_van))
print("số bạn trên 6.5", np.sum(diem_van >= 6.5))
#########################################################################################################
print("set · tuple · lambda · sorted()")
df_dict = df_clean.to_dict(orient="records")
print(df_dict)

MON_HOC = (
    "toan",
    "ly",
    "hoa",
    "sinh",
    "tin",
    "van",
    "su",
    "anh",
)  # Tuple khóa cứng 8 môn


def calculate_gpa(student):
    """Tính điểm trung bình cộng các môn văn hóa, làm tròn 2 chữ số."""
    tong = sum(float(student[mon]) for mon in MON_HOC)
    # ! trong đó student[mon] là lấy ra điểm từng môn trong tuple MON_HOC
    return round(tong / len(MON_HOC), 2)


def xep_loai(gpa):
    if gpa >= 9.0:
        return "Giỏi"
    elif gpa >= 8.5:
        return "bth"
    else:
        return "Trung bình"


# Duyệt qua toàn bộ list df_dict để tính GPA cho cả lớp
print("Danh sách GPA của cả lớp:")
ds_gpa = [(sv["ho_ten"], gpa := calculate_gpa(sv), xep_loai(gpa)) for sv in df_dict]
print(ds_gpa[:44])

print("sắp xếp theo điểm trung bình giảm dần")
ds_Xs = sorted(ds_gpa, key=lambda x: x[1], reverse=True)
print(ds_Xs[:44])
