import os
from auth import initialize_master_password, load_auth_data
from ui import LoginWindow, MainWindow


def start_app(master_password: str):
    from auth import hash_password, load_auth_data
    _, salt = load_auth_data()
    key = hash_password(master_password, salt)
    app = MainWindow(key)
    app.mainloop()


def main():
    if not os.path.exists("auth.hash"):
        import tkinter as tk
        from tkinter import simpledialog, messagebox

        root = tk.Tk()
        root.withdraw()
        password = simpledialog.askstring("Создание мастер-пароля", "Придумайте мастер-пароль:", show="*")
        confirm = simpledialog.askstring("Подтверждение", "Повторите пароль:", show="*")

        if not password or password != confirm:
            messagebox.showerror("Ошибка", "Пароли не совпадают или пустые.")
            return

        initialize_master_password(password)
        messagebox.showinfo("Успешно", "Пароль сохранён. Теперь можно войти.")

    login = LoginWindow(on_success=start_app)
    login.mainloop()



if __name__ == "__main__":
    main()
