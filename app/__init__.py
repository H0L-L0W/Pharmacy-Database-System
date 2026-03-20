from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_wtf.csrf import CSRFProtect
from config import DevelopmentConfig
import os

db = SQLAlchemy()
login_manager = LoginManager()
csrf = CSRFProtect()
login_manager.login_view = 'auth.login'

def create_app(config_class=DevelopmentConfig):
    app = Flask(__name__)
    app.config['UPLOAD_FOLDER'] = 'static/uploads'
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    app.config.from_object(config_class)
    
    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)
    
    from app.models import User
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    # Create tables
    with app.app_context():
        db.create_all()
    
    # Blueprints - main first for root '/'
    from app.main import bp as main_bp
    app.register_blueprint(main_bp, url_prefix='')
    
    from app.auth import bp as auth_bp
    app.register_blueprint(auth_bp)
    
    from app.inventory import bp as inventory_bp
    app.register_blueprint(inventory_bp, url_prefix='/inventory')
    
    from app.dispense import bp as dispense_bp
    app.register_blueprint(dispense_bp, url_prefix='/dispense')
    
    from app.sales import bp as sales_bp
    app.register_blueprint(sales_bp, url_prefix='/sales')
    
    from app.admin import bp as admin_bp
    app.register_blueprint(admin_bp, url_prefix='/admin')
    
    app.static_folder = os.path.join(os.path.dirname(app.root_path), 'static')
    app.template_folder = os.path.join(os.path.dirname(app.root_path), 'templates')
    
    return app

