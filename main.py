# -*- coding: utf-8 -*-
from kivy.app import App
from kivy.uix.tabbedpanel import TabbedPanel, TabbedPanelItem
from kivy.uix.scrollview import ScrollView
from modules.network_tool import NetworkToolPanel
from modules.qr_tool import QRToolPanel

class DolphyPyRoot(TabbedPanel):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.do_default_tab = False
        self._add_tab("Ağ", NetworkToolPanel())
        self._add_tab("QR", QRToolPanel())

    def _add_tab(self, baslik, panel):
        sekme = TabbedPanelItem(text=baslik)
        kaydirma = ScrollView()
        kaydirma.add_widget(panel)
        sekme.add_widget(kaydirma)
        self.add_widget(sekme)

class DolphyPyApp(App):
    title = "DolphyPy"
    def build(self):
        return DolphyPyRoot()

if __name__ == "__main__":
    DolphyPyApp().run()
