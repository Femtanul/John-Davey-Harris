import os
import subprocess
import tkinter as tk
import psutil
import GPUtil
from tkinter import messagebox
import platform

def create_menu():
    app_window = tk.Toplevel()
    app_window.title("Меню")

    # Кнопка для выключения компьютера
    shutdown_button = tk.Button(app_window, text="Выключить компьютер", command=shutdown)
    shutdown_button.pack(pady=10)

    # Кнопка для перехода в спящий режим
    sleep_button = tk.Button(app_window, text="Спящий режим", command=sleep)
    sleep_button.pack(pady=10)

    #Кнопка для знания системы
    sistem_buttom = tk.Button(app_window, text=("Система"), command=sistem_menu)
    sistem_buttom.pack(pady=10)
def shutdown():
    try:
        subprocess.call(["shutdown", "/s", "/t", "0"])
    except Exception as e:
        print(f"Ошибка при выключении компьютера: {e}")

def sleep():
    try:
        subprocess.run(["rundll32.exe", "powrprof.dll,SetSuspendState", "Sleep"])
    except Exception as e:
        print(f"Ошибка при переходе в спящий режим: {e}")


def sistem_menu():
    app_window = tk.Toplevel()
    app_window.title("Система")

    # Get system info and display it in the new window
    info_text = get_system_info()
    info_label = tk.Label(app_window, text=info_text, justify="left", padx=10, pady=10)
    info_label.pack(pady=20)

def get_system_info():
    try:
        # Общая и используемая память
        memory = psutil.virtual_memory()
        total_memory = memory.total / (1024 ** 3)  # в ГБ
        used_memory = memory.used / (1024 ** 3)    # в ГБ

        # Нагрузка процессора и его температура
        cpu_load = psutil.cpu_percent(interval=1)
        try:
            cpu_temp = psutil.sensors_temperatures()['coretemp'][0].current
        except Exception:
            cpu_temp = "Температура недоступна"

        # Название комплектующих
        cpu_name = platform.processor()
        gpu_name = GPUtil.getGPUs()[0].name if GPUtil.getGPUs() else "Нет видеокарт"
        motherboard_name = "Неизвестно"  # Информация о материнской плате сложнее получить

        # Операционная система
        system_info = platform.system() + " " + platform.release()

        # Жесткий диск
        disk_usage = psutil.disk_usage('/')
        total_disk = disk_usage.total / (1024 ** 3)  # в ГБ
        used_disk = disk_usage.used / (1024 ** 3)    # в ГБ
        free_disk = disk_usage.free / (1024 ** 3)    # в ГБ

        # Формирование строки с информацией
        info_text = (
            f"Общая оперативная память: {total_memory:.2f} ГБ\n"
            f"Используемая оперативная память: {used_memory:.2f} ГБ\n"
            f"Нагрузка процессора: {cpu_load}%\n"
            f"Температура процессора: {cpu_temp}\n"
            f"Процессор: {cpu_name}\n"
            f"Видеокарта: {gpu_name}\n"
            f"Материнская плата: {motherboard_name}\n"
            f"Операционная система: {system_info}\n"
            f"Общий объем жесткого диска: {total_disk:.2f} ГБ\n"
            f"Используемый объем жесткого диска: {used_disk:.2f} ГБ\n"
            f"Свободный объем жесткого диска: {free_disk:.2f} ГБ"
        )
        
        return info_text

    except Exception as e:
        return str(e)


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Главное окно")

    # Кнопка для открытия меню
    menu_button = tk.Button(root, text="УПк", command=create_menu)
    menu_button.pack(pady=20)

    root.mainloop()
    
#отключение и сон
