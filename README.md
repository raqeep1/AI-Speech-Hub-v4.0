# AI Speech Hub v4.0

This is a python project to convert the text in arabic to voice by using `edge_tts` and `customtkinter`.

هذا مشروع بايثون بسيط لتحويل النص العربي إلى صوت باستخدام `edge_tts` وواجهة `customtkinter`.

## المتطلبات

- Python 3.10+ (أو أحدث)
- Windows
- اتصال بالإنترنت

## التشغيل

1. افتح PowerShell في مجلد المشروع:
   ```powershell
   cd "project folder"
   ```
2. أنشئ وافعّل بيئة افتراضية:
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate
   ```
3. ثبّت المتطلبات:
   ```powershell
   pip install --upgrade pip
   pip install -r requirements.txt
   ```
4. شغّل المشروع:
   ```powershell
   python project.py
   ```

## الاستخدام

- اكتب النص في المربع
- اضغط على `🔊 نطق النص بجودة فائقة`
- سيُنشأ ملف `speech_output.mp3` ويُشغّل تلقائيًا

## ملاحظات

- يحتاج المشروع إلى اتصال بالإنترنت لكي يعمل `edge_tts`.
- يُفضّل تشغيله على نظام Windows لأن التطبيق يستخدم أمر `start` لتشغيل الصوت.
