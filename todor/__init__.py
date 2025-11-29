from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy

#crear una extencion de sqlalchemy
db = SQLAlchemy()


def create_app():

    app = Flask(__name__)

    #configuracion del proyecto
    app.config.from_mapping(
        DEBUG = False,
        SECRET_KEY = 'dev',
        SQLALCHEMY_DATABASE_URI = "sqlite:///todolist.db"
    )
    #inicializamos la conexion a la base de datos
    db.init_app(app)

    #Registrar bluetprint
    from . import todo
    app.register_blueprint(todo.bp)
    from . import auth
    app.register_blueprint(auth.bp)
    @app.route('/')
    def index():
        return render_template('index.html')
    
    #migrar todos los modelos a la base de datos
    with app.app_context():
        db.create_all()
    
    return app