
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test.db'

db = SQLAlchemy(app)

class Xodim(db.Model):
    __tablename__  = 'Xodimlar'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(15))
    lastname = db.Column(db.String(15))
    t_sana = created_at = db.Column(db.DateTime, default=datetime.utcnow)
    email = db.Column(db.String(120), unique=True, nullable=False)
    lavozim = db.Column(db.String(15))
    bolim = db.Column(db.String(15))
    telefon = db.Column(db.String, unique=True, nullable=False)
    ish_haqi = db.Column(db.Integer)
    t_sana = created_at = db.Column(db.DateTime, default=datetime.utcnow)


class Mahsulot(db.Model):
    __tablename__  = 'Mahsulotlar'
    id = db.Column(db.Integer, primary_key=True)
    product_name = db.Column(db.String(15))
    category = db.Column(db.String(15))
    producer = db.Column(db.String(15))
    price = db.Column(db.Integer)
    count = db.Column(db.Integer)
    color = db.column(db.String)
    height = db.Column(db.Float)
    kelgan_sana = created_at = db.Column(db.DateTime, default=datetime.utcnow)


class Buyurtma(db.Model):
    __tablename__ = 'Buyrutmalar'
    id =  db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(15))
    phone = db.Column(db.String(20), unique=True, nullable=False)
    product_name = db.Column(db.String(15))
    buyurtma_sana = db.Column(db.DateTime, default=datetime.utcnow)


if __name__ == '__main__':
    with app.app_context():
        db.create_all()

    app.run(debug=True)
