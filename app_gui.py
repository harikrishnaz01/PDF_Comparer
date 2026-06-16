import os
import tkinter as tk
from  tkinter import filedialog, messagebox
import pdf_logic

My_Window = tk.Tk()
My_Window.title("Compare Two PDFs")
My_Window.geometry("350x300")

file1 = ""
file2 = ""

def select_file1():
    global file1
    file1 = filedialog.askopenfilename(filetypes=[("PDF files", "*.pdf")])
    if file1:
        lbl_file1.config(text=os.path.basename(file1), fg="green")

def select_file2():
    global file2
    file2 = filedialog.askopenfilename(filetypes=[("PDF files", "*.pdf")])
    if file2:
        lbl_file2.config(text=os.path.basename(file2), fg="green")

def compare_files_with_bytes():
    if not file1 or not file2:
        messagebox.showwarning("Error", "Please select both PDF files.")
        return
    result = pdf_logic.compare_with_bytes(file1, file2)
    if result:
        messagebox.showinfo("Result", "The PDF files are identical.")
    else:
        messagebox.showinfo("Result", "The PDF files are different.")

def compare_files_with_text():
    if not file1 or not file2:
        messagebox.showwarning("Error", "Please select both PDF files.")
        return
    result = pdf_logic.compare_with_text(file1, file2)
    if result == "match":
        messagebox.showinfo("Result", "The PDF files are identical.")
    elif result == "page_mismatch":
        messagebox.showinfo("Result", "The PDF files have different pages.")
    elif result == "content_mismatch":
        messagebox.showinfo("Result", "The PDF files have different content.")
    
def compare_files_with_hash():
    if not file1 or not file2:
        messagebox.showwarning("Error", "Please select both PDF files.")
        return
    result = pdf_logic.compare_with_hash(file1, file2)
    if result == "match":
        messagebox.showinfo("Result", "The PDF files are identical.")
    elif result == "content_mismatch":
        messagebox.showinfo("Result", "The PDF files are different.")

button1=tk.Button(My_Window, text="Select PDF1", command=lambda: select_file1())
lbl_file1=tk.Label(My_Window, text="No file selected", fg="red")

button2=tk.Button(My_Window, text="Select PDF2", command=lambda: select_file2())
lbl_file2=tk.Label(My_Window, text="No file selected", fg="red")

btn_compare_bytes=tk.Button(My_Window, text="Compare with Bytes", command=lambda: compare_files_with_bytes())
btn_compare_text=tk.Button(My_Window, text="Compare with Text", command=lambda: compare_files_with_text())
btn_compare_hash=tk.Button(My_Window, text="Compare with Hash", command=lambda: compare_files_with_hash())

button1.pack(pady=10, padx=2)
button2.pack(pady=5, padx=2)
btn_compare_bytes.pack(pady=3, padx=40)
btn_compare_text.pack(pady=3, padx=40) 
btn_compare_hash.pack(pady=3, padx=40)
lbl_file1.pack(pady=0, padx=5)
lbl_file2.pack(pady=0, padx=10)

My_Window.mainloop()
