from flask import Flask
from flask_jwt_extended import JWTManager
from config import Config
from database.db import db
from extensions.bcrypt import bcrypt

app = Flask(__name__)
app.config.from_object(Config)

# Initialize extensions
db.init_app(app)
bcrypt.init_app(app)
jwt = JWTManager(app)

# Import models
from models.user import User
from models.company import Company

# Import routes
from routes.auth_routes import auth_bp
from routes.company_routes import company_bp

# Create database tables
with app.app_context():
    db.create_all()

# Register blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(company_bp)

# Home route
@app.route("/")
def home():
    return "SmartERP Backend Connected Successfully!"

# Run application
if __name__ == "__main__":
    app.run(debug=True)