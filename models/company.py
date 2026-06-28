from database.db import db

class Company(db.Model):

    __tablename__ = "companies"

    id = db.Column(db.Integer, primary_key=True)

    company_name = db.Column(db.String(150), nullable=False)

    gst_number = db.Column(db.String(20), unique=True)

    email = db.Column(db.String(120))

    phone = db.Column(db.String(20))

    address = db.Column(db.Text)