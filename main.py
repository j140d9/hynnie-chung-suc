from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout

from license import check_license


class HynnieApp(App):

    def build(self):

        box = BoxLayout()

        btn = Button(
            text="BẬT PROXY"
        )

        btn.bind(
            on_press=self.proxy
        )

        box.add_widget(btn)

        return box


    def proxy(self, x):
        print("START VPN")


HynnieApp().run()