import tkinter as tk
import webbrowser

def win_menu():
    # Создаем новое окно для Windows Recovery
    app_window = tk.Toplevel()
    app_window.title("Windows Recovery")
    
    # Создаем фрейм для размещения кнопок
    frame = tk.Frame(app_window)
    frame.pack(pady=20, padx=20)

    # Добавляем кнопку "Установить все" в фрейм
    install_all_button = tk.Button(frame, text="Установить все", command=call_all_functions)
    install_all_button.pack(pady=10)

    # Добавляем другие кнопки в фрейм
    tk.Button(frame, text="Steam", command=Steam).pack(pady=5)
    tk.Button(frame, text="Epic Games", command=Epic_games).pack(pady=5)
    tk.Button(frame, text="Filezilla", command=Filezilla).pack(pady=5)
    tk.Button(frame, text="Termius", command=Termius).pack(pady=5)
    tk.Button(frame, text="VS Code", command=VS_code).pack(pady=5)
    tk.Button(frame, text="Media Get", command=Media_get).pack(pady=5)
    tk.Button(frame, text="AuyGram", command=AuyGram).pack(pady=5)
    tk.Button(frame, text="Video Drivers", command=Drivers).pack(pady=5)

def call_all_functions():
    Steam()
    Epic_games()
    Filezilla()
    Termius()
    VS_code()
    Media_get()
    AuyGram()

def Steam():
    webbrowser.open("https://cdn.fastly.steamstatic.com/client/installer/SteamSetup.exe")

def Epic_games():
    webbrowser.open("https://launcher-public-service-prod06.ol.epicgames.com/launcher/api/installer/download/EpicGamesLauncherInstaller.msi")

def Filezilla():
    webbrowser.open("https://filezilla.ru/download/FileZilla_3.67.0_win64-setup.exe")

def Termius():
    webbrowser.open("https://termi.us/win")

def VS_code():
    webbrowser.open("https://code.visualstudio.com/sha/download?build=stable&os=win32-x64-user")

def Media_get():
    webbrowser.open("https://mediaget.com/ld/get_installer.php?mgsite=1&r=ms_google&cid=1218394644.1732299547&os=windows")

def AuyGram():
    webbrowser.open("https://github.com/AyuGram/AyuGramDesktop/releases/download/v5.8.3/AyuGram.exe")

def Drivers():
    webbrowser.open("https://drivers.amd.com/drivers/installer/24.20/whql/amd-software-adrenalin-edition-24.10.1-minimalsetup-241031_web.exe")
#Установка при сбросе винды