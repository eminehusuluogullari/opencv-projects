import kivy
from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.boxlayout import BoxLayout

# Kullanıcıların enerji tüketim bilgilerini tutacağımız basit bir liste
users_data = [
    {"name": "User1", "consumption": 100},
    {"name": "User2", "consumption": 150},
    {"name": "User3", "consumption": 75},
    {"name": "User4", "consumption": 120},
    {"name": "User5", "consumption": 90},
    {"name": "User6", "consumption": 130},
    {"name": "User7", "consumption": 80},
    {"name": "User8", "consumption": 110},
    {"name": "User9", "consumption": 140},
    {"name": "User10", "consumption": 95},
    {"name": "User11", "consumption": 105}
]

class RewardSystemApp(App):
    def build(self):
        self.layout = BoxLayout(orientation='vertical')

        # Kullanıcı adı ve enerji tüketimi girişi
        self.name_input = TextInput(hint_text="Adınızı girin", multiline=False)
        self.consumption_input = TextInput(hint_text="Enerji Tüketiminizi girin", multiline=False)
        
        # Buton: Kullanıcı verilerini sisteme ekle
        self.submit_button = Button(text="Veri Gönder")
        self.submit_button.bind(on_press=self.submit_data)
        
        # Kullanıcı sıralamasını gösterecek etiket
        self.rank_label = Label(text="Sıralamanız: Henüz hesaplanmadı.")
        
        # Layout'a bileşenleri ekleyelim
        self.layout.add_widget(self.name_input)
        self.layout.add_widget(self.consumption_input)
        self.layout.add_widget(self.submit_button)
        self.layout.add_widget(self.rank_label)

        return self.layout

    def submit_data(self, instance):
        name = self.name_input.text
        try:
            consumption = int(self.consumption_input.text)
        except ValueError:
            self.rank_label.text = "Geçersiz enerji tüketimi!"
            return
        
        # Kullanıcının veri girişini ekleyelim
        users_data.append({"name": name, "consumption": consumption})

        # Tüketim verilerine göre sıralama
        sorted_users = sorted(users_data, key=lambda x: x["consumption"])

        # Kullanıcı sırasını bulma
        rank = next((index + 1 for index, user in enumerate(sorted_users) if user["name"] == name), None)

        # Ödül ve sıralama mesajı
        if rank <= 10:
            reward_message = f"Ödül kazandınız! Sıralamanız: {rank}. {name} kişi başına enerji tüketiminde ilk 10'da yer alıyor."
        else:
            reward_message = f"Maalesef ödül kazanamadınız. Sıralamanız: {rank}"

        self.rank_label.text = reward_message


if __name__ == "__main__":
    RewardSystemApp().run()
