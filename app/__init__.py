from flask import Flask
from .extensions import db, login_manager

def create_app():
    app = Flask(__name__)

    #Applies configuration
    app.config['SECRET_KEY'] = 'dev-secret'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'

    #Attaches extensions (db, login)
    db.init_app(app)
    login_manager.init_app(app)

    #Registers routes (via blueprints)
    from .routes import main
    app.register_blueprint(main) #registers routes

    return app


'''

- Function above makes an instance of flask application 

    = Creates the app

    = Applies configuration

    = Attaches extensions (db, login)

    = Registers routes (via blueprints)

    = Returns the finished app

- Factory pattern since i can make many instances of the flask application by running the above function 

'''