
import os
import subprocess
import webbrowser

from pathlib import Path
from datetime import datetime
from urllib.parse import urlencode
from pycaw.pycaw import AudioUtilities


def open_calculator():
    path = Path(os.environ["SystemRoot"]) / "System32" / "calc.exe"

    subprocess.Popen([str(path)])

    return "Калькуляторды іске қосу сұралды."


def open_notepad():
    path = Path(os.environ["SystemRoot"]) / "System32" / "notepad.exe"

    subprocess.Popen([str(path)])

    return "Блокнотты іске қосу сұралды."


def open_browser():
    if not webbrowser.open("https://www.google.com/"):
        raise RuntimeError("Браузерді ашу мүмкін болмады.")

    return "Браузерді ашу сұралды."


def change_volume(step):
    device = AudioUtilities.GetSpeakers()
    volume = device.EndpointVolume

    current = volume.GetMasterVolumeLevelScalar()
    new_volume = max(0.0, min(1.0, current + step))

    volume.SetMasterVolumeLevelScalar(new_volume, None)
    actual = volume.GetMasterVolumeLevelScalar()

    return f"Дыбыс деңгейі: {round(actual * 100)}%"


def volume_up():
    return change_volume(0.1)


def volume_down():
    return change_volume(-0.1)


def show_time():
    current_time = datetime.now().strftime("%H:%M:%S")

    return f"Қазіргі уақыт: {current_time}"


def web_search(query):
    params = urlencode({"q": query})
    url = f"https://www.google.com/search?{params}"

    if not webbrowser.open(url):
        raise RuntimeError("Іздеу бетін ашу мүмкін болмады.")

    return f"Іздеу сұрауы: {query}"
