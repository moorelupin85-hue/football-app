from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput

class FootballApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=20, spacing=20)

        self.home_input = TextInput(
            hint_text="Home avg goals (e.g. 2.1)",
            multiline=False
        )

        self.away_input = TextInput(
            hint_text="Away avg goals (e.g. 1.3)",
            multiline=False
        )

        self.result = Label(text="Enter values and press Predict")

        btn = Button(text="Predict Result")
        btn.bind(on_press=self.predict)

        layout.add_widget(self.home_input)
        layout.add_widget(self.away_input)
        layout.add_widget(btn)
        layout.add_widget(self.result)

        return layout

    def predict(self, instance):
        try:
            home = float(self.home_input.text)
            away = float(self.away_input.text)

            if home > away + 0.5:
                self.result.text = "Prediction: HOME WIN"
            elif away > home + 0.5:
                self.result.text = "Prediction: AWAY WIN"
            else:
                self.result.text = "Prediction: DRAW"
        except:
            self.result.text = "Please enter valid numbers"

FootballApp().run()
