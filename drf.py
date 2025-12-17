import tkinter as tk
from tkinter import filedialog, scrolledtext

# Словарь для выбранных файлов
selected_files = {
    "Внешность": None,
    "Характер": None,
    "История": None
}

def select_file(section):
    path = filedialog.askopenfilename(title=f"Выберите файл для {section}", filetypes=[("Text files", "*.txt")])
    if path:
        selected_files[section] = path
        labels[section]["text"] = f"Выбран: {path.split('/')[-1]}"

def show_character():
    text_area.delete(1.0, tk.END)
    text_area.insert(tk.END, "=== Итоговый персонаж ===\n\n")
    for section, path in selected_files.items():
        text_area.insert(tk.END, f"--- {section} ---\n")
        if path:
            try:
                with open(path, "r", encoding="utf-8") as f:
                    content = f.read()
                    if not content.strip():
                        text_area.insert(tk.END, "[Файл пустой]\n\n")
                    else:
                        text_area.insert(tk.END, content + "\n\n")
            except Exception as e:
                text_area.insert(tk.END, f"[Ошибка при чтении файла: {e}]\n\n")
        else:
            text_area.insert(tk.END, "[Файл не выбран]\n\n")

# GUI
root = tk.Tk()
root.title("Создание итогового персонажа")
root.geometry("800x600")

frame = tk.Frame(root)
frame.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)

labels = {}
for section in ["Внешность", "Характер", "История"]:
    tk.Button(frame, text=f"Выбрать {section}", width=20, command=lambda s=section: select_file(s)).pack(pady=5)
    lbl = tk.Label(frame, text="Файл не выбран", wraplength=180)
    lbl.pack(pady=2)
    labels[section] = lbl

tk.Button(frame, text="Показать итогового персонажа", width=25, command=show_character).pack(pady=20)

text_area = scrolledtext.ScrolledText(root, wrap=tk.WORD)
text_area.pack(side=tk.RIGHT, expand=True, fill=tk.BOTH, padx=10, pady=10)

root.mainloop()
