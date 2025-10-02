from kivy.app import App
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.button import Button
from kivy.uix.filechooser import FileChooserIconView
from kivy.uix.popup import Popup
from kivy.core.audio import SoundLoader

class SongPlayer(App):
    def build(self):
        layout = FloatLayout()

        # Button to open file chooser
        open_btn = Button(text="Open Song", size_hint=(0.3, 0.1),
                          pos_hint={'x':0.35, 'y':0.8})
        open_btn.bind(on_press=self.open_filechooser)
        layout.add_widget(open_btn)

        return layout

    def open_filechooser(self, instance):

        def play_song(instance):
            pass 

SongPlayer().run()
