from flask import Flask, render_template, request
import  requests
from deep_translator import GoogleTranslator


app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    weather = None
    quotes = None
    if request.method == 'POST':
        city = request.form['city']
        weather = get_weather(city)
        quotes = ninjas()
    return render_template('index.html', weather=weather, quotes=quotes)

def get_weather(city):
    api_key = 'e3855e2108bb797d9cb8e1f093419970'
    base_url = "http://api.openweathermap.org/data/2.5/weather?"
    complete_url = base_url + "appid=" + api_key + "&q=" + city + "&units=metric"
    response = requests.get(complete_url)
    return response.json()

def ninjas():
    api_key = 'hRPcgNqhiM3phzjEUk5Qjg==297xtu4Ye9jjLkxN'
    url = f"https://api.api-ninjas.com/v2/quotes?categories=success,wisdom"
    response = requests.get(url, headers={"X-Api-Key": api_key})
    data = response.json()
    for q in data:
        q['quote'] = GoogleTranslator(source='en', target='ru').translate(q['quote'])
    return data




if __name__ == '__main__':
    app.run(debug=True)



