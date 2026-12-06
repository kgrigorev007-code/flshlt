[app]
title = Flashlight
package.name = flashlight
package.domain = org.example.flashlight
source.dir = .
source.include_exts = py,png,kv
version = 1.0
requirements = python3,kivy==2.3.0,pyjnius
orientation = portrait

android.archs = arm64-v8a
android.skip_update = True
android.accept_sdk_license = True

# Разрешения и возможности
android.permissions = CAMERA
android.add_features = android.hardware.camera.flash

# Версии SDK: фиксируем api и запрещаем Buildozer обновлять SDK,
# чтобы он не тянул битую preview-версию build-tools 38.0.0rc1
android.api = 34
android.minapi = 23
android.skip_update = True
android.accept_sdk_license = True

# Иконка и заставка: если файлов icon.png и presplash.png нет в
# репозитории — удалите две строки ниже, иначе сборка упадёт
icon.filename = icon.png
presplash.filename = presplash.png

[buildozer]
log_level = 2
warn_on_root = 1
