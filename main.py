# -*- coding: utf-8 -*-
import traceback
from kivy.app import App
from kivy.uix.tabbedpanel import TabbedPanel, TabbedPanelItem
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label

GLOBAL_HATA = ""
try:
    from modules.osint_tool import OsintPanel
    from modules.network_tool import NetworkToolPanel
    from modules.ad_tool import AdToolPanel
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
        
        if not MODULES_LOADED:
            sekme = TabbedPanelItem(text="HATA")
            hata_etiketi = Label(text=GLOBAL_HATA, font_size=12, text_size=(self.width - 20, None), valign='top')
            sekme.add_widget(hata_etiketi)
            self.add_widget(sekme)
            return

        try:
            self._add_tab("OSINT", OsintPanel())
            self._add_tab("Ağ", NetworkToolPanel())
            self._add_tab("Reklam", AdToolPanel())
            self._add_tab("Bluetooth", BluetoothToolPanel())
            self._add_tab("NFC", NFCToolPanel())
            self._add_tab("Kamera", CameraToolPanel())
        except Exception as e:
            sekme = TabbedPanelItem(text="HATA")
            sekme.add_widget(Label(text=traceback.format_exc(), font_size=12))
            self.add_widget(sekme)

    def _add_tab(self, baslik, panel):
        sekme = TabbedPanelItem(text=baslik)
        kaydirma = ScrollView()
        kaydirma.add_widget(panel)
        sekme.add_widget(kaydirma)
        self.add_widget(sekme)

class NOVAApp(App):
    title = "NOVA"
    def build(self):
        return NOVARoot()

if __name__ == "__main__":
    NOVAApp().run()
