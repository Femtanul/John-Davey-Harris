import tkinter as tk
import os

def open_all_apps():
    # Открывает все приложения
    for app_path in apps.values():
        try:
            os.startfile(app_path)
        except FileNotFoundError:
            print(f"Приложение по пути '{app_path}' не найдено.")

def startapp():
    app_window = tk.Toplevel()
    app_window.title("Apps")

    # Кнопка для открытия всех приложений
    tk.Button(app_window, text="Открыть все приложения", command=open_all_apps).pack(pady=5)

    for app_name, app_path in apps.items():
        try:
            tk.Button(app_window, text=app_name, command=lambda path=app_path: os.startfile(path)).pack(pady=5)
        except FileNotFoundError:
            tk.Label(app_window, text=f"Приложение '{app_name}' не найдено.", fg="red").pack(pady=5)

# Словарь, связывающий имя приложения с его путем
apps = {
    "AyuGram": r"C:/Users/kisar/Desktop/AyuGram.exe",
    "Chrome": r"C:\Users\kisar\AppData\Local\Google\Chrome\Application/Chrome.exe",
    "Filezila": r"C:\Program Files\FileZilla FTP Client/Filezilla.exe",
    "Termius": r"C:\Users\kisar\AppData\Local\Programs\Termius/Termius.exe"    # Путь к Chrome, если вы открываете YouTube через браузер.
    # Добавьте сюда другие ваши приложения, указав корректный путь.
}
