# app.py  
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from flask_mail import Mail

from models import db
from auth import auth_bp
from admin_routes import admin_bp
from user_routes import user_bp  

import os

mail = Mail()
jwt = JWTManager()

def create_app():
    app = Flask(__name__)

    # App Configs
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'change-me-in-production')
    app.config['JWT_SECRET_KEY'] = os.environ.get('JWT_SECRET_KEY', 'change-me-in-production')
    app.config['JWT_TOKEN_LOCATION'] = ['headers']

    # Email Config (set via environment variables — never commit credentials)
    app.config['MAIL_SERVER'] = os.environ.get('MAIL_SERVER', 'smtp.gmail.com')
    app.config['MAIL_PORT'] = int(os.environ.get('MAIL_PORT', 587))
    app.config['MAIL_USE_TLS'] = os.environ.get('MAIL_USE_TLS', 'true').lower() == 'true'
    app.config['MAIL_USERNAME'] = os.environ.get('MAIL_USERNAME', '')
    app.config['MAIL_PASSWORD'] = os.environ.get('MAIL_PASSWORD', '')
    app.config['MAIL_DEFAULT_SENDER'] = os.environ.get('MAIL_DEFAULT_SENDER', app.config['MAIL_USERNAME'])

    app.config['CACHE_TYPE'] = 'redis'
    app.config['CACHE_REDIS_HOST'] = 'localhost'
    app.config['CACHE_REDIS_PORT'] = 6379
    app.config['CACHE_REDIS_DB'] = 1
    app.config['CACHE_DEFAULT_TIMEOUT'] = 600  # 10min
    from flask_caching import Cache
    cache = Cache(app)    

    # Initialize extensions
    db.init_app(app)
    mail.init_app(app)
    jwt.init_app(app)
    CORS(app, supports_credentials=True)

    # Register blueprints
    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(admin_bp, url_prefix="/api/admin")
    app.register_blueprint(user_bp, url_prefix="/user")

    @app.route('/')
    def home():
        return {"message": "Quiz Master backend is running."}
    @app.route('/send-test-email')
    def send_test_email():  
        try:
            msg = Message(
                subject="Hello from Quiz Master 💌",
                recipients=[os.environ.get("TEST_EMAIL_RECIPIENT", app.config['MAIL_USERNAME'])],
                body="This is a test email sent from Quiz Master Flask backend."
            )
            mail.send(msg)
            return {"message": "✅ Test email sent successfully!"}
        except Exception as e:
            return {"error": str(e)}
    
   


    return app

from flask_mail import Message




# --- Run app ---
if __name__ == "__main__":
    app = create_app()

    # Create DB tables if they don't exist
    with app.app_context():
        if not os.path.exists("database.db"):
            db.create_all()
            print("Database tables created!")
        else:
            print("Database already exists!")

    app.run(debug=True, port=5000)
