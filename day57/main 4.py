from flask import Flask, render_template
import requests
import json
app = Flask(__name__)


@app.route('/')
def home():
    return render_template("index.html")

@app.route('/blog')
def get_blog():
    with open("../../Downloads/day-57-starting-files-blog-templating/blog-data.txt", "r") as file:
        all_posts = json.load(file)
        print(all_posts)
    return render_template("blog.html", blogs=all_posts)

with open("../../Downloads/day-57-starting-files-blog-templating/blog-data.txt", "r") as file:
    all_posts = json.load(file)
    print(all_posts)

if __name__ == "__main__":
    app.run(debug=True)


