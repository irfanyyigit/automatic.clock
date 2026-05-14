#importlar ile özellkleri ekleme
import customtkinter as ctk
import time

# Tema ayarlarını yapılandır
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Ana pencereyi düzenleme satırları
app = ctk.CTk()
app.title("Soft Clock Screensaver")
app.attributes("-fullscreen", True)  # TAM EKRAN

# Başlangıçta şeffaf ekran efekti
app.attributes("-alpha", 0.0)

def exit_fullscreen(event):
    app.destroy()

app.bind("<Escape>", exit_fullscreen) # ESC ile çıkış yapma
# Saat etiketi
font_style = ("DS-Digital", 200)
clock_label = ctk.CTkLabel(app, text="", font=font_style, text_color="white")
clock_label.pack(expand=True)
# Saat güncelle
def update_clock():
    current_time = time.strftime("%H:%M")
    clock_label.configure(text=current_time)
    app.after(1000, update_clock)
#burada yavaşça görünme efekt eklend
def fade_in():
    alpha = 0.0
    while alpha < 1.0:
        alpha += 0.02
        app.attributes("-alpha", alpha)
        app.update()
        time.sleep(0.01)

update_clock()
fade_in()
app.mainloop()
