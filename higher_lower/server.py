from flask import Flask
import random
app = Flask(__name__)
correct_number = random.randint(0,9)
@app.route("/")
def zero_nine():
    return ('<h1>Guess a number between 0 and 9</h1>'
            '<img src="https://media2.giphy.com/media/v1.Y2lkPTc5MGI3NjExcnB3eWh3bms1aDhyY25rMG9iNTY2cDk2YXBqNnA1Mm8wbDczdjc2OSZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/fDUOY00YvlhvtvJIVm/giphy.gif" width="500">')

@app.route("/<int:number>")
def guessed_number(number):
    if number > correct_number:
        return ('<h1 style="color:purple;">Too high! Try again.</h1>'
                '<img src="https://media.giphy.com/media/3o6ZtaO9BZHcOjmErm/giphy.gif" width="500"')
    elif number < correct_number:
        return ('<h1 style="color:red;">Too low! Try again.</h1>'
                '<img src="https://media.giphy.com/media/jD4DwBtqPXRXa/giphy.gif" width="500"')
    else:
        return ('<h1 style="color:green;">You found one!.</h1>'
                '<img src="https://media.giphy.com/media/4T7e4DmcrP9du/giphy.gif"')

print(__name__)
if __name__ =="__main__":
    app.run(debug=True)