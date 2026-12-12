# -*- coding: utf-8 -*-
import traceback
from kivymd.app import MDApp
from kivymd.uix.screenmanager import MDScreenManager
from kivymd.uix.screen import MDScreen
from kivymd.uix.toolbar import MDTopAppBar
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.gridlayout import MDGridLayout
from kivymd.uix.button import MDRectangleFlatIconButton
from kivymd.uix.label import MDLabel
from kivymd.uix.scrollview import MDScrollView
from kivy.core.window import Window
from kivy.utils import get_color_from_hex

Window.clearcolor = get_color_from_hex('#121212')
BG_COLOR = get_color_from_hex('#1E1E1E')
ACCENT_COLOR = get_color_from_hex('#00FF00')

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

class NOVAApp(MDApp):
    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Green"
        
        if not MODULES_LOADED:
            return MDLabel(text=f"HATA:\n{GLOBAL_HATA}", theme_text_color="Custom", text_color=(1,0,0,1))

        self.screen_manager = MDScreenManager()
        
        # 1. ANA MENÜ
        self.main_screen = MDScreen(name="main")
        main_layout = MDBoxLayout(orientation="vertical")
        toolbar = MDTopAppBar(title="NOVA", md_bg_color=BG_COLOR, specific_text_color=ACCENT_COLOR)
        main_layout.add_widget(toolbar)
        
        grid = MDGridLayout(cols=2, spacing=10, padding=20)
        
        # Modül Butonları
        self._buton_ekle(grid, "OSINT", "account-search", "osint")
        self._buton_ekle(grid, "AĞ", "wifi", "network")
        self._buton_ekle(grid, "BT TARA", "bluetooth", "bluetooth")
        self._buton_ekle(grid, "NFC", "nfc", "nfc")
        self._buton_ekle(grid, "KAMERA", "camera", "camera")
        
        main_layout.add_widget(grid)
        self.main_screen.add_widget(main_layout)
        self.screen_manager.add_widget(self.main_screen)
        
        # 2. MODÜL EKRANLARI
        self.ekran_ekle("osint", OsintPanel(), "OSINT")
        self.ekran_ekle("network", NetworkToolPanel(), "Ağ Tarama")
        self.ekran_ekle("bluetooth", BluetoothToolPanel(), "Bluetooth")
        self.ekran_ekle("nfc", NFCToolPanel(), "NFC")
        self.ekran_ekle("camera", CameraToolPanel(), "Kamera")
        
        return self.screen_manager

       def _buton_ekle(self, grid, text, icon, ekran_adi):
        # İkonları şimdilik kaldırdık, düz buton yaptık
        btn = MDRectangleFlatIconButton(
            text=text, 
            theme_text_color="Custom", text_color=ACCENT_COLOR, 
            line_color=ACCENT_COLOR, font_size=16,
            size_hint_y=None, height=100
        )
        btn.bind(on_release=lambda x: self.ekran_degistir(ekran_adi))
        grid.add_widget(btn)

    def ekran_ekle(self, isim, panel, baslik):
        ekran = MDScreen(name=isim)
        layout = MDBoxLayout(orientation="vertical")
        
        toolbar = MDTopAppBar(title=baslik, left_action_items=[["arrow-left", lambda x: self.ekran_degistir("main")]], md_bg_color=BG_COLOR, specific_text_color=ACCENT_COLOR)
        layout.add_widget(toolbar)
        
        # Panelleri ScrollView içine alıyoruz ki MDBoxLayout ile çakışmasın
        scroll = MDScrollView()
        scroll.add_widget(panel)
        layout.add_widget(scroll)
        
        ekran.add_widget(layout)
        self.screen_manager.add_widget(ekran)

    def ekran_degistir(self, ekran_adi):
        self.screen_manager.current = ekran_adi

if __name__ == "__main__":
    NOVAApp().run()
