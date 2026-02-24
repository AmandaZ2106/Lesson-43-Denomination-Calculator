import tkinter as tk

def check_strength():
    password = password_entry.get()
    length = len(password)
    
    if length == 0:
        result_lbl.config(text="Please enter a password", fg="black")
    elif length < 6:
        result_lbl.config(text="Strength: Weak (Too short)", fg="red")
    elif 6 <= length <= 10:
        result_lbl.config(text="Strength: Medium", fg="orange")
    else:
        result_lbl.config(text="Strength: Strong", fg="green")

root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("400x250")
root.config(bg="#f0f0f0")

header = tk.Label(root, text="Password Strength Checker", font=("Arial", 14, "bold"), bg="#f0f0f0")
header.pack(pady=10)

instr_lbl = tk.Label(root, text="Enter your password:", bg="#f0f0f0")
instr_lbl.pack(pady=5)

password_entry = tk.Entry(root, show="*", width=30)
password_entry.pack(pady=5)

check_btn = tk.Button(root, text="Check Strength", command=check_strength, bg="#1BE25D", fg="white", font=("Arial", 10, "bold"))
check_btn.pack(pady=15)

result_lbl = tk.Label(root, text="", font=("Arial", 12, "bold"), bg="#f0f0f0")
result_lbl.pack(pady=10)

root.mainloop()
