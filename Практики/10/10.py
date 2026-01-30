import tkinter as tk
from tkinter import ttk, messagebox, filedialog


def run_app():
    app = tk.Tk()
    app.title("Бойков Кирилл Валерьевич")
    app.geometry("620x420")

    tabs = ttk.Notebook(app)
    tabs.pack(fill="both", expand=True, padx=10, pady=10)

    tab_calc = ttk.Frame(tabs)
    tab_opts = ttk.Frame(tabs)
    tab_text = ttk.Frame(tabs)

    tabs.add(tab_calc, text="Калькулятор")
    tabs.add(tab_opts, text="Чекбоксы")
    tabs.add(tab_text, text="Текст")

    calc_frame = ttk.Frame(tab_calc)
    calc_frame.pack(pady=25)

    ttk.Label(calc_frame, text="Число A:").grid(row=0, column=0, sticky="e", padx=8, pady=6)
    entry_a = ttk.Entry(calc_frame, width=18)
    entry_a.grid(row=0, column=1, padx=8, pady=6)

    ttk.Label(calc_frame, text="Операция:").grid(row=1, column=0, sticky="e", padx=8, pady=6)
    operation = tk.StringVar(value="+")
    combo = ttk.Combobox(calc_frame, textvariable=operation, values=["+", "-", "*", "/"], width=6, state="readonly")
    combo.grid(row=1, column=1, sticky="w", padx=8, pady=6)

    ttk.Label(calc_frame, text="Число B:").grid(row=2, column=0, sticky="e", padx=8, pady=6)
    entry_b = ttk.Entry(calc_frame, width=18)
    entry_b.grid(row=2, column=1, padx=8, pady=6)

    def do_calc():
        try:
            a = float(entry_a.get().strip())
            b = float(entry_b.get().strip())
        except ValueError:
            messagebox.showerror("Ошибка", "Введите корректные числа")
            return

        op = operation.get()
        if op == "+":
            res = a + b
        elif op == "-":
            res = a - b
        elif op == "*":
            res = a * b
        else:
            if b == 0:
                messagebox.showerror("Ошибка", "Деление на ноль запрещено")
                return
            res = a / b

        messagebox.showinfo("Результат", f"{a} {op} {b} = {res}")

    ttk.Button(tab_calc, text="Посчитать", command=do_calc).pack(pady=10)

    ttk.Label(tab_opts, text="Выберите варианты:").pack(pady=18)

    v_first = tk.BooleanVar(value=False)
    v_second = tk.BooleanVar(value=False)
    v_third = tk.BooleanVar(value=False)

    ttk.Checkbutton(tab_opts, text="Первый", variable=v_first).pack(pady=4)
    ttk.Checkbutton(tab_opts, text="Второй", variable=v_second).pack(pady=4)
    ttk.Checkbutton(tab_opts, text="Третий", variable=v_third).pack(pady=4)

    def show_checked():
        picked = []
        if v_first.get():
            picked.append("первый")
        if v_second.get():
            picked.append("второй")
        if v_third.get():
            picked.append("третий")

        if picked:
            messagebox.showinfo("Выбор", "Вы выбрали: " + ", ".join(picked))
        else:
            messagebox.showinfo("Выбор", "Ничего не выбрано")

    ttk.Button(tab_opts, text="Показать выбор", command=show_checked).pack(pady=16)

    text_box = tk.Text(tab_text, height=16, width=60)
    text_box.pack(padx=10, pady=10, fill="both", expand=True)

    def open_file():
        path = filedialog.askopenfilename(
            title="Открыть файл",
            filetypes=[("Текстовые файлы", "*.txt"), ("Все файлы", "*.*")]
        )
        if not path:
            return
        try:
            with open(path, "r", encoding="utf-8") as f:
                content = f.read()
            text_box.delete("1.0", tk.END)
            text_box.insert("1.0", content)
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось открыть файл:\n{e}")

    def save_file():
        path = filedialog.asksaveasfilename(
            title="Сохранить файл",
            defaultextension=".txt",
            filetypes=[("Текстовые файлы", "*.txt"), ("Все файлы", "*.*")]
        )
        if not path:
            return
        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write(text_box.get("1.0", tk.END))
            messagebox.showinfo("Готово", "Файл сохранён")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось сохранить файл:\n{e}")

    def clear_text():
        text_box.delete("1.0", tk.END)

    menu = tk.Menu(app)
    menu_file = tk.Menu(menu, tearoff=0)
    menu_file.add_command(label="Открыть...", command=open_file)
    menu_file.add_command(label="Сохранить как...", command=save_file)
    menu.add_cascade(label="Файл", menu=menu_file)
    app.config(menu=menu)

    btns = ttk.Frame(tab_text)
    btns.pack(pady=6)
    ttk.Button(btns, text="Очистить", command=clear_text).pack(side="left", padx=6)
    ttk.Button(btns, text="Сохранить", command=save_file).pack(side="left", padx=6)

    app.mainloop()


if __name__ == "__main__":
    run_app()
