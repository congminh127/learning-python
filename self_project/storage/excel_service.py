from pathlib import Path
import pandas as pd


def load_excel(excel_path: Path) -> list[dict]:
    bang_diem_raw = pd.read_excel(excel_path, engine="calamine", header=None)
    # 0: quét lấy năm học và semester
    #### kĩ thuật quét bản của iloc và loc đ tách dữ liệu ####
    for i in bang_diem_raw.iloc[:6].stack():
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
            # năm học lấy hai số theo thứ tự thứ 1 và 2

    # 1. Cắt vùng dữ liệu học sinh (từ dòng index 8, lấy 14 cột đầu A -> N)
    df = bang_diem_raw.iloc[8:, :14].copy()
    df.columns = [
        "student_number", "student_id", "student_full_name", "DoB", "gender", "class_name",
        "toan", "ly", "hoa", "sinh", "tin", "van", "su", "anh"
    ]
    # 2. Loại bỏ dòng trống (nếu có) và chuẩn hóa các cột thông tin dạng chuỗi/số
    df = df.dropna(subset=["student_id"])
    text_cols = ["student_id", "student_full_name", "DoB", "gender", "class_name"]
    Subject = ["toan", "ly", "hoa", "sinh", "tin", "van", "su", "anh"]
    df["student_number"] = pd.to_numeric(df["student_number"], errors="coerce").fillna(0).astype(int)
    for col in text_cols:
        df[col] = df[col].fillna("").astype(str).str.strip()

    for col in Subject:
        df[col] = pd.to_numeric(df[col].astype(str).str.replace(",", "."), errors="coerce").fillna(0.0)
    # 3 chuẩn hóa cai bảng đơn thuần thành cái chuỗi
    df["semester"] = semester
    df["school_year"] = school_year
    return df.to_dict(orient="records")



if __name__ == "__main__":
    base_path = Path(__file__).resolve().parent.parent
    excel_path = base_path / "dataset" / "bang_diem_hoc_ky_2025_2026(2).xls"
    print(load_excel(excel_path))
    ket_qua = load_excel(excel_path)
    print("Tổng số học sinh đọc được:", len(ket_qua))
    print("Học sinh đầu tiên:", ket_qua[0])
    print("Học sinh cuối cùng:", ket_qua[-1])
    ket_qua = load_excel(excel_path)
    print(ket_qua[0]["semester"])  # In ra: HK2
    print(ket_qua[0]["school_year"])  # In ra: 2025-2026
