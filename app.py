from flask import Flask
from ivr.language import language_bp
from ivr.english import english_bp
from ivr.spanish import spanish_bp

app = Flask(__name__)

app.register_blueprint(language_bp)
app.register_blueprint(english_bp)
app.register_blueprint(spanish_bp)

if __name__ == "__main__":
    app.run(debug=True)
