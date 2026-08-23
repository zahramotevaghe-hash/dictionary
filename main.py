from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
import sqlite3
import os


class DictionaryApp(App):

    def build(self):

        self.direction = "en_fa"

        main = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=15
        )

        self.title = Label(
            text="English ↔ Persian Dictionary",
            font_size=24,
            size_hint_y=None,
            height=50
        )

        main.add_widget(self.title)

        self.label = Label(
            text="Enter an English word:",
            font_size=18,
            size_hint_y=None,
            height=40
        )

        main.add_widget(self.label)

        self.input = TextInput(
            multiline=False,
            font_size=20,
            size_hint_y=None,
            height=50
        )

        main.add_widget(self.input)

        self.search_button = Button(
            text="Search 🔍",
            font_size=18,
            size_hint_y=None,
            height=50
        )

        self.search_button.bind(
            on_press=self.search
        )

        main.add_widget(self.search_button)

        self.switch_button = Button(
            text="Switch language ↔",
            font_size=18,
            size_hint_y=None,
            height=50
        )

        self.switch_button.bind(
            on_press=self.switch_language
        )

        main.add_widget(self.switch_button)

        scroll = ScrollView()

        self.result = Label(
            text="",
            font_size=18,
            halign="left",
            valign="top",
            size_hint_y=None
        )

        self.result.bind(
            texture_size=self.result.setter(
                "size"
            )
        )

        scroll.add_widget(self.result)

        main.add_widget(scroll)

        return main


    def get_database(self):

        path = os.path.join(
            os.path.dirname(file),
            "dictionary.db"
        )

        return sqlite3.connect(path)


    def search(self, instance):

        word = self.input.text.strip()

        if not word:
            return

        connection = self.get_database()
        cursor = connection.cursor()

        if self.direction == "en_fa":

            word = word.lower()

            cursor.execute(
                """
                SELECT persian
                FROM dictionary
                WHERE english = ?
                """,
                (word,)
            )

            rows = cursor.fetchall()

            if rows:

                text = "Meanings:\n\n"

                for row in rows:
                    text += "• " + row[0] + "\n"

                self.result.text = text

            else:

                self.result.text = "Word not found!"

        else:

            cursor.execute(
                """
                SELECT english
                FROM dictionary
                WHERE persian = ?
                """,
                (word,)
            )

            rows = cursor.fetchall()

            if rows:

                text = "English meanings:\n\n"

                for row in rows:
                    text += "• " + row[0] + "\n"

                self.result.text = text

            else:

                self.result.text = "کلمه پیدا نشد!"

        connection.close()


    def switch_language(self, instance):

        self.input.text = ""
        self.result.text = ""

        if self.direction == "en_fa":

            self.direction = "fa_en"

            self.label.text = "کلمه فارسی را وارد کنید:"
            self.title.text = "Persian → English"

        else:

            self.direction = "en_fa"

            self.label.text = "Enter an English word:"
            self.title.text = "English → Persian"


if name == "main":
    DictionaryApp().run()
