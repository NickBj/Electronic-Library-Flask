from flask import Flask, request
from models import db
from flask_login import LoginManager
from flask_migrate import Migrate

def create_app():
    app = Flask(__name__)
    app.config.from_object('config.Config')

    db.init_app(app)

    migrate = Migrate(app, db)

    from routes import main
    app.register_blueprint(main)

    login_manager = LoginManager()
    login_manager.init_app(app)

    from models import User
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    return app

if __name__ == "__main__":
    app = create_app()

    @app.context_processor
    def inject_current_path():
        return {'current_path': request.path}

    app.run(debug=True)