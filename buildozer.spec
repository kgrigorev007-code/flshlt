[app]
title = Flashlight
package.name = flashlight
package.domain = org.example.flashlight
source.dir = .
source.include_exts = py,png,kv
version = 1.0
requirements = python3,kivy==2.3.0,pyjnius
orientation = portrait

# Разрешения и возможности (каждая опция только один раз!)
android.permissions = CAMERA
android.add_features = android.hardware.camera.flash
android.minapi = 23
android.sdk_build_tools_version = 34.0.0

# Иконка и заставка (загрузите эти файлы в репозиторий; если их нет — удалите строки ниже)
icon.filename = icon.png
presplash.filename = presplash.png

[buildozer]
log_level = 2
warn_on_root = 1

# ===============
# Ниже — типовые значения, их не трогаем
# ===============

[app]
# (этот комментарий можно удалить — он поясняет, почему секция выше одна)

[buildozer:android]
# дополнительные ключи Android здесь не нужны

[app:source]
# настройки источников не требуются
