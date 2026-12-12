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
from kivymd.uix.dialog import MDDialog
from kivy.core.window import Window
from kivy.utils import get_color_from_hex

# Koyu Tema Renkleri
Window.clearcolor = get_color_from_hex('#121212') # Derin Siyah
BG_COLOR = get_color_from_hex('#1E1E1E') # Kart Rengi
ACCENT_COLOR = get_color_from_hex('#00FF00') # Matrix Yeşili
TEXT_COLOR = get_color_from_hex('#FFFFFF')

# Modülleri içe aktar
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

        # Ana Ekran Yöneticisi
        self.screen_manager = MDScreenManager()
        
        # 1. ANA MENÜ EKRANI (Dashboard)
        self.main_screen = MDScreen(name="main")
        main_layout = MDBoxLayout(orientation="vertical")
        
        # Üst Bar
        toolbar = MDTopAppBar(title="NOVA: Cyber Tool", md_bg_color=BG_COLOR, specific_text_color=ACCENT_COLOR)
        main_layout.add_widget(toolbar)
        
        # Butonların olduğu grid
        grid = MDGridLayout(cols=2, spacing=10, padding=20)
        
        # Şık Butonlar
        btn_osint = MDRectangleFlatIconButton(icon="account-search", text="OSINT", theme_text_color="Custom", text_color=ACCENT_COLOR, line_color=ACCENT_COLOR, font_size=18)
        btn_osint.bind(on_release=lambda x: self.ekran_degistir("osint"))
        
        btn_network = MDRectangleFlatIconButton(icon="wifi", text="AĞ", theme_text_color="Custom", text_color=ACCENT_COLOR, line_color=ACCENT_COLOR, font_size=18)
        btn_network.bind(on_release=lambda x: self.ekran_degistir("network"))
        
        btn_bt = MDRectangleFlatIconButton(icon="bluetooth", text="BT TARA", theme_text_color="Custom", text_color=ACCENT_COLOR, line_color=ACCENT_COLOR, font_size=18)
        btn_bt.bind(on_release=lambda x: self.ekran_degistir("bluetooth"))
        
        btn_nfc = MDRectangleFlatIconButton(icon="nfc", text="NFC", theme_text_color="Custom", text_color=ACCENT_COLOR, line_color=ACCENT_COLOR, font_size=18)
        btn_nfc.bind(on_release=lambda x: self.ekran_degistir("nfc"))
        
        btn_cam = MDRectangleFlatIconButton(icon="camera", text="KAMERA", theme_text_color="Custom", text_color=ACCENT_COLOR, line_color=ACCENT_COLOR, font_size=18)
        btn_cam.bind(on_release=lambda x: self.ekran_degistir("camera"))

        grid.add_widget(btn_osint)
        grid.add_widget(btn_network)
        grid.add_widget(btn_bt)
        grid.add_widget(btn_nfc)
        grid.add_widget(btn_cam)
        
        main_layout.add_widget(grid)
        self.main_screen.add_widget(main_layout)
        self.screen_manager.add_widget(self.main_screen)
        
        # Modül Ekranları (Ayrı ayrı sayfalar olarak)
        self.ekran_ekle("osint", OsintPanel(), "OSINT")
        self.ekran_ekle("network", NetworkToolPanel(), "Ağ Tarama")
        self.ekran_ekle("bluetooth", BluetoothToolPanel(), "Bluetooth")
        self.ekran_ekle("nfc", NFCToolPanel(), "NFC")
        self.ekran_ekle("camera", CameraToolPanel(), "Kamera")
        
        return self.screen_manager

    def ekran_ekle(self, isim, panel, baslik):
        ekran = MDScreen(name=isim)
        layout = MDBoxLayout(orientation="vertical")
        
        # Geri Dön Butonlu Toolbar
        toolbar = MDTopAppBar(title=baslik, left_action_items=[["arrow-left", lambda x: self.ekran_degistir("main")]], md_bg_color=BG_COLOR, specific_text_color=ACCENT_COLOR)
        layout.add_widget(toolbar)
        
        # Modülün panelini ortala
        layout.add_widget(panel)
        ekran.add_widget(layout)
        self.screen_manager.add_widget(ekran)

    def ekran_degistir(self, ekran_adi):
        self.screen_manager.current = ekran_adi

if __name__ == "__main__":
    NOVAApp().run()
