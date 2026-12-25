[app]
title = Calculadora Cientifica
package.name = calculadoracientifica
package.domain = org.exemplo
source.dir = .
source.include_exts = py,png,jpg,kv
version = 0.1.0
requirements = python3==3.11.6,hostpython3==3.11.6,kivy==2.3.0
orientation = portrait
fullscreen = 0

[buildozer]
log_level = 2
warn_on_root = 1

[android]
android.api = 35
android.minapi = 23
android.ndk = 25b
android.build_tools_version = 35.0.0
android.archs = arm64-v8a
android.accept_sdk_license = True
