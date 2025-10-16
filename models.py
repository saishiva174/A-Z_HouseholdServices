from app import db
from flask_login import UserMixin



class Admin(db.Model):
  __tablename__='admin'
  id = db.Column(db.Integer, primary_key=True)
  username = db.Column(db.String(80), unique=True, nullable=False)
  password = db.Column(db.String(120), nullable=False)

class ServiceProfessional(db.Model):
    __tablename__='service_professional'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)
    location = db.Column(db.String(80), nullable=False)
    pincode = db.Column(db.Integer, nullable=False)
    email=db.Column(db.String(80),nullable=False)
    verified = db.Column(db.Boolean, default=False)
    blocked = db.Column(db.Boolean, default=False)
    service_type = db.Column(db.String(80), default="None")
    experience = db.Column(db.Integer, nullable=False)
    phone_no = db.Column(db.String(15))
    about = db.Column(db.Text, nullable=True) 
    rating = db.Column(db.Float, default=0.0)
    rating_count = db.Column(db.Integer, default=0)
    requests = db.relationship('ServiceRequest', backref='professional', lazy=True)


class Customer(db.Model):
    __table__name="customer"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)
    blocked = db.Column(db.Boolean, default=False)
    email=db.Column(db.String(80),nullable=False)
    phone_no = db.Column(db.String(15))
    requests = db.relationship('ServiceRequest', backref='customer', lazy=True)




class Service(db.Model):
    __tablename__='service'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    base_price = db.Column(db.Float, nullable=False)
    time_required = db.Column(db.Integer)
    description = db.Column(db.String(200))
    requests = db.relationship('ServiceRequest', backref='service', lazy=True)


class ServiceRequest(db.Model):
    __tablename__='serviceRequest'
    id = db.Column(db.Integer, primary_key=True)
    service_id = db.Column(db.Integer, db.ForeignKey('service.id'), nullable=False)
    customer_id = db.Column(db.Integer, db.ForeignKey('customer.id'), nullable=False)
    professional_id = db.Column(db.Integer, db.ForeignKey('service_professional.id'))
    date_of_request = db.Column(db.Date, nullable=False)
    service_status = db.Column(db.String(20), nullable=False)
    date_of_completion = db.Column(db.Date)
    remarks = db.Column(db.Text)
    rating = db.Column(db.Integer)
    location = db.Column(db.String(80), nullable=False)


class AppUser(db.Model,UserMixin):
    __tablename__='appuser'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), nullable=False)
    password = db.Column(db.String(120), nullable=False)
    priority = db.Column(db.Integer, nullable=False)
    admin_id = db.Column(db.Integer, db.ForeignKey('admin.id'), nullable=True)
    customer_id = db.Column(db.Integer, db.ForeignKey('customer.id'), nullable=True)
    professional_id = db.Column(db.Integer, db.ForeignKey('service_professional.id'), nullable=True)
