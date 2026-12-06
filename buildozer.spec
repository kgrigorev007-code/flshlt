[app]

title = Flashlight

package.name = flashlight
package.domain = ru.myname

version = 0.1

p4a.python_version = 3.11

android.sdk_build_tools_version = 34.0.0


# Папка с исходниками проекта
source.dir = C:\Users\Konstantin\Desktop\1

source.include_exts = py,png,jpg,kv

requirements = hostpython3==3.11.9,python3==3.11.9,kivy


orientation = portrait

android.add_features = android.hardware.camera.flash

android.minapi = 23
android.api = 31
android.archs = arm64-v8a

android.permissions = CAMERA,FLASHLIGHT

android.accept_sdk_license = True

android.permissions = CAMERA
android.add_features = android.hardware.camera.flash
android.minapi = 23
android.sdk_build_tools_version = 34.0.0


[buildozer]

log_level = 2
warn_on_root = 1

