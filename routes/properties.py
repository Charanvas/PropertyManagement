from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from models import db, Property, BuyerRequest
from forms import PropertyForm, BuyerRequestForm

properties_bp = Blueprint('properties', __name__)

@properties_bp.route('/dashboard')
@login_required
def dashboard():
    properties = Property.query.filter_by(agent_id=current_user.id).all()
    buyer_requests = BuyerRequest.query.filter_by(agent_id=current_user.id).all()
    return render_template('dashboard.html', 
                         properties=properties, 
                         buyer_requests=buyer_requests)

@properties_bp.route('/property/add', methods=['GET', 'POST'])
@login_required
def add_property():
    form = PropertyForm()
    if form.validate_on_submit():
        property = Property(
            agent_id=current_user.id,
            title=form.title.data,
            property_type=form.property_type.data,
            listing_type=form.listing_type.data,
            area=form.area.data,
            price=form.price.data,
            bedrooms=form.bedrooms.data,
            bathrooms=form.bathrooms.data,
            square_feet=form.square_feet.data,
            amenities=form.amenities.data,
            description=form.description.data,
            address=form.address.data
        )
        db.session.add(property)
        db.session.commit()
        flash('Property added successfully!', 'success')
        return redirect(url_for('properties.dashboard'))
    
    return render_template('add_property.html', form=form)

@properties_bp.route('/property/<int:property_id>/delete', methods=['POST'])
@login_required
def delete_property(property_id):
    property = Property.query.get_or_404(property_id)
    
    # Security check - only owner can delete
    if property.agent_id != current_user.id:
        flash('You are not authorized to delete this property!', 'danger')
        return redirect(url_for('properties.dashboard'))
    
    try:
        db.session.delete(property)
        db.session.commit()
        flash('Property deleted successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash('Error deleting property. Please try again.', 'danger')
    
    return redirect(url_for('properties.dashboard'))

@properties_bp.route('/property/<int:property_id>/toggle-status', methods=['POST'])
@login_required
def toggle_property_status(property_id):
    property = Property.query.get_or_404(property_id)
    
    # Security check
    if property.agent_id != current_user.id:
        flash('You are not authorized to modify this property!', 'danger')
        return redirect(url_for('properties.dashboard'))
    
    # Toggle status between active and inactive
    property.status = 'inactive' if property.status == 'active' else 'active'
    db.session.commit()
    
    flash(f'Property marked as {property.status}!', 'success')
    return redirect(url_for('properties.dashboard'))

@properties_bp.route('/buyer-request/add', methods=['GET', 'POST'])
@login_required
def add_buyer_request():
    form = BuyerRequestForm()
    if form.validate_on_submit():
        buyer_request = BuyerRequest(
            agent_id=current_user.id,
            client_name=form.client_name.data,
            client_phone=form.client_phone.data,
            property_type=form.property_type.data,
            area_preference=form.area_preference.data,
            budget_min=form.budget_min.data,
            budget_max=form.budget_max.data,
            bedrooms_min=form.bedrooms_min.data,
            bathrooms_min=form.bathrooms_min.data or 0,
            amenities_required=form.amenities_required.data,
            additional_requirements=form.additional_requirements.data
        )
        db.session.add(buyer_request)
        db.session.commit()
        flash('Buyer request added successfully!', 'success')
        return redirect(url_for('properties.dashboard'))
    
    return render_template('add_buyer_request.html', form=form)

@properties_bp.route('/buyer-request/<int:request_id>/delete', methods=['POST'])
@login_required
def delete_buyer_request(request_id):
    buyer_request = BuyerRequest.query.get_or_404(request_id)
    
    # Security check - only owner can delete
    if buyer_request.agent_id != current_user.id:
        flash('You are not authorized to delete this buyer request!', 'danger')
        return redirect(url_for('properties.dashboard'))
    
    try:
        db.session.delete(buyer_request)
        db.session.commit()
        flash('Buyer request deleted successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash('Error deleting buyer request. Please try again.', 'danger')
    
    return redirect(url_for('properties.dashboard'))

@properties_bp.route('/buyer-request/<int:request_id>/toggle-status', methods=['POST'])
@login_required
def toggle_buyer_request_status(request_id):
    buyer_request = BuyerRequest.query.get_or_404(request_id)
    
    # Security check
    if buyer_request.agent_id != current_user.id:
        flash('You are not authorized to modify this buyer request!', 'danger')
        return redirect(url_for('properties.dashboard'))
    
    # Toggle status between active and fulfilled
    buyer_request.status = 'fulfilled' if buyer_request.status == 'active' else 'active'
    db.session.commit()
    
    flash(f'Buyer request marked as {buyer_request.status}!', 'success')
    return redirect(url_for('properties.dashboard'))