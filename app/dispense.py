from flask import Blueprint, render_template, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from app import db
from app.models import Drug, Dispense
from app.forms import DispenseForm
from datetime import datetime
import uuid
import json

bp = Blueprint('dispense', __name__, url_prefix='/dispense')

@bp.route('/')
@login_required
def index():
    drugs = Drug.query.filter(Drug.stock > 0, Drug.expiry_date > datetime.now().date()).all()
    return render_template('dispense/index.html', drugs=drugs)

@bp.route('/<int:drug_id>', methods=['GET', 'POST'])
@login_required
def dispense_drug(drug_id):
    drug = Drug.query.get_or_404(drug_id)
    if drug.stock <= 0:
        flash('Drug out of stock!', 'danger')
        return redirect(url_for('dispense.index'))
    if drug.expiry_date <= datetime.now().date():
        flash('Drug expired! Cannot dispense.', 'danger')
        return redirect(url_for('dispense.index'))
    
    form = DispenseForm()
    if form.validate_on_submit():
        if form.quantity.data > drug.stock:
            flash('Insufficient stock!', 'danger')
            return render_template('dispense/dispense.html', form=form, drug=drug)
        
        total_price = form.quantity.data * drug.price
        
        dispense = Dispense(
            drug_id=drug.id,
            customer_name=form.customer_name.data,
            quantity=form.quantity.data,
            total_price=total_price,
            pharmacist_id=current_user.id,
            transaction_id=str(uuid.uuid4())[:8].upper()
        )
        db.session.add(dispense)
        drug.stock -= form.quantity.data
        db.session.commit()
        flash('Drug dispensed successfully!', 'success')
        return redirect(url_for('dispense.receipt', dispense_id=dispense.id))
    
    return render_template('dispense/dispense.html', form=form, drug=drug)

@bp.route('/receipt/<int:dispense_id>')
def receipt(dispense_id):
    dispense = Dispense.query.get_or_404(dispense_id)
    return render_template('dispense/receipt.html', dispense=dispense)

@bp.route('/api/drugs')
@login_required
def api_drugs():
    drugs = Drug.query.filter(Drug.stock > 0, Drug.expiry_date > datetime.now().date()).all()
    return jsonify([{
        'id': d.id,
        'name': d.name,
        'price': float(d.price)
    } for d in drugs])

