# -*- coding: utf-8 -*-
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.utils import platform
try:
    from jnius import autoclass
    from android import mActivity
    PYJNIUS_VAR = True
except ImportError:
    PYJNIUS_VAR = False

class OsintPanel(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=10, spacing=10, **kwargs)
        self.add_widget(Label(text="[OSINT]", font_size=16))
        self.sonuc = TextInput(text="Toplamak için butona bas...", readonly=True, size_hint_y=0.7)
        self.add_widget(self.sonuc)
        btn = Button(text="Bilgileri Topla", size_hint_y=0.15)
        btn.bind(on_press=self._topla)
        self.add_widget(btn)

    def _topla(self, instance):
        bilgiler = [f"Platform: {platform}"]
        if PYJNIUS_VAR and platform == "android":
            try:
                Build = autoclass('android.os.Build')
                bilgiler.append(f"Model: {Build.MODEL}")
                bilgiler.append(f"Üretici: {Build.MANUFACTURER}")
                bilgiler.append(f"Marka: {Build.BRAND}")
                bilgiler.append(f"Android: {Build.VERSION.RELEASE}")
                Context = autoclass('android.content.Context')
                Intent = autoclass('android.content.Intent')
                IntentFilter = autoclass('android.content.IntentFilter')
                BatteryManager = autoclass('android.os.BatteryManager')
                intent = mActivity.registerReceiver(None, IntentFilter(Intent.ACTION_BATTERY_CHANGED))
                level = intent.getIntExtra(BatteryManager.EXTRA_LEVEL, -1)
                scale = intent.getIntExtra(BatteryManager.EXTRA_SCALE, -1)
                bilgiler.append(f"Pil: %{int((level / float(scale)) * 100)}")
                WifiManager = autoclass('android.net.wifi.WifiManager')
                wm = mActivity.getSystemService(Context.WIFI_SERVICE)
                ip_int = wm.getConnectionInfo().getIpAddress()
                bilgiler.append(f"IP: {(ip_int & 0xff)}.{(ip_int >> 8 & 0xff)}.{(ip_int >> 16 & 0xff)}.{(ip_int >> 24 & 0xff)}")
            except Exception as e:
                bilgiler.append(f"Hata: {e}")
        else:
            bilgiler.append("Android API kullanılamıyor.")
        self.sonuc.text = "\n".join(bilgiler)
