# -*- coding: utf-8 -*-
import traceback
from kivy.app import App
from kivy.core.window import Window
from kivy.uix.tabbedpanel import TabbedPanel, TabbedPanelItem
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.graphics import Color, RoundedRectangle

# Koyu Hacker Teması Renkleri
Window.clearcolor = (0.05, 0.05, 0.05, 1)  # Arka plan siyah
TEXT_COLOR = (0.0, 1.0, 0.0, 1) # Matrix Yeşili
BTN_COLOR = (0.1, 0.2, 0.1, 1) # Koyu Yeşil

GLOBAL_HATA = ""
try:
    from modules.osint_tool import OsintPanel
    from modules.network_tool import NetworkToolPanel
    from modules.bluetooth_tool import BluetoothToolPanel
    from modules.nfc_tool import NFCToolPanel
    from modules.camera_tool import CameraToolPanel
    MODULES_LOADED = True
except Exception as e:
    MODULES_LOADED = False
    GLOBAL_HATA = traceback.format_exc()

class NOVARoot(TabbedPanel):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.do_default_tab = False
        self.background_color = (0, 0, 0, 1)
        self.tab_width = 120
        
        if not MODULES_LOADED:
            sekme = TabbedPanelItem(text="HATA")
            sekme.add_widget(Label(text=GLOBAL_HATA, color=(1,0,0,1), font_size=12))
            self.add_widget(sekme)
            return

        try:
            self._add_tab("OSINT", OsintPanel())
            self._add_tab("Ağ", NetworkToolPanel())
            # Reklam yerine artık Bluetooth'tan güçlü bir tarayıcı ekliyoruz
            self._add_tab("BT Scanner", BluetoothToolPanel())
            self._add_tab("NFC", NFCToolPanel())
            self._add_tab("Kamera", CameraToolPanel())
        except Exception as e:
            sekme = TabbedPanelItem(text="HATA")
            sekme.add_widget(Label(text=traceback.format_exc(), color=(1,0,0,1), font_size=12))
            self.add_widget(sekme)

    def _add_tab(self, baslik, panel):
        sekme = TabbedPanelItem(text=f"[color=00FF00]{baslik}[/color]", markup=True)
        # Sekme tasarımını koyulaştır
        with sekme.canvas.before:
            Color(0.1, 0.1, 0.1, 1)
            self.rect = RoundedRectangle(pos=sekme.pos, size=sekme.size, radius=[(5,5)])
        kaydirma = ScrollView()
        kaydirma.add_widget(panel)
        sekme.add_widget(kaydirma)
        self.add_widget(sekme)

class NOVAApp(App):
    title = "NOVA: Cyber Tool"
    def build(self):
        return NOVARoot()

if __name__ == "__main__":
    NOVAApp().run()
