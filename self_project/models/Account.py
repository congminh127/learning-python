import hashlib

'''Class Account'''
"""và đương nhiên là không kế thừa gì cả(HAS - A) """


class Account:
    def __init__(self, username, password_hash, role="student"):
        self.username = username
        self.password_hash = password_hash
        self.role = role

    @staticmethod  # hiểu nôm na @staticmethoud là một hàm độc lập xử lí một biến độc lập không liên quan tới class
    # thường chỉ để phụ trợ cho cls
    def hash_password(raw_password):
        return hashlib.sha256(raw_password.encode("utf - 8")).hexdigest()

    # dùm để băm nhỏ cái password ra những kí tu không đọc được (à thì phần này mở rộng)
    # to dict và from dict để gửi/lấy dữ liệu từ JSON, nếu không có hai hàm này những dữ liệu chỉ lưu trên RAM và tắt app = mất
    def to_dict(self):
        return {
            "username": self.username,
            "password_hash": self.password_hash,
            "role": self.role
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data["username"], data["password_hash"], data.get("role", "student"))
