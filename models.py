from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()

class Agent(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(200))
    phone = db.Column(db.String(20))
    agency_name = db.Column(db.String(100))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    properties = db.relationship('Property', backref='agent', lazy=True)
    buyer_requests = db.relationship('BuyerRequest', backref='agent', lazy=True)
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Property(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    agent_id = db.Column(db.Integer, db.ForeignKey('agent.id'), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    property_type = db.Column(db.String(50), nullable=False)  # Apartment, Villa, etc.
    listing_type = db.Column(db.String(20), nullable=False)  # Sale/Rent
    area = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)
    bedrooms = db.Column(db.Integer, nullable=False)
    bathrooms = db.Column(db.Integer, nullable=False)
    square_feet = db.Column(db.Integer)
    amenities = db.Column(db.Text)  # JSON string
    description = db.Column(db.Text)
    address = db.Column(db.Text)
    posted_date = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20), default='active')  # active/sold/rented

class BuyerRequest(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    agent_id = db.Column(db.Integer, db.ForeignKey('agent.id'), nullable=False)
    client_name = db.Column(db.String(100), nullable=False)
    client_phone = db.Column(db.String(20))
    property_type = db.Column(db.String(50), nullable=False)
    area_preference = db.Column(db.String(100), nullable=False)
    budget_min = db.Column(db.Float, nullable=False)
    budget_max = db.Column(db.Float, nullable=False)
    bedrooms_min = db.Column(db.Integer, nullable=False)
    bathrooms_min = db.Column(db.Integer)
    amenities_required = db.Column(db.Text)  # JSON string
    additional_requirements = db.Column(db.Text)
    posted_date = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20), default='active')  # active/fulfilled