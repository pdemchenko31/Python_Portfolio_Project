#Imports
import sys
import requests
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout)
from PyQt5.QtCore import Qt
from pygame.event import clear
from requests import HTTPError

#Main Body
class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()
        self.city_label = QLabel("Enter The City: ", self)
        self.city_input = QLineEdit(self)
        self.get_weather_button = QPushButton("Get Result", self)
        self.temperature_label = QLabel(self)
        self.image_label = QLabel(self)
        self.description_label = QLabel(self)
        self.initUI()

    #UI
    def initUI(self):
        #Title
        self.setWindowTitle("Weather App")

        #Layout settings
        vbox = QVBoxLayout()
        vbox.addWidget(self.city_label)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.get_weather_button)
        vbox.addWidget(self.temperature_label)
        vbox.addWidget(self.image_label)
        vbox.addWidget(self.description_label)

        self.setLayout(vbox)

        self.city_label.setAlignment(Qt.AlignCenter)
        self.city_input.setAlignment(Qt.AlignCenter)
        self.temperature_label.setAlignment(Qt.AlignCenter)
        self.image_label.setAlignment(Qt.AlignCenter)
        self.description_label.setAlignment(Qt.AlignCenter)

        self.city_label.setObjectName('city_label')
        self.city_input.setObjectName('city_input')
        self.get_weather_button.setObjectName('get_weather_button')
        self.temperature_label.setObjectName('temperature_label')
        self.image_label.setObjectName('image_label')
        self.description_label.setObjectName('description_label')

        #UI Design
        self.setStyleSheet("""
            QLabel, QPushButton{
                font-family: calibri;
            }
            QLabel#city_label{
                font-size:45px;
                font-style: italic;
                font-weight: bold;
            }
            QLineEdit#city_input{
                font-size:30px;
            }
            QPushButton#get_weather_button{
                font-size:30px;
                font-weight: bold;
            }
            QLabel#temperature_label{
                font-size:70px;
            }
            QLabel#image_label{
                font-size:90px;
                font-family: Segoe UI emoji;
            }
            QLabel#description_label{
                font-size:40px;
            }
        """)

        self.get_weather_button.clicked.connect(self.get_weather)

    #API call
    def get_weather(self):
        api_key = "5350763368880c63752e538b796d3013"
        city = self.city_input.text()
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"
        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()

            if data["cod"] == 200:
                self.display_success(data)

        #Error Handling
        except requests.exceptions.HTTPError as http_error:
            match response.status_code:
                case 400:
                    self.display_error("Bad Request\nPlease check your input")
                case 401:
                    self.display_error("Unauthorized\nInvalid API key")
                case 403:
                    self.display_error("Forbidden\nAccess Denied")
                case 404:
                    self.display_error("Not found\nCity not found")
                case 500:
                    self.display_error("Internal Server Error\nPlease try again later")
                case 502:
                    self.display_error("Bad Gateway\nInvalid response from the server")
                case 503:
                    self.display_error("Service Unavailable\nServer is down")
                case 504:
                    self.display_error("Gateway Timeout\nNo response from the server")
                case _:
                    self.display_error(f"HTTP error occurred\n{http_error}")
        except requests.exceptions.ConnectionError:
            self.display_error("Connection Error\nPlease check your internet connection")
        except requests.exceptions.Timeout:
            self.display_error("Timeout Error\nThe request took too long")
        except requests.exceptions.TooManyRedirects:
            self.display_error("Too many redirects\nPlease check the URL")
        except requests.exceptions.RequestException as req_error:
            self.display_error(f"Request Error\n{req_error}")
    
    #GUI error handling
    def display_error(self, message):
        self.temperature_label.setStyleSheet("font-size:25px")
        self.image_label.clear()
        self.description_label.clear()
        self.temperature_label.setText(message)

    #Display design
    def display_success(self, data):
        self.temperature_label.setStyleSheet("font-size:70px")

        #Temperature calculation
        temperature_k = data["main"]["temp"]
        temperature_c = temperature_k - 273.15
        weather_id = data["weather"][0]["id"]
        weather_description = data["weather"][0]["description"]

        self.temperature_label.setText(f"{temperature_c:.1f}°C")
        self.image_label.setText(self.get_weather_emoji(weather_id))
        self.description_label.setText(weather_description)

    #Result into emojis
    @staticmethod
    def get_weather_emoji(weather_id):

        if 200 <= weather_id <= 232:
            return '⛈️'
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

#Program running
if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = WeatherApp()
    window.show()
    sys.exit(app.exec_())