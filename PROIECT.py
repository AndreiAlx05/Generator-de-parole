import tkinter as tk
from tkinter import messagebox
import random
import string


def genereaza_parola():
    try:
        lungime = int(entry_lungime.get())
    except ValueError:
        messagebox.showerror("Eroare", "Lungimea trebuie să fie un număr!")
        return

    caractere = ""

    if var_mari.get():
        caractere += string.ascii_uppercase
    if var_mici.get():
        caractere += string.ascii_lowercase
    if var_cifre.get():
        caractere += string.digits
    if var_simboluri.get():
        caractere += string.punctuation

    if not caractere:
        messagebox.showerror(
            "Eroare",
            "Selectați cel puțin un tip de caracter!"
        )
        return

    parola = ''.join(random.choice(caractere) for _ in range(lungime))
    entry_parola.delete(0, tk.END)
    entry_parola.insert(0, parola)


# ======================
# INTERFAȚA GRAFICĂ
# ======================
root = tk.Tk()
root.title("Generator de parole")
root.geometry("350x300")
root.resizable(False, False)

tk.Label(root, text="Lungime parolă:").pack(pady=5)
entry_lungime = tk.Entry(root)
entry_lungime.pack()

var_mari = tk.BooleanVar(value=True)
var_mici = tk.BooleanVar(value=True)
var_cifre = tk.BooleanVar(value=True)
var_simboluri = tk.BooleanVar(value=False)

tk.Checkbutton(root, text="Litere mari", variable=var_mari).pack(anchor="w", padx=20)
tk.Checkbutton(root, text="Litere mici", variable=var_mici).pack(anchor="w", padx=20)
tk.Checkbutton(root, text="Cifre", variable=var_cifre).pack(anchor="w", padx=20)
tk.Checkbutton(root, text="Simboluri", variable=var_simboluri).pack(anchor="w", padx=20)

tk.Button(
    root,
    text="Generează parola",
    command=genereaza_parola
).pack(pady=10)

tk.Label(root, text="Parola generată:").pack()
entry_parola = tk.Entry(root, width=35)
entry_parola.pack(pady=5)

root.mainloop()