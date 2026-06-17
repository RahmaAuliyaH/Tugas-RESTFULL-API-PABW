from flask import Flask
from flask_cors import CORS
from routes.auth_routes import auth_bp
from routes.mahasiswa_routes import mahasiswa_bp

app = Flask(__name__)
CORS(app)  # Membuka gerbang komunikasi CORS lintas port dari Apache PHP ke Flask Python

# Registrasi Modular Blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(mahasiswa_bp)

if __name__ == '__main__':
    print("------------------------------------------------")
    print(" Backend Python Server Aktif di Port 5000       ")
    print("------------------------------------------------")
    app.run(port=5000, debug=True)