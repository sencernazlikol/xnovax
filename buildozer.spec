[app]
title = NOVA
package.name = nova
package.domain = org.nova
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1
requirements = python3==3.10.22,kivy==2.2.1,kivymd==1.1.1,pillow,pyjnius,plyer
orientation = portrait
fullscreen = 0
android.api = 33
android.minapi = 21
android.ndk = 25b
android.sdk = 33
android.accept_sdk_license = True
android.archs = arm64-v8a
p4a.bootstrap = sdl2
android.permissions = INTERNET, ACCESS_NETWORK_STATE, ACCESS_WIFI_STATE, CAMERA, BLUETOOTH, BLUETOOTH_ADMIN, BLUETOOTH_SCAN, BLUETOOTH_CONNECT, NFC

[buildozer]
log_level = 2
warn_on_root = 0
