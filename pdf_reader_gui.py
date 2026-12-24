#!/usr/bin/env python3
"""
Leitor de PDF em Python (GUI)
Requisitos: PyMuPDF, tkinter (já vem no Python)

Uso:
  python pdf_reader_gui.py
"""

import tkinter as tk
from tkinter import filedialog, messagebox
import fitz  # PyMuPDF

class PDFReaderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Leitor de PDF - Python")
        self.root.geometry("800x600")

        self.doc = None
        self.page_index = 0

        # ---- Barra superior ----
        top_frame = tk.Frame(root)
        top_frame.pack(fill=tk.X)

        self.open_btn = tk.Button(top_frame, text="Abrir PDF", command=self.open_pdf)
        self.open_btn.pack(side=tk.LEFT, padx=5, pady=5)

        self.prev_btn = tk.Button(top_frame, text="<< Anterior", command=self.prev_page)
        self.prev_btn.pack(side=tk.LEFT, padx=5)

        self.next_btn = tk.Button(top_frame, text="Próxima >>", command=self.next_page)
        self.next_btn.pack(side=tk.LEFT, padx=5)

        self.page_label = tk.Label(top_frame, text="Página: 0 / 0")
        self.page_label.pack(side=tk.LEFT, padx=10)

        # ---- Área de texto ----
        self.text_area = tk.Text(root, wrap=tk.WORD)
        self.text_area.pack(fill=tk.BOTH, expand=True)

        # ---- Barra de rolagem ----
        scrollbar = tk.Scrollbar(self.text_area)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.text_area.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.text_area.yview)

    def open_pdf(self):
        file_path = filedialog.askopenfilename(
            title="Selecione um PDF",
            filetypes=[("PDF files", "*.pdf")]
        )
        if not file_path:
            return

        try:
            self.doc = fitz.open(file_path)
            self.page_index = 0
            self.show_page()
        except Exception as e:
            messagebox.showerror("Erro", f"Não foi possível abrir o PDF:\n{e}")

    def show_page(self):
        if not self.doc:
            return

        page = self.doc.load_page(self.page_index)
        text = page.get_text()

        self.text_area.delete(1.0, tk.END)
        self.text_area.insert(tk.END, text)

        total = len(self.doc)
        self.page_label.config(text=f"Página: {self.page_index + 1} / {total}")

    def next_page(self):
        if not self.doc:
            return

        if self.page_index < len(self.doc) - 1:
            self.page_index += 1
            self.show_page()

    def prev_page(self):
        if not self.doc:
            return

        if self.page_index > 0:
            self.page_index -= 1
            self.show_page()


if __name__ == "__main__":
    root = tk.Tk()
    app = PDFReaderApp(root)
    root.mainloop()
