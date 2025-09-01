import os
from PIL import Image

# Kaynak klasör (resimlerin olduğu yer)
input_folder = "input_images"

# Çıktı klasörü (yeni boyutlandırılmış resimler)
output_folder = "upscaled_images"
os.makedirs(output_folder, exist_ok=True)

# Klasördeki tüm dosyaları dön
for filename in os.listdir(input_folder):
    if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')):
        # Dosyanın tam yolunu al
        input_path = os.path.join(input_folder, filename)
        output_path = os.path.join(output_folder, filename)

        # Resmi aç
        img = Image.open(input_path)

        # Eski boyutları al
        width, height = img.size

        # Yeni boyutları hesapla (2 katı)
        new_size = (width * 3, height * 3)

        # Yüksek kaliteyle yeniden boyutlandır
        upscaled_img = img.resize(new_size, Image.LANCZOS)

        # Yeni resmi kaydet
        upscaled_img.save(output_path)

        print(f"{filename} -> {new_size} boyutuna kaydedildi.")

print("Tüm resimler başarıyla 2 kat büyütüldü!")
