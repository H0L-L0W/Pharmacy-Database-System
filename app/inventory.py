from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app import db
from app.models import Drug, User
from app.forms import AddDrugForm
from datetime import datetime
from sqlalchemy import or_

bp = Blueprint('inventory', __name__, url_prefix='/inventory')

@bp.route('/list')
@login_required
def list_drugs():
    query = request.args.get('q', '')
    drugs = Drug.query
    if query:
        drugs = drugs.filter(or_(Drug.name.contains(query), Drug.category.contains(query)))
    drugs = drugs.order_by(Drug.created_at.desc()).all()
    return render_template('inventory/list.html', drugs=drugs, query=query)

@bp.route('/add', methods=['GET', 'POST'])
@login_required
def add_drug():
    if current_user.role != 'mega_admin' and current_user.role != 'pharmacist':
        flash('Insufficient permissions.', 'danger')
        return redirect(url_for('main.dashboard'))
    
    form = AddDrugForm()
    if form.validate_on_submit():
        drug = Drug(
            name=form.name.data,
            category=form.category.data,
            stock=form.stock.data,
            price=form.price.data,
            expiry_date=form.expiry_date.data,
            added_by_id=current_user.id
        )
        db.session.add(drug)
        db.session.commit()
        flash('Drug added successfully!', 'success')
        return redirect(url_for('inventory.list_drugs'))
    return render_template('inventory/add.html', form=form)

@bp.route('/edit/<int:drug_id>', methods=['GET', 'POST'])
@login_required
def edit_drug(drug_id):
    drug = Drug.query.get_or_404(drug_id)
    if current_user.role != 'mega_admin' and drug.added_by_id != current_user.id:
        flash('Insufficient permissions.', 'danger')
        return redirect(url_for('inventory.list_drugs'))
    
    form = AddDrugForm(obj=drug)
    if form.validate_on_submit():
        form.populate_obj(drug)
        db.session.commit()
        flash('Drug updated successfully!', 'success')
        return redirect(url_for('inventory.list_drugs'))
    return render_template('inventory/edit.html', form=form, drug=drug)

@bp.route('/delete/<int:drug_id>')
@login_required
def delete_drug(drug_id):
    drug = Drug.query.get_or_404(drug_id)
    if current_user.role != 'mega_admin' and drug.added_by_id != current_user.id:
        flash('Insufficient permissions.', 'danger')
        return redirect(url_for('inventory.list_drugs'))
    
    db.session.delete(drug)
    db.session.commit()
    flash('Drug deleted successfully!', 'success')
    return redirect(url_for('inventory.list_drugs'))

