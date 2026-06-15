import asyncio
import edge_tts
import customtkinter as ctk
import os
from threading import Thread

# إعداد المظهر العام
ctk.set_appearance_mode("dark") 

class AI_Text_To_Speech(ctk.CTk):
    def __init__(self):
        super().__init__()

        # إعدادات النافذة
        self.title("AI Speech Hub v4.0 - Text to Voice")
        self.geometry("630x550")
        self.configure(fg_color="#0f0f0f") # خلفية سوداء ملكية

        # الألوان الفخمة
        self.purple_neon = "#8A2BE2"
        self.yellow_neon = "#FFD700"

        # العنوان الرئيسي
        self.label = ctk.CTkLabel(self, text="نظام الذكاء الاصطناعي الصوتي", 
                                  font=("Segoe UI", 28, "bold"), 
                                  text_color=self.yellow_neon)
        self.label.pack(pady=40)

        # مربع النص
        self.textbox = ctk.CTkTextbox(self, width=520, height=200, 
                                      corner_radius=25, 
                                      border_width=3, 
                                      border_color=self.purple_neon,
                                      fg_color="#1e1e1e",
                                      font=("Arial", 18),
                                      text_color="white")
        self.textbox.pack(pady=10)

        # زر النطق (فقط)
        self.btn_tts = ctk.CTkButton(self, text="نطق النص بجودة فائقة", 
                                     command=self.start_tts, 
                                     height=60, width=300,
                                     corner_radius=30,
                                     fg_color=self.purple_neon, 
                                     hover_color="#5e199e", 
                                     font=("Arial", 18, "bold"))
        self.btn_tts.pack(pady=30)

        # شريط الحالة
        self.status_label = ctk.CTkLabel(self, text="● جاهز لتحويل النص إلى صوت", 
                                         text_color="#00FF00", 
                                         font=("Arial", 14))
        self.status_label.pack(side="bottom", pady=30)

    async def speak(self, text):
        try:
            output = "speech_output.mp3"
            # تم تغيير الصوت هنا إلى Hamed (صوت رجالي فخم)
            communicate = edge_tts.Communicate(text, "ar-SA-HamedNeural")
            await communicate.save(output)
            
            # تشغيل الصوت عبر نظام الويندوز مباشرة
            os.system(f"start {output}")
            self.status_label.configure(text="● تم النطق بنجاح (صوت رجالي)", text_color="#00FF00")
        except Exception as e:
            self.status_label.configure(text="! تأكد من اتصال الإنترنت", text_color="red")

    def start_tts(self):
        text = self.textbox.get("1.0", "end-1c")
        if text.strip():
            self.status_label.configure(text="● جاري توليد الصوت الذكي...", text_color=self.yellow_neon)
            Thread(target=lambda: asyncio.run(self.speak(text))).start()
        else:
            self.status_label.configure(text="! الرجاء كتابة نص أولاً", text_color="orange")

if __name__ == "__main__":
    app = AI_Text_To_Speech()
    app.mainloop()