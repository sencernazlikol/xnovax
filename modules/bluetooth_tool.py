# -*- coding: utf-8 -*-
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

class BluetoothToolPanel(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=10, spacing=10, **kwargs)
        self.add_widget(Label(text="[Bluetooth]", font_size=16))
        self.sonuc = TextInput(text="Tarama başlatılmadı.", readonly=True, size_hint_y=0.7)
        self.add_widget(self.sonuc)
        btn = Button(text="Eşleşmiş Cihazları Göster", size_hint_y=0.15)
        btn.bind(on_press=self._tara)
        self.add_widget(btn)

    def _tara(self, instance):
        if not PYJNIUS_VAR or platform != "android":
            self.sonuc.text = "Sadece Android."
            return
        try:
            BluetoothAdapter = autoclass('android.bluetooth.BluetoothAdapter')
            adapter = BluetoothAdapter.getDefaultAdapter()
            if adapter is None or not adapter.isEnabled():
                self.sonuc.text = "Bluetooth kapalı."
                return
            eslesmis = adapter.getBondedDevices()
            cihazlar = [f"{c.getName()} - {c.getAddress()}" for c in eslesmis.toArray()]
            self.sonuc.text = "\n".join(cihazlar) if cihazlar else "Eşleşmiş cihaz yok."
        except Exception as e:
            self.sonuc.text = f"Hata: {e}"
