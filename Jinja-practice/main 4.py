from flask import Flask, render_template
import random
import datetime
import requests



header = {
    "name": {}
}



app = Flask(__name__)

year = datetime.datetime.now().year
print(year)
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/guess/<name>')
def guess(name):
    gender_url = f"https://api.genderize.io?name={name}"
    gender_response = requests.get(url=gender_url)
    gender_data = gender_response.json()
    age_url = f"https://api.agify.io?name={name}"
    age_response = requests.get(url=age_url)
    age_data = age_response.json()
    return render_template("guess.html", name=name, gender=gender_data["gender"], age=age_data["age"])


if __name__ == "__main__":
    app.run(debug=True)



