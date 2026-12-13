
import json
import os
from kivy.app import App
from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label

DATA_DIR = App.get_running_app().user_data_dir if App.get_running_app() else "."
CHAT_FILE = os.path.join(DATA_DIR, "boraniyo_sohbet.json")
INFO_FILE = os.path.join(DATA_DIR, "boraniyo_bilgi.json")

def read_json(path, default):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return default

messages = read_json(CHAT_FILE, [])
knowledge = read_json(INFO_FILE, {})

def save_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def bot_reply(message):
    m = message.lower().strip()

    answers = {
        "merhaba": "Merhaba! Ben BORANIYO BOT 🤖",
        "selam": "Selam! Nasılsın?",
        "nasılsın": "İyiyim! Sen nasılsın?",
        "adın ne": "Ben BORANIYO BOT!",
        "kimsin": "Ben senin asistanınım!",
        "naber": "İyidir! Senden naber?",
        "teşekkürler": "Rica ederim!"
    }

    if m.startswith("öğret:"):
        try:
            soru, cevap = m[6:].split("=", 1)
            knowledge[soru.strip()] = cevap.strip()
            save_json(INFO_FILE, knowledge)
            return "Bunu öğrendim ve kaydettim! 🧠"
        except:
            return "Örnek: öğret: başkent = Lefkoşa"

    if m in answers:
        return answers[m]

    if m in knowledge:
        return knowledge[m]

    return "Bunu henüz bilmiyorum. Bana öğret: komutuyla öğretebilirsin."

KV = """
<RootWidget>:
    orientation: "vertical"
    padding: 12
    spacing: 8

    Label:
        text: "[b]BORANIYO BOT 🤖[/b]"
        markup: True
        size_hint_y: None
        height: 50
        font_size: 23

    ScrollView:
        id: scroll
        GridLayout:
            id: chat
            cols: 1
            size_hint_y: None
            height: self.minimum_height
            spacing: 8

    Label:
        text: "Öğret: öğret: soru = cevap"
        size_hint_y: None
        height: 30

    BoxLayout:
        size_hint_y: None
        height: 50

        TextInput:
            id: message
            hint_text: "Mesajını yaz..."
            multiline: False
            on_text_validate: root.send_message()

        Button:
            text: "Gönder"
            size_hint_x: 0.3
            on_release: root.send_message()
"""

class RootWidget(BoxLayout):

    def add_line(self, who, text):
        label = Label(
            text=f"{who}: {text}",
            size_hint_y=None,
            halign="left",
            valign="middle"
        )
        label.bind(
            texture_size=lambda obj, size:
            setattr(obj, "height", size[1] + 20)
        )
        label.text_size = (self.width - 30, None)
        self.ids.chat.add_widget(label)
        self.ids.scroll.scroll_y = 0

    def send_message(self):
        field = self.ids.message
        user_text = field.text.strip()

        if not user_text:
            return

        field.text = ""
        messages.append({"sen": user_text})
        self.add_line("Sen", user_text)

        answer = bot_reply(user_text)

        messages.append({"bot": answer})
        self.add_line("BORANIYO BOT", answer)

        save_json(CHAT_FILE, messages)

class BoraniyoApp(App):

    def build(self):
        self.title = "BORANIYO BOT"
        Builder.load_string(KV)
        root = RootWidget()
        root.add_line("BORANIYO BOT", "Merhaba! Ben BORANIYO BOT 🤖")
        return root

if __name__ == "__main__":
    BoraniyoApp().run()
