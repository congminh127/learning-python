from pathlib import Path
import pandas as pd



if __name__ == '__main__':
    # mỗi lần xuất hiện của parent là đường dẫn lùi 1 cấp, xóa cái ầu
    # ứng dụng là chỉ đường dẫn file chính xác tránh bị lỗi FileNotFound Error
    # parent 1 = > self_project\storage
    # parent 2 => NGUYENCONGMINH_K264111426_K26411E\self_project\
    base_path = Path(__file__).resolve().parent.parent
    excel_path = base_path / "dataset" / "bang_diem_hoc_ky_2025_2026.xls"
    # thì lúc này nó đang chỉ vào NGUYENCONGMINH_K264111426_K26411E\self_project\dataset\ =>>>

    # gọi thằng em df_raw ra
    df_raw = pd.read_excel(excel_path, engine="calamine", header=None)  # dùng calamity,xlrd lỗi cmn thời
    # lọc bớt cái phần đầu bản
    df_clean = df_raw.iloc[8:, :14].copy()
    df_clean.columns = [
        "stt", "ma_hs", "ho_ten", "ngay_sinh", "gioi_tinh", "lop",
        "toan", "ly", "hoa", "sinh", "tin", "van", "su", "anh"]
    # xét key phục lục là stt học sinh
    # thực ra thì loc và iloc sẽ xét đi theo index từ đầu đến cuối
    # bắt nó kiếm str mà index là "stt" th nó sẽ nOOOR
    # khắc chế cái cl này thì dùng df[df["ho_ten"] == "Nguyễn Công Minh"] là oke ngay, nó sẽ mò đến tên thay vì index
    df_clean_index = df_clean.set_index("stt")

    pd.set_option("display.max_columns", None)

    pd.set_option("display.width", 1000)

    print(df_clean_index)
    print("\nTra thử 1 bạn:", df_clean_index.loc[22])
    print(df_clean[df_clean["ho_ten"] == "Nguyễn Công Minh"])
