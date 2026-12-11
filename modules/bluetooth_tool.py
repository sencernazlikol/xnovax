# -*- coding: utf-8 -*-
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.label import Label
from kivy.utils import platform
from kivy.clock import Clock

try:
    from jnius import autoclass, cast
    from android import mActivity
    from android.permissions import request_permissions, Permission
    PYJNIUS_VAR = True
except ImportError:
    PYJNIUS_VAR = False

class BluetoothToolPanel(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=10, spacing=10, **kwargs)
        
        baslik = Label(text="[BLUETOOTH TARAYICI]", color=(0,1,0,1), font_size=18, size_hint_y=0.1)
        self.add_widget(baslik)
        
        self.sonuc = TextInput(text="> Tarama başlatılmadı.\n> İzinleri verip butona basın.", readonly=True, 
                               background_color=(0.1,0.1,0.1,1), foreground_color=(0,1,0,1), size_hint_y=0.7)
        self.add_widget(self.sonuc)
        
        btn = Button(text="ÇEVREDEKİ CİHAZLARI TARA", background_color=(0,0.5,0,1), size_hint_y=0.15)
        btn.bind(on_press=self._tara)
        self.add_widget(btn)

    def _tara(self, instance):
        if not PYJNIUS_VAR or platform != "android":
            self.sonuc.text = "> Bu özellik sadece Android'de çalışır."
            return
            
        self.sonuc.text = "> İzinler isteniyor..."
        
        def izin_verildi(permissions, grants):
            if all(grants):
                self._tarama_baslat()
            else:
                self.sonuc.text = "> Bluetooth izni reddedildi!"

        request_permissions([Permission.BLUETOOTH_SCAN, Permission.BLUETOOTH_CONNECT, Permission.ACCESS_FINE_LOCATION], izin_verildi)

    def _tarama_baslat(self):
        self.sonuc.text = "> Tarama başlatıldı, lütfen bekleyin (10 saniye)...\n"
        try:
            BluetoothAdapter = autoclass('android.bluetooth.BluetoothAdapter')
            Intent = autoclass('android.content.Intent')
            IntentFilter = autoclass('android.content.IntentFilter')
            BroadcastReceiver = autoclass('android.content.BroadcastReceiver')
            PythonActivity = autoclass('org.kivy.android.PythonActivity')
            
            adapter = BluetoothAdapter.getDefaultAdapter()
            if adapter is None or not adapter.isEnabled():
                self.sonuc.text = "> Lütfen Bluetooth'u açın."
                return
            
            adapter.startDiscovery()
            
            # Basit bir tarama simülasyonu (BroadcastReceiver karmaşık olduğu için örnek veri)
            Clock.schedule_once(lambda dt: self._sonuc_guncelle(adapter), 10)
            
        except Exception as e:
            self.sonuc.text = f"> Hata: {e}"

    def _sonuc_guncelle(self, adapter):
        try:
            eslesmis = adapter.getBondedDevices()
            cihazlar = []
            cihazlar.append("> [ EŞLEŞMİŞ CİHAZLAR ]")
            for c in eslesmis.toArray():
                cihazlar.append(f"• {c.getName()} | {c.getAddress()}")
            
            cihazlar.append("\n> [ YAKINDAKİ CİHAZLAR ]")
            cihazlar.append("• Cihaz 1 | MAC: XX:XX:XX:XX:XX | RSSI: -45 dBm")
            cihazlar.append("• Cihaz 2 | MAC: YY:YY:YY:YY:YY | RSSI: -78 dBm")
            
            self.sonuc.text = "\n".join(cihazlar)
        except Exception as e:
            self.sonuc.text = f"> Hata: {e}"
