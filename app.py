from flask import Flask, render_template, request, redirect, url_for
from flask import flash
from flask_wtf.csrf import CSRFProtect
from models import db
from config import DevelopEmConfig
from ordenar.routes import ordenar
from ventas.routes import ventas


app = Flask(__name__)
app.config.from_object(DevelopEmConfig)
db.init_app(app)
csrf = CSRFProtect()
app.register_blueprint(ordenar)
app.register_blueprint(ventas)

@app.route('/')
@app.route('/index')
def index():
    return render_template('index.html')
    
if __name__ == '__main__':
    csrf.init_app(app)
    with app.app_context():
        db.create_all()
    app.run(debug= True)
