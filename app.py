from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = "mysql+pymysql://root:@localhost/la_base"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
migrate = Migrate(app, db)

from models import User
@app.route('/')
def index():
    return render_template('inicio.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/users', methods=['GET', 'POST'])
def users():
    if request.method=='POST':
        username = request.form.get('username').strip()
        email = request.form.get('email').strip()
    
        nuevo_usuario = User(username=username, email=email)
        db.session.add(nuevo_usuario)
        db.session.commit()
    usuarios=User.query.all()
    return render_template('users.html', users=usuarios)

if __name__ == '__main__':
    app.run(debug=True)
