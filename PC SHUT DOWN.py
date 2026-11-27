import platform
import subprocess
import tkinter as tk
from tkinter import messagebox

def schedule_shutdown():
    system = platform.system()
    if system == "Windows":
        command = ["shutdown", "/s", "/t", "300"]
    elif system in ("Linux", "Darwin"):
        command = ["sudo", "shutdown", "-h", "+5"]
    else:
        messagebox.showerror("Unsupported system", f"Unsupported operating system: {system}")
        return

    try:
        subprocess.run(command, check=True)
        messagebox.showinfo("Shutdown scheduled", "The PC will shut down in 5 minutes.")
    except (OSError, subprocess.CalledProcessError) as error:
        messagebox.showerror("Could not schedule shutdown", str(error))


root = tk.Tk()
root.title("Schedule shutdown")
root.geometry("300x120")
tk.Label(root, text="Click to shut down this PC in 5 minutes.").pack(pady=15)
tk.Button(root, text="Schedule shutdown", command=schedule_shutdown).pack()
root.mainloop()