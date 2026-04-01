#!/usr/bin/env python3

import tkinter as tk
from tkinter import filedialog, messagebox
import os

def select_files():
    files = filedialog.askopenfilenames(
        title="Seleziona i file CSV",
        filetypes=[("CSV files", "*.csv")]
    )
    if files:
        file_list.delete(0, tk.END)
        for f in files:
            file_list.insert(tk.END, f)

def merge_files():
    files = file_list.get(0, tk.END)
    
    if not files:
        messagebox.showerror("Errore", "Nessun file selezionato")
        return

    output_file = filedialog.asksaveasfilename(
        defaultextension=".csv",
        filetypes=[("CSV files", "*.csv")],
        title="Salva file unito come"
    )

    if not output_file:
        return

    try:
        with open(output_file, 'w', encoding='utf-8') as outfile:
            for i, file in enumerate(files):
                if not os.path.exists(file):
                    continue

                with open(file, 'r', encoding='utf-8') as infile:
                    lines = infile.readlines()
                    if not lines:
                        continue

                    if i == 0:
                        outfile.writelines(lines)
                    else:
                        outfile.writelines(lines[1:])  # salta header

        messagebox.showinfo("Successo", f"File salvato:\n{output_file}")

    except Exception as e:
        messagebox.showerror("Errore", str(e))


# GUI
root = tk.Tk()
root.title("Unisci CSV")
root.geometry("600x400")

frame = tk.Frame(root)
frame.pack(pady=10)

btn_select = tk.Button(frame, text="Seleziona file CSV", command=select_files)
btn_select.pack()

file_list = tk.Listbox(root, width=80, height=15)
file_list.pack(pady=10)

btn_merge = tk.Button(root, text="Unisci e salva", command=merge_files)
btn_merge.pack(pady=10)

root.mainloop()