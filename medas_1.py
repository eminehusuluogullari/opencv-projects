from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.core.window import Window

# Arka plan rengini maviye ayarla
Window.clearcolor = (0.1, 0.3, 0.6, 1)

# Kullanıcı verilerini saklamak için bir liste
users_data = [
    {"name": "Ahmet Yılmaz", "consumption": 45},
    {"name": "Fatma Demir", "consumption": 60},
    {"name": "Mehmet Can", "consumption": 35},
    {"name": "Zeynep Arslan", "consumption": 75},
    {"name": "Emine Karaca", "consumption": 50},
    {"name": "Ali Kılıç", "consumption": 40},
    {"name": "Ayşe Koç", "consumption": 85},
    {"name": "Veli Çelik", "consumption": 30},
    {"name": "Hasan Öztürk", "consumption": 95},
    {"name": "Emre Çoban", "consumption": 65},
    {"name": "Selin Demirtaş", "consumption": 55},
    {"name": "Murat Şahin", "consumption": 70},
    {"name": "Elif Yıldız", "consumption": 25},
    {"name": "Cemre Balcı", "consumption": 20},
    {"name": "Baran Güneş", "consumption": 80},
    {"name": "Ömer Kaya", "consumption": 90},
    {"name": "Beyza Akdoğan", "consumption": 50},
    {"name": "Gökhan Aydın", "consumption": 60},
    {"name": "Seda Yılmaz", "consumption": 55},
    {"name": "Kenan Kalkan", "consumption": 40},
    {"name": "Büşra Göksel", "consumption": 95},
    {"name": "Yusuf Başar", "consumption": 72},
    {"name": "Neslihan Güler", "consumption": 68},
    {"name": "Murat Aslan", "consumption": 60},
    {"name": "Zehra Bulut", "consumption": 30},
    {"name": "Sinem Kucuk", "consumption": 20},
    {"name": "Onur Toprak", "consumption": 52},
    {"name": "Tugba Demirtaş", "consumption": 45},
    {"name": "Uğur Çetin", "consumption": 75},
    {"name": "Aylin Kocak", "consumption": 40},
    {"name": "Nihat Türedi", "consumption": 85},
    {"name": "Fikret Aslan", "consumption": 62},
    {"name": "Selim Güler", "consumption": 55},
    {"name": "Cansu Kaplan", "consumption": 50},
    {"name": "Arif Yavuz", "consumption": 45},
    {"name": "Gülşen Korkmaz", "consumption": 60},
    {"name": "Ece Erdem", "consumption": 40},
    {"name": "İsmail Sönmez", "consumption": 70},
    {"name": "Burcu Çolak", "consumption": 50},
    {"name": "Tamer Gürkan", "consumption": 55},
    {"name": "Derya Koç", "consumption": 35},
    {"name": "Orhan Kaya", "consumption": 60},
    {"name": "Sibel Erdem", "consumption": 45}
]

class RewardSystemApp(App):
    def build(self):
        self.layout = BoxLayout(orientation='vertical', padding=10, spacing=10)

        # Üst bilgi (logo veya sembol)
        self.layout.add_widget(Label(text="🔋 Enerji Tüketim Sıralama Sistemi 🔋",
                                     font_size=24, size_hint=(1, 0.2),
                                     color=(1, 1, 1, 1)))

        # Kullanıcı adı ile arama yapma alanı
        self.search_layout = BoxLayout(orientation='horizontal', size_hint=(1, 0.2), spacing=10)
        self.search_input = TextInput(hint_text="Kullanıcı Adı Ara", multiline=False, size_hint=(0.7, 1))
        self.search_button = Button(text="🔍 Ara", size_hint=(0.3, 1))
        self.search_button.bind(on_press=self.search_user)
        self.search_layout.add_widget(self.search_input)
        self.search_layout.add_widget(self.search_button)
        self.layout.add_widget(self.search_layout)

        # Sonuçları göstermek için alan
        self.result_layout = BoxLayout(orientation='vertical', size_hint=(1, 0.4), padding=10)
        self.result_label = Label(text="Sonuçlar burada görüntülenecek.", font_size=18, color=(1, 1, 1, 1))
        self.result_layout.add_widget(self.result_label)
        self.layout.add_widget(self.result_layout)

        return self.layout

    def search_user(self, instance):
        # Kullanıcı adı girildiğinde sıralama ve ödül durumu göster
        search_name = self.search_input.text
        # Kullanıcı adı ile eşleşen veriyi bul
        user = next((user for user in users_data if user["name"].lower() == search_name.lower()), None)

        if user:
            # Kullanıcıyı sıralama yaparak ödülünü göster
            sorted_users = sorted(users_data, key=lambda x: x["consumption"], reverse=True)
            rank = sorted_users.index(user) + 1
            reward = "🏅 %20 İndirim" if rank <= 15 else "🎁 Medaş Puanı" if rank <= 30 else "No reward"
            self.result_label.text = f"{user['name']} - Sıra: {rank} - Ödül: {reward}"
        else:
            self.result_label.text = "⚠ Kullanıcı bulunamadı!"

if __name__ == "_main_":
    RewardSystemApp().run()