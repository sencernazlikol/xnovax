# -*- coding: utf-8 -*-
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.utils import platform
try:
    from android.permissions import request_permissions, Permission
    PYJNIUS_VAR = True
except ImportError:
    PYJNIUS_VAR = False

class CameraToolPanel(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=10, spacing=10, **kwargs)
        self.add_widget(Label(text="[Kamera]", font_size=16))
        self.durum = Label(text="Kamera hazır değil.", size_hint_y=0.7)
        self.add_widget(self.durum)
        btn = Button(text="Kamera İzni İste", size_hint_y=0.15)
        btn.bind(on_press=self._baslat)
        self.add_widget(btn)

    def _baslat(self, instance):
        if not PYJNIUS_VAR or platform != "android":
            self.durum.text = "Sadece Android."
            return
        def izin_geri_don(permissions, grants):
            if all(grants):
                self.durum.text = "Kamera izni verildi!"
            else:
                self.durum.text = "Kamera izni reddedildi."
        request_permissions([Permission.CAMERA], izin_geri_don)
