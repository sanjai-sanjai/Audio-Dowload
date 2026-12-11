import os
import subprocess
import sys
import threading
import tkinter as tk
from tkinter import messagebox

DOWNLOADS = os.path.join(os.path.expanduser("~"), "Downloads")


def download():
    url = entry.get().strip()
    if not url:
        messagebox.showwarning("Missing URL", "Paste an Instagram link first.")
        return
    btn.config(state="disabled")
    status.set("Downloading...")

    def work():
        cmd = [
            sys.executable, "-m", "yt_dlp",
            "-x", "--audio-format", "mp3", "--audio-quality", "0",
            "-o", os.path.join(DOWNLOADS, "%(title).80s [%(id)s].%(ext)s"),
            url,
        ]
        r = subprocess.run(cmd, capture_output=True, text=True,
                           creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        ok = r.returncode == 0
        errs = [l for l in r.stderr.splitlines() if l.startswith("ERROR")] or ["unknown error"]
        msg = "Done! Saved to Downloads." if ok else "Failed: " + errs[-1][:200]
        root.after(0, finish, msg)

    threading.Thread(target=work, daemon=True).start()


def finish(msg):
    status.set(msg)
    btn.config(state="normal")
    if msg.startswith("Done"):
        entry.delete(0, tk.END)


root = tk.Tk()
root.title("Instagram Audio Downloader")
root.geometry("480x150")
root.resizable(False, False)

tk.Label(root, text="Instagram link:").pack(pady=(12, 2))
entry = tk.Entry(root, width=60)
entry.pack()
entry.focus()
btn = tk.Button(root, text="Download MP3", width=18, command=download)
btn.pack(pady=8)
status = tk.StringVar(value="Paste a link and click Download.")
tk.Label(root, textvariable=status, wraplength=450).pack()
root.bind("<Return>", lambda e: download())

root.mainloop()
