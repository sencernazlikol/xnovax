# -*- coding: utf-8 -*-
import socket
import concurrent.futures
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.label import Label

class NetworkToolPanel(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=10, spacing=10, **kwargs)
        self.add_widget(Label(text="[Ağ Tarama]", font_size=16))
        self.hedef = TextInput(hint_text="Hedef IP (ör: 192.168.1.1)", size_hint_y=0.1)
        self.add_widget(self.hedef)
        self.sonuc = TextInput(text="Sonuçlar...", readonly=True, size_hint_y=0.7)
        self.add_widget(self.sonuc)
        btn = Button(text="Taramayı Başlat", size_hint_y=0.1)
        btn.bind(on_press=self._tara)
        self.add_widget(btn)

    def _tara(self, instance):
        hedef = self.hedef.text.strip()
        if not hedef:
            self.sonuc.text = "Hedef girin."
            return
        self.sonuc.text = f"{hedef} taranıyor..."
        portlar = [21, 22, 23, 80, 443, 3306, 3389, 8080]
        acik = []
        with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex:
            gelecekler = {ex.submit(self._port_dene, hedef, p): p for p in portlar}
            for g in concurrent.futures.as_completed(gelecekler):
                r = g.result()
                if r: acik.append(r)
        self.sonuc.text = "\n".join(acik) if acik else "Açık port bulunamadı."

    def _port_dene(self, ip, port):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)
        try:
            if s.connect_ex((ip, port)) == 0:
                return f"Port {port}: AÇIK"
        except: pass
        finally: s.close()
        return None
