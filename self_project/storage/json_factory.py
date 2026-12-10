import json
from pathlib import Path

from self_project.models.Account import Account

'''json_factory.py, tạo ra để viết / sửa / đọc giữa các hàm với nhau, có hai ý chính là đọc và ghi
với đọc: json.load: là load từ bộ nhớ lên RAM
với ghi: json.dump: là đổ rác(dump) toàn bộ object xuống file json 
Write: hoạt động theo kiểu: gom object thành một cái dict = > mở cổng => đổ từ RAM xuống
READ: ____________________: mở cổng = > ghi dữ liệu lên RAM = > đúc thành cái khuôn'''


class JsonFactory:
    @staticmethod
    def write_json(file_path, list_objects):
        data = [obj.to_dict() for obj in list_objects]
        # gom object thành một cái dict
        Path(file_path).parent.mkdir(parents=True, exist_ok=True)
        with open(file_path, "w", encoding="utf-8") as f:
            # mở cổng
            json.dump(data, f, ensure_ascii=False, indent=4)
            # đổ rác

    @staticmethod
    def read_json(file_path, model_class):
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                # mở cổng
                raw_data = json.load(f)
                # lấy data
                return [model_class.from_dict(item) for item in raw_data]
                # đúc thành cái khuôn
        except FileNotFoundError:
            return [] # raise FileNotFoundError later

if __name__ == "__main__":
    accounts = JsonFactory.read_json("../dataset/accounts.json", Account)
    for account in accounts:
        print(account.username,
              account.role,
              account.password_hash)
