import tkinter as tk
from pathlib import Path
import threading
import time
import psutil
import os
import shutil

username = os.environ.get("USERNAME") or os.environ.get("USER")
y_patterns = ["Yandex.exe", "YandexBrowserSetup.exe"]
o_patterns = ["OperaSetup.exe"]

def kill_logic():
    while block_var.get():
        for proc in psutil.process_iter(["name"]):
            try:
                if "Yandex" in proc.info["name"] or "browser.exe" in proc.info["name"]: proc.kill()
            except: pass
        time.sleep(2)

def cleaner_logic(var, patterns):
    path = Path(f"C:/Users/{username}/Downloads")
    while var.get():
        for p in patterns:
            for f in path.glob(p):
                try: f.unlink()
                except: pass
        time.sleep(5)

root = tk.Tk()
root.title("Guard")
root.geometry("450x600")
root.configure(bg="#020611")

y_var = tk.BooleanVar()
o_var = tk.BooleanVar()
block_var = tk.BooleanVar()

canvas = tk.Canvas(root, width=220, height=220, bg="#020611", highlightthickness=0)
canvas.pack(pady=40)
canvas.create_oval(20, 20, 200, 200, outline="#00d4ff", width=4)
canvas.create_text(110, 110, text="GUARD", fill="white", font=("Impact", 24))

frame = tk.Frame(root, bg="#020611")
frame.pack(pady=10)

def toggle_btn(text, var, cmd=None):
    b = tk.Checkbutton(frame, text=text, variable=var, command=cmd, bg="#0b1222", fg="#8892b0",
                       selectcolor="#020611", activebackground="#0b1222", font=("Arial", 10),
                       indicatoron=False, width=20, pady=8, bd=0)
    b.pack(pady=5)

toggle_btn("Yandex Shield", y_var, lambda: threading.Thread(target=cleaner_logic, args=(y_var, y_patterns), daemon=True).start())
toggle_btn("Opera Shield", o_var, lambda: threading.Thread(target=cleaner_logic, args=(o_var, o_patterns), daemon=True).start())
toggle_btn("Process Blocker", block_var, lambda: threading.Thread(target=kill_logic, daemon=True).start())

tk.Button(root, text="FORCE CLEANUP", bg="#eb4034", fg="white", font=("Arial", 11, "bold"),
          relief="flat", width=25, pady=12, command=lambda: threading.Thread(target=kill_logic, daemon=True).start()).pack(pady=30)

footer = tk.Frame(root, bg="#020611")
footer.pack(side="bottom", fill="x", padx=20, pady=15)
tk.Label(footer, text="System: Protected", bg="#020611", fg="#00ffcc", font=("Arial", 8)).pack(side="left")

root.mainloop()