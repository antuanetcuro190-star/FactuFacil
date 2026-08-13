from flask import Flask, render_template, redirect, url_for
from config import Config
from extensions import db, login_manager
from flask_login import current_user
import models  # Import models to ensure they are registered with SQLAlchemy

def create_app(config_class=Config):
    """Application factory for FactuFacil."""
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize extensions
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'

    # Register blueprints
    from auth import auth_bp
    from dashboard import dashboard_bp
    from comprobantes import comprobantes_bp

    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(dashboard_bp, url_prefix='/dashboard')
    app.register_blueprint(comprobantes_bp, url_prefix='/comprobantes')

    @app.route('/')
    def index():
        if current_user.is_authenticated:
            return redirect(url_for('dashboard.index'))
        return render_template('base.html')

    @app.errorhandler(404)
    def page_not_found(e):
        return render_template('404.html'), 404

    @app.errorhandler(500)
    def internal_server_error(e):
        return render_template('500.html'), 500

    @login_manager.user_loader
    def load_user(user_id):
        return models.User.query.get(int(user_id))

    with app.app_context():
        db.create_all()

    return app

if __name__ == '__main__':
    app = create_app()
    print("🚀 Iniciando FactuFacil en http://localhost:5000")
    app.run(debug=True, host='localhost', port=5000)
    app.run(debug=True)
