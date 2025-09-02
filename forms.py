from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, FloatField, IntegerField, TextAreaField, SelectField
from wtforms.validators import DataRequired, Email, EqualTo, ValidationError, NumberRange
from models import Agent

class RegistrationForm(FlaskForm):
    name = StringField('Full Name', validators=[DataRequired()])
    email = StringField('Email', validators=[DataRequired(), Email()])
    phone = StringField('Phone Number', validators=[DataRequired()])
    agency_name = StringField('Agency Name')
    password = PasswordField('Password', validators=[DataRequired()])
    confirm_password = PasswordField('Confirm Password', validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField('Register')
    
    def validate_email(self, email):
        agent = Agent.query.filter_by(email=email.data).first()
        if agent:
            raise ValidationError('Email already registered. Please login.')

class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Login')

class PropertyForm(FlaskForm):
    title = StringField('Property Title', validators=[DataRequired()])
    property_type = SelectField('Property Type', choices=[
        ('apartment', 'Apartment'),
        ('villa', 'Villa'),
        ('independent_house', 'Independent House'),
        ('plot', 'Plot')
    ], validators=[DataRequired()])
    listing_type = SelectField('Listing Type', choices=[
        ('sale', 'For Sale'),
        ('rent', 'For Rent')
    ], validators=[DataRequired()])
    area = StringField('Area/Location', validators=[DataRequired()])
    price = FloatField('Price (₹)', validators=[DataRequired(), NumberRange(min=0)])
    bedrooms = IntegerField('Bedrooms', validators=[DataRequired(), NumberRange(min=0)])
    bathrooms = IntegerField('Bathrooms', validators=[DataRequired(), NumberRange(min=0)])
    square_feet = IntegerField('Square Feet', validators=[NumberRange(min=0)])
    amenities = TextAreaField('Amenities (comma separated)')
    description = TextAreaField('Description')
    address = TextAreaField('Full Address', validators=[DataRequired()])
    submit = SubmitField('Add Property')

class BuyerRequestForm(FlaskForm):
    client_name = StringField('Client Name', validators=[DataRequired()])
    client_phone = StringField('Client Phone')
    property_type = SelectField('Property Type', choices=[
        ('apartment', 'Apartment'),
        ('villa', 'Villa'),
        ('independent_house', 'Independent House'),
        ('plot', 'Plot')
    ], validators=[DataRequired()])
    area_preference = StringField('Preferred Area', validators=[DataRequired()])
    budget_min = FloatField('Minimum Budget (₹)', validators=[DataRequired(), NumberRange(min=0)])
    budget_max = FloatField('Maximum Budget (₹)', validators=[DataRequired(), NumberRange(min=0)])
    bedrooms_min = IntegerField('Minimum Bedrooms', validators=[DataRequired(), NumberRange(min=0)])
    bathrooms_min = IntegerField('Minimum Bathrooms', validators=[NumberRange(min=0)])
    amenities_required = TextAreaField('Required Amenities (comma separated)')
    additional_requirements = TextAreaField('Additional Requirements')
    submit = SubmitField('Add Buyer Request')