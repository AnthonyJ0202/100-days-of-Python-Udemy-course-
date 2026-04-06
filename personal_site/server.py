from flask import Flask, render_template

app = Flask(__name__)
# @app.route('/')
# def angela_CV():
#     return render_template(template_name_or_list="Angela's Personal Site.html")
@app.route('/')
def home():
print(__name__)
if __name__ == '__main__':
    app.run(debug=True)