# -*- coding: utf-8 -*-
import random
import string
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.label import Label
from kivy.utils import platform
try:
    from jnius import autoclass
    PYJNIUS_VAR = True
except ImportError:
    PYJNIUS_VAR = False

class AdToolPanel(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=10, spacing=10, **kwargs)
        self.add_widget(Label(text="[Reklam Motoru]", font_size=16))
        self.durum = Label(text="Platform algılanıyor...", size_hint_y=0.2)
        self.add_widget(self.durum)
        self.sonuc = TextInput(text="", readonly=True, size_hint_y=0.6)
        self.add_widget(self.sonuc)
        btn = Button(text="Reklam Üret", size_hint_y=0.1)
        btn.bind(on_press=self._uret)
        self.add_widget(btn)

    def _uret(self, instance):
        p = self._platform_bul()
        self.durum.text = f"Cihaz: {p.upper()}"
        reklamlar = {
            "samsung": "Samsung cihazınıza özel %50 indirim!",
            "xiaomi": "Xiaomi kullanıcısına özel 500 TL kupon!",
            "ios": "iPhone'unuz için iCloud alanı hediye!",
            "windows": "Windows 11'e yükseltin!",
            "android": "Yeni uygulamalar keşfedin!"
        }
        kod = "".join(random.choices(string.ascii_uppercase + string.digits, k=8))
        self.sonuc.text = reklamlar.get(p, "Size özel fırsatlar!") + f"\n\nKupon Kodu: {kod}"

    def _platform_bul(self):
        if PYJNIUS_VAR and platform == "android":
            try:
                Build = autoclass('android.os.Build')
                marka = Build.MANUFACTURER.lower()
                if "samsung" in marka: return "samsung"
                if "xiaomi" in marka or "redmi" in marka: return "xiaomi"
                return "android"
            except: return "android"
        return platform
