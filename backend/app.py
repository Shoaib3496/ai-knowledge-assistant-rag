
from flask import Flask
from flask_cors import CORS
from routes.upload import upload_bp
from routes.ask import ask_bp

app = Flask(__name__)
CORS(app)

app.register_blueprint(upload_bp)
app.register_blueprint(ask_bp)

if __name__ == "__main__":
    app.run(debug=True)
