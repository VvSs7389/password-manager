import tkinter as tk
from tkinter import simpledialog, messagebox, ttk
from auth import verify_master_password
from storage import load_storage, save_storage

class LoginWindow(tk.Tk):
    def __init__(self, on_success):
        super().__init__()
        self.title("Вход")
        self.geometry("300x150")
        self.on_success = on_success

        tk.Label(self, text="Введите мастер-пароль:").pack(pady=10)
        self.password_entry = tk.Entry(self, show="*")
        self.password_entry.pack()
        tk.Button(self, text="Войти", command=self.check_password).pack(pady=10)

    def check_password(self):
        password = self.password_entry.get()
        if verify_master_password(password):
            self.destroy()
            self.on_success(password)
        else:
            messagebox.showerror("Ошибка", "Неверный пароль")

class MainWindow(tk.Tk):
    def __init__(self, key):
        super().__init__()
        self.title("Менеджер паролей")
        self.geometry("600x400")
        self.key = key
        self.data = load_storage(key)
        self.create_widgets()

    def create_widgets(self):
        self.tree = ttk.Treeview(self, columns=("title", "username", "password"), show="headings")
        self.tree.heading("title", text="Сервис")
        self.tree.heading("username", text="Логин")
        self.tree.heading("password", text="Пароль")
        self.tree.pack(fill="both", expand=True)

        self.refresh_tree()

        frame = tk.Frame(self)
        frame.pack(pady=10)
        tk.Button(frame, text="Добавить", command=self.add_entry).pack(side="left", padx=5)
        tk.Button(frame, text="Удалить", command=self.delete_entry).pack(side="left", padx=5)

    def refresh_tree(self):
        self.tree.delete(*self.tree.get_children())
        for entry in self.data["entries"]:
            self.tree.insert("", "end", values=(entry["title"], entry["username"], entry["password"]))

    def add_entry(self):
        title = simpledialog.askstring("Сервис", "Введите название сервиса:")
        username = simpledialog.askstring("Логин", "Введите логин:")
        password = simpledialog.askstring("Пароль", "Введите пароль:")
        if title and username and password:
            self.data["entries"].append({
                "title": title,
                "username": username,
                "password": password
            })
            self.refresh_tree()
            save_storage(self.data, self.key)

    def delete_entry(self):
        selected = self.tree.selection()
        if not selected:
            return
        index = self.tree.index(selected[0])
        del self.data["entries"][index]
        self.refresh_tree()
        save_storage(self.data, self.key)
