from flask import Flask, render_template
from flask_login import LoginManager
from config import Config
from models import db, Agent

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    db.init_app(app)
    
    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Please login to access this page.'
    
    @login_manager.user_loader
    def load_user(agent_id):
        return Agent.query.get(int(agent_id))
    
    # Register blueprints
    from routes.auth import auth_bp
    from routes.properties import properties_bp
    from routes.matching import matching_bp
    
    app.register_blueprint(auth_bp)
    app.register_blueprint(properties_bp)
    app.register_blueprint(matching_bp)
    
    @app.route('/')
    def index():
        return render_template('index.html')
    
    return app

if __name__ == '__main__':
    app = create_app()
    with app.app_context():
        db.create_all()
    app.run(debug=True)