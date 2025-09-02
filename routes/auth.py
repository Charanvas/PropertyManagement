from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_user, logout_user, current_user
from models import db, Agent
from forms import LoginForm, RegistrationForm

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('properties.dashboard'))
    
    form = LoginForm()
    if form.validate_on_submit():
        agent = Agent.query.filter_by(email=form.email.data).first()
        if agent and agent.check_password(form.password.data):
            login_user(agent)
            flash('Login successful!', 'success')
            return redirect(url_for('properties.dashboard'))
        else:
            flash('Invalid email or password', 'danger')
    
    return render_template('login.html', form=form)

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('properties.dashboard'))
    
    form = RegistrationForm()
    if form.validate_on_submit():
        agent = Agent(
            name=form.name.data,
            email=form.email.data,
            phone=form.phone.data,
            agency_name=form.agency_name.data
        )
        agent.set_password(form.password.data)
        db.session.add(agent)
        db.session.commit()
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('auth.login'))
    
    return render_template('register.html', form=form)

@auth_bp.route('/logout')
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('index'))