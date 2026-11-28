from Commands import com_end
from Commands import com_start
from Commands import com_windowsrecovery
import speech_recognition as sr
import tkinter as tk
import os
import pyaudio
import threading
import time
import webbrowser
import subprocess

def on_exit():
    root.destroy()

def start_app():
    com_start.startapp()

def create_menu():
    com_end.create_menu()

def win_menu():
    com_windowsrecovery.win_menu()



# Создание основного окна приложения
root = tk.Tk()
root.title("John Davey Harris")

# Кнопка для выхода
button_exit = tk.Button(root, text="Выход", command=on_exit)
button_exit.pack(pady=10)

# Кнопка для создания меню
button_create_menu = tk.Button(root, text="УПК", command=create_menu)
button_create_menu.pack(pady=10)

# Кнопка для включения необходимого
button_startapp = tk.Button(root, text="Включить необходимое", command=start_app)
button_startapp.pack(pady=10)

# Кнопка для Windows Recovery
button_win_menu = tk.Button(root, text="Windows Recovery", command=win_menu)
button_win_menu.pack(pady=10)







r = sr.Recognizer()
r.energy_threshold = 400  # Уменьшаем порог энергии для распознавания тихой речи

microphone_on = False
listening_thread = None

def toggle_microphone():
    global microphone_on
    microphone_on = not microphone_on
    if microphone_on:
        microphone_button.config(text="Микрофон Вкл", relief="sunken")
        listen_in_background()
    else:
        microphone_button.config(text="Микрофон Выкл", relief="raised")
        stop_listening()

def listen_in_background():
    global listening_thread
    listening_thread = threading.Thread(target=listen_for_wake_word)
    listening_thread.daemon = True
    listening_thread.start()

def stop_listening():
    global listening_thread
    if listening_thread and listening_thread.is_alive():
        listening_thread.join(timeout=1)

def listen_for_wake_word():
    global microphone_on
    while microphone_on:
        with sr.Microphone() as source:
            try:
                audio = r.listen(source, timeout=1)
                text = r.recognize_google(audio, language="ru-RU")
                if "джон" in text.lower():  # Wake word
                    process_commands()
            except sr.WaitTimeoutError:
                pass
            except sr.UnknownValueError:
                pass
            except Exception as e:
                print(f"Ошибка распознавания речи: {e}")

def process_commands():
    print("Джон слушает...")
    with sr.Microphone() as source:
        try:
            audio = r.listen(source)
            text = r.recognize_google(audio, language="ru-RU")
            execute_command(text.lower())
        except sr.UnknownValueError:
            print("Не удалось распознать команду.")
        except Exception as e:
            print(f"Ошибка распознавания речи: {e}")
        finally:
            print("Джон закончил слушать.")

def execute_command(command):
    if command in ("спи", "иди спать", "отдых", "сон", "Спи", "Иди спать", "Отдых", "Сон"):
        os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")
        print("До встречи")
    elif command in ("хром", "chrome", "открыть хром", "открыть chrome"):
        webbrowser.open("https://www.google.com")
        print("Выполняю")
    elif command in ("Выключи", "Отключи", "Пока", "Отключи пк", "Выключи", "Отключи", "Пока", "Отключи пк"):
        subprocess.call(["shutdown", "/s", "/t", "0"])
        print("Спокойной ночи")
    elif command in ("информация о системе", "система", "параметры", "характеристики"):
        
        print("Сука ебаная система, я хуй знает как ее высвечивать может потом сделаю")

    else:
        print(f"Неизвестная команда: {command}")



microphone_button = tk.Button(root, text="Микрофон Выкл", command=toggle_microphone, relief="raised", width=10)
microphone_button.pack(pady=20)

root.mainloop()
