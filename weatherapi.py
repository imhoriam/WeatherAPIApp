import sys
import requests
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel,
                             QLineEdit, QPushButton, QVBoxLayout)
from PyQt5.QtCore import Qt


class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()
        # Definirea widget-urilor
        self.city_label = QLabel("Enter city name", self)
        self.text_box = QLineEdit(self)
        self.get_weather_button = QPushButton("Get Weather", self)
        self.temperature_label = QLabel(self)
        self.emoji_label = QLabel(self)
        self.description_label = QLabel(self)

        self.initUI()

    def initUI(self):
        self.setWindowTitle("Weather App")

        # Managerul de layout
        vbox = QVBoxLayout()
        vbox.addWidget(self.city_label)
        vbox.addWidget(self.text_box)
        vbox.addWidget(self.get_weather_button)
        vbox.addWidget(self.temperature_label)
        vbox.addWidget(self.emoji_label)
        vbox.addWidget(self.description_label)

        self.setLayout(vbox)

        # Aliniere widget-uri
        self.city_label.setAlignment(Qt.AlignCenter)
        self.text_box.setAlignment(Qt.AlignCenter)
        self.temperature_label.setAlignment(Qt.AlignCenter)
        self.emoji_label.setAlignment(Qt.AlignCenter)
        self.description_label.setAlignment(Qt.AlignCenter)

        # ID-uri pentru styling (Object Names)
        self.city_label.setObjectName("city_label")
        self.text_box.setObjectName("city_input")
        self.get_weather_button.setObjectName("get_weather_button")
        self.temperature_label.setObjectName("temperature_label")
        self.emoji_label.setObjectName("emoji_label")
        self.description_label.setObjectName("description_label")

        # Stiluri CSS (QSS)
        self.setStyleSheet("""
                    QWidget {
                        background-color: #f5f5f7;
                    }
                    QLabel, QPushButton {
                        font-family: ".AppleSystemUIFont", "Helvetica Neue", "Arial";
                        color: #1d1d1f;
                    }
                    QLabel#city_label {
                        font-size: 30px;
                        font-weight: 500;
                        margin-top: 10px;
                    }
                    QLineEdit#city_input {
                        font-size: 24px;
                        padding: 15px;      /* Text box mai înalt */
                        border: 1px solid #d2d2d7;
                        border-radius: 12px;
                        background-color: white;
                        margin: 10px 0px;
                        color: black;
                    }
                    QPushButton#get_weather_button {
                        font-size: 18px;
                        font-weight: bold;
                        padding: 12px;
                        background-color: #0071e3;
                        color: white;
                        border-radius: 10px;
                        border: none;
                    }
                    QPushButton#get_weather_button:hover {
                        background-color: #0077ed;
                    }
                    QLabel#temperature_label {
                        font-size: 80px;
                        font-weight: bold;
                        margin-top: 10px;
                    }
                    QLabel#emoji_label {
                        font-size: 110px;
                        font-family: "Apple Color Emoji";
                        background-color: transparent;
                    }
                    QLabel#description_label {
                        font-size: 35px;
                        color: #86868b;
                        margin-bottom: 20px;
                    }
                """)

        # Conectare buton la funcție
        self.get_weather_button.clicked.connect(self.get_weather)

    def get_weather(self):
        api_key = "c63ed8fc7134c41020a40d25a12c7551"
        city = self.text_box.text()
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"

        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()

            if data["cod"] == 200:
                self.display_weather(data)
        except requests.exceptions.HTTPError as http_error:
            match response.status_code:
                case 400:
                    self.display_error("Bad Request:\nPlease check your input")
                case 401:
                    self.display_error("Unauthorized:\nInvalid API Key")
                case 403:
                    self.display_error("Forbidden:\nAccess denied")
                case 404:
                    self.display_error("Not Found:\nCity not found")
                case 500:
                    self.display_error("Internal Server Error:\nPlease try again later")
                case 502:
                    self.display_error("Bad Gateway:\nInvalid response from server")
                case 503:
                    self.display_error("Service Unavailable:\nServer is down")
                case 504:
                    self.display_error("Gateway Timeout:\nNo response from server")
                case _:
                    self.display_error(f"HTTP Error occurred:\n{http_error}")
        except requests.exceptions.ConnectionError:
            self.display_error("Connection Error:\nCheck your internet connection")
        except requests.exceptions.Timeout:
            self.display_error("Timeout Error:\nThe request timed out")
        except requests.exceptions.RequestException as req_error:
            self.display_error(f"Request Error:\n{req_error}")

    def display_error(self, message):
        self.temperature_label.setStyleSheet("font-size: 30px;")
        self.temperature_label.setText(message)
        self.emoji_label.clear()
        self.description_label.clear()

    def display_weather(self, data):
        # Resetare font dacă a fost micșorat anterior de o eroare
        self.temperature_label.setStyleSheet("font-size: 75px;")

        # Extragere date
        temp_k = data["main"]["temp"]
        # Conversie din Kelvin în Celsius
        temp_c = temp_k - 273.15

        weather_id = data["weather"][0]["id"]
        weather_description = data["weather"][0]["description"]

        # Afișare date
        self.temperature_label.setText(f"{temp_c:.0f}°C")
        self.emoji_label.setText(self.get_weather_emoji(weather_id))
        self.description_label.setText(weather_description.capitalize())

    @staticmethod
    def get_weather_emoji(weather_id):
        if 200 <= weather_id <= 232:
            return "⛈️"
        elif 300 <= weather_id <= 321:
            return "🌦️"
        elif 500 <= weather_id <= 531:
            return "🌧️"
        elif 600 <= weather_id <= 622:
            return "❄️"
        elif 701 <= weather_id <= 741:
            return "🌫️"
        elif weather_id == 762:
            return "🌋"
        elif weather_id == 771:
            return "💨"
        elif weather_id == 781:
            return "🌪️"
        elif weather_id == 800:
            return "☀️"
        elif 801 <= weather_id <= 804:
            return "☁️"
        else:
            return ""


if __name__ == "__main__":
    app = QApplication(sys.argv)
    weather_app = WeatherApp()
    weather_app.show()
    sys.exit(app.exec_())