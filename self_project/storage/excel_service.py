from pathlib import Path
import pandas as pd


def load_excel(excel_path: Path) -> list[dict]:
    bang_diem_raw = pd.read_excel(excel_path, engine="calamine", header=None)
    # 1. Cắt vùng dữ liệu học sinh (từ dòng index 8, lấy 14 cột đầu A -> N)
    df = bang_diem_raw.iloc[8:, :18].copy()
    df.columns = [
        "stt", "ma_hs", "ho_ten", "ngay_sinh", "gioi_tinh", "lop",
        "toan", "ly", "hoa", "sinh", "tin", "van", "su", "anh","gdtc"
        ,"gdqp","gddp","HDTN"
    ]
    # 2. Loại bỏ dòng trống (nếu có) và chuẩn hóa các cột thông tin dạng chuỗi/số
    df = df.dropna(subset=["ma_hs"])
    text_cols = ["ma_hs","ho_ten", "ngay_sinh","gioi_tinh", "lop"]
    Subject = ["toan", "ly", "hoa", "sinh", "tin", "van", "su", "anh"]
    None_grade_Sub = ["gdtc","gddp","HDTN"]
    for col in text_cols:
        df[col] = df[col].fillna("").astype(str).str.strip()
    for col in None_grade_Sub:
        df[col] = pd.to_numeric(df[col], errors="coerce").fillna(10.0)
    for col in Subject:
        df[col] = df[col].fillna("").astype(float)
    # 3 chuẩn hóa cai bảng đơn thuần thành cái chuỗi
    return df.to_dict(orient="records")
if __name__ == "__main__":
    base_path = Path(__file__).resolve().parent.parent
    excel_path = base_path / "dataset" / "bang_diem_hoc_ky_2025_2026.xls"
    print(load_excel(excel_path))
