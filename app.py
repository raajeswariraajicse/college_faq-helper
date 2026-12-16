from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>College FAQ Helper</h1><p>It works.</p>"

@app.route("/about")
def about():
    return "<h1>College FAQ Helper</h1><p>Built by Raajeswari.</p>"
@app.route("/contact")
def contact():
    return "<h1>Front Office</h1><p>Receptionistname-viji,mobile number-124567891</p>"


if __name__ == "__main__":
    app.run(debug=True)