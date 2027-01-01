LinguaMaster — صدای نیچرال لوکال (Piper)
=======================================

برای اینکه برنامه با صدای زنِ نیچرال و کاملاً آفلاین بخونه،
فقط کافی است install.bat را اجرا کنید — هر دو فایل مدل صدا
خودکار توی همین پوشه‌ی voices دانلود می‌شوند.
لینک‌های زیر فقط برای دانلود دستی‌اند (اگر دانلود خودکار
ناموفق بود، هر دو فایل را بگیرید و توی همین پوشه بگذارید):

پیشنهاد اصلی — طبیعی‌ترین صدای زن آمریکایی، حدود ۶۳ مگابایت:
  en_US-hfc_female-medium.onnx
  https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/hfc_female/medium/en_US-hfc_female-medium.onnx
  en_US-hfc_female-medium.onnx.json
  https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/hfc_female/medium/en_US-hfc_female-medium.onnx.json

گزینه‌ی جایگزین — حدود ۶۳ مگابایت:
  en_US-amy-medium.onnx
  https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/amy/medium/en_US-amy-medium.onnx
  en_US-amy-medium.onnx.json
  https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/amy/medium/en_US-amy-medium.onnx.json

بعد از گذاشتن فایل‌ها در این پوشه، برنامه خودش به‌صورت خودکار
از بهترین صدای موجود استفاده می‌کند — کاملاً آفلاین، بدون اینترنت.

مسیر جایگزین: %LOCALAPPDATA%\LinguaMaster\voices

صدای اختیاری KittenTTS (کوچک‌ترین موتور متن‌به‌گفتار لوکال، ستاره‌دارترین در گیت‌هاب):
  پوشه‌ی voices\kitten — فایل‌های kitten_tts_nano_v0_1.onnx و voices.npz
  https://huggingface.co/KittenML/kitten-tts-nano-0.1/resolve/main/kitten_tts_nano_v0_1.onnx
  https://huggingface.co/KittenML/kitten-tts-nano-0.1/resolve/main/voices.npz
(اختیاری است و install.bat دیگر آن را دانلود نمی‌کند؛ فقط اگر از قبل روی کامپیوترتان باشد استفاده می‌شود. صدای پیش‌فرض همان Piper بالاست.)

ذخیره‌ی دائمی مدل‌ها (بدون دانلود تکراری):
  install.bat مدل‌های دانلودشده را در پوشه‌ی ثابت
  %LOCALAPPDATA%\LinguaMaster\voices هم نگه می‌دارد.
  اگر برنامه را در پوشه‌ی دیگری نصب کنید، همان مدل‌های ذخیره‌شده
  دوباره استفاده می‌شوند و دانلود تکرار نمی‌شود.
  (برنامه هم خودش همین پوشه را می‌گردد و مدل را همان‌جا پیدا می‌کند.)
  برنامه همچنین مدل دانلودشده‌ی قبلی را در پوشه‌های دانلود/دسکتاپ/اسناد
  (با هر نامی، از جمله داخل OneDrive) پیدا می‌کند و از همان استفاده
  می‌کند — دوباره دانلود نمی‌شود و صدا رباتیک نمی‌شود.
