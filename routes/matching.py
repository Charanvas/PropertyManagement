from flask import Blueprint, render_template
from flask_login import login_required, current_user
from models import Property, BuyerRequest, Agent

matching_bp = Blueprint('matching', __name__)

@matching_bp.route('/property/<int:property_id>/matches')
@login_required
def property_matches(property_id):
    property = Property.query.get_or_404(property_id)
    

    matches = BuyerRequest.query.filter(
        BuyerRequest.area_preference.ilike(f'%{property.area}%'),
        BuyerRequest.budget_min <= property.price,
        BuyerRequest.budget_max >= property.price,
        BuyerRequest.bedrooms_min <= property.bedrooms,
        BuyerRequest.property_type == property.property_type,
        BuyerRequest.status == 'active'
    ).all()
    
    return render_template('property_matches.html', 
                         property=property, 
                         matches=matches)

@matching_bp.route('/buyer-request/<int:request_id>/matches')
@login_required
def buyer_matches(request_id):
    buyer_request = BuyerRequest.query.get_or_404(request_id)
    

    matches = Property.query.filter(
        Property.area.ilike(f'%{buyer_request.area_preference}%'),
        Property.price >= buyer_request.budget_min,
        Property.price <= buyer_request.budget_max,
        Property.bedrooms >= buyer_request.bedrooms_min,
        Property.property_type == buyer_request.property_type,
        Property.status == 'active'
    ).all()

    return render_template('buyer_matches.html', 
                     buyer_request=buyer_request, 
                     matches=matches)