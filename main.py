from kivy.app import App
from kivy.lang import Builder
from kivy.animation import Animation
from kivy.properties import NumericProperty, ColorProperty, ObjectProperty
from kivy.metrics import dp
from kivy.uix.button import Button
from jnius import autoclass

Context = autoclass("android.content.Context")
CameraCharacteristics = autoclass("android.hardware.camera2.CameraCharacteristics")
PythonActivity = autoclass("org.kivy.android.PythonActivity")


KV = """
<RoundToggleButton>:
    background_normal: ""
    background_down: ""
    background_color: 0, 0, 0, 0
    font_size: "48sp"
    bold: True
    circle_diameter: dp(200)
    canvas.before:
        Color:
            rgba: self.bg_color
        Ellipse:
            pos: self.center_x - self.circle_diameter / 2, self.center_y - self.circle_diameter / 2
            size: self.circle_diameter, self.circle_diameter

FloatLayout:
    canvas.before:
        Color:
            rgba: 0.09, 0.09, 0.13, 1
        Rectangle:
            pos: self.pos
            size: self.size

    RoundToggleButton:
        id: torch_button
        text: "ВКЛ"
        bg_color: 0.18, 0.55, 0.3, 1
        pos_hint: {"center_x": 0.5, "center_y": 0.5}
        on_press: app.toggle_flash()
"""


class RoundToggleButton(Button):
    circle_diameter = NumericProperty(dp(200))
    bg_color = ColorProperty([0.18, 0.55, 0.3, 1])
    _anim = ObjectProperty(None, allownone=True)

    def animate_color(self, target):
        if self._anim:
            self._anim.stop(self)
        self._anim = Animation(bg_color=target, duration=0.2)
        self._anim.start(self)


class FlashlightApp(App):
    def build(self):
        self.torch_on = False
        self.camera_id = None
        self.camera_manager = self._get_camera_manager()
        if self.camera_manager:
            self.camera_id = self._find_torch_camera()

        self.button = Builder.load_string(KV)
        self.btn_widget = self.button.ids.torch_button
        return self.button

    def _get_camera_manager(self):
        try:
            activity = PythonActivity.mCurrentActivity or PythonActivity.mActivity
            return activity.getSystemService(Context.CAMERA_SERVICE)
        except Exception:
            return None

    def _find_torch_camera(self):
        try:
            for camera_id in self.camera_manager.getCameraIdList():
                ch = self.camera_manager.getCameraCharacteristics(camera_id)
                facing = ch.get(CameraCharacteristics.LENS_FACING)
                has_flash = ch.get(CameraCharacteristics.FLASH_INFO_AVAILABLE)
                if facing == CameraCharacteristics.LENS_FACING_BACK and has_flash:
                    return camera_id
        except Exception:
            pass
        return None

    def toggle_flash(self):
        if self.camera_id is None:
            self.btn_widget.text = "НЕТ ВСПЫШКИ"
            return
        try:
            self.torch_on = not self.torch_on
            self.camera_manager.setTorchMode(self.camera_id, self.torch_on)
            self._update_button()
        except Exception:
            self.torch_on = False
            self.btn_widget.text = "ОШИБКА"

    def _update_button(self):
        self.btn_widget.text = "ВЫКЛ" if self.torch_on else "ВКЛ"
        target = [0.85, 0.72, 0.15, 1] if self.torch_on else [0.18, 0.55, 0.3, 1]
        self.btn_widget.animate_color(target)

    def on_stop(self):
        if self.camera_id is not None:
            try:
                self.camera_manager.setTorchMode(self.camera_id, False)
            except Exception:
                pass


if __name__ == "__main__":
    FlashlightApp().run()
