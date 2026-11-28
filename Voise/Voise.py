import tkinter as tk
import speech_recognition as sr
import os
import pyaudio  # Добавляем pyaudio для работы с микрофоном
import threading
import time

# Инициализируем распознаватель речи
r = sr.Recognizer()
r.energy_threshold = 400  # Уменьшаем порог энергии для распознавания тихой речи

# Глобальная переменная для состояния микрофона
microphone_on = False

def toggle_microphone():
    global microphone_on
    microphone_on = not microphone_on
    if microphone_on:
        microphone_button.config(text="Микрофон Вкл", relief="sunken")
        listen_in_background() # Запускаем прослушивание в фоновом режиме
    else:
        microphone_button.config(text="Микрофон Выкл", relief="raised")
        stop_listening() # Останавливаем прослушивание

def listen_in_background():
    global listening_thread
    listening_thread = threading.Thread(target=listen_for_wake_word)
    listening_thread.daemon = True
    listening_thread.start()

def stop_listening():
    global listening_thread
    if listening_thread and listening_thread.is_alive():
        listening_thread.join(timeout=1) # Ожидаем завершения потока прослушивания

def listen_for_wake_word():
    global microphone_on
    while microphone_on:
        with sr.Microphone() as source:
            try:
                audio = r.listen(source, timeout=1) # Прослушиваем в течение 1 секунды
                text = r.recognize_google(audio, language="ru-RU")
                if "джон" in text.lower():
                    process_commands()
            except sr.WaitTimeoutError:
                pass # Игнорируем таймаут
            except sr.UnknownValueError:
                pass # Игнорируем неизвестные значения
            except Exception as e:
                print(f"Ошибка распознавания речи: {e}")

def process_commands():
    global microphone_on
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
    if command == "спи":
        os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0") # Переводим компьютер в спящий режим
    elif command == "новая команда":
        print("Выполняется новая команда.")
    else:
        print(f"Неизвестная команда: {command}")

# Создаем главное окно
root = tk.Tk()
root.title("Управление микрофоном")

# Создаем кнопку микрофона
microphone_button = tk.Button(root, text="Микрофон Выкл", command=toggle_microphone, relief="raised", width=10)
microphone_button.pack(pady=20)

root.mainloop()