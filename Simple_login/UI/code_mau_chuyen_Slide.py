from pathlib import Path
from Simple_login.UI.chuyen_slide import BannerSlider  # Import từ file vừa tạo

# Bên trong hàm __init__(self) của LoginWindow:
BASE_DIR = Path(__file__).resolve().parent
IMG_DIR = BASE_DIR / "img"

ds_slide = [
    str(IMG_DIR / "bg_slide_1.jpg"),
    str(IMG_DIR / "bg_slide_2.jpg"),
    str(IMG_DIR / "bg_slide_3.jpg"),
]

# BẮT BUỘC gắn self. vào biến slider
self.slider = BannerSlider(self.lblBannerBg, ds_slide, 5000)