import tkinter as tk
import random
import string
def check_strength(password):
    length = len(password)
    has_digit = any(char.isdigit() for char in password)
    has_symbol = any(not char.isalnum() for char in password)

    if length < 8:
        return "Weak"
    elif length >= 8 and has_digit and has_symbol:
        return "Strong"
    else:
        return "Medium" 

# ---------------- PASSWORD GENERATOR ----------------
def generate_password():
    length = int(entry_length.get())
    use_numbers = var_numbers.get()
    use_symbols = var_symbols.get()

    chars = string.ascii_letters

    if use_numbers:
        chars += string.digits
    if use_symbols:
        chars += string.punctuation

    password = ''.join(random.choice(chars) for _ in range(length))

    strength = check_strength(password)

    result_var.set(f"{password} ({strength})")

    # SAVE TO FILE
    with open("passwords.txt", "a") as f:
        f.write(f"{password} -> {strength}\n")
# ---------------- GUI WINDOW ----------------
window = tk.Tk()
window.title("Password Generator")
window.geometry("350x250")


# Length input
tk.Label(window, text="Password Length").pack()
entry_length = tk.Entry(window)
entry_length.pack()


# Checkboxes
var_numbers = tk.BooleanVar()
var_symbols = tk.BooleanVar()

tk.Checkbutton(window, text="Include Numbers", variable=var_numbers).pack()
tk.Checkbutton(window, text="Include Symbols", variable=var_symbols).pack()


# Button
tk.Button(window, text="Generate Password", command=generate_password).pack(pady=10)


# Result display
result_var = tk.StringVar()
tk.Entry(window, textvariable=result_var, width=30).pack()


# Run app
window.mainloop()