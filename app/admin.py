from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app import db
from app.models import User, PharmacySettings, Subscription, Dispense
from datetime import datetime

bp = Blueprint('admin', __name__, url_prefix='/admin')

def admin_required(f):
    @login_required
    def decorated_function(*args, **kwargs):
        if current_user.role != 'mega_admin':
            flash('Mega Admin access required.', 'danger')
            return redirect(url_for('main.dashboard'))
        return f(*args, **kwargs)
    decorated_function.__name__ = f.__name__
    return decorated_function

@bp.route('/dashboard')
@login_required
def dashboard():
    if current_user.role != 'mega_admin':
        flash('Access denied.', 'danger')
        return redirect(url_for('main.dashboard'))
    
    total_revenue = db.session.query(db.func.sum(Dispense.total_price)).scalar() or 0
    total_fees = total_revenue * 0.05
    pharmacist_count = User.query.filter(User.role != 'mega_admin').count()
    active_subscriptions = Subscription.query.filter_by(status='active').count()
    
    return render_template('admin/dashboard.html', 
                         total_revenue=total_revenue, 
                         total_fees=total_fees,
                         pharmacist_count=pharmacist_count,
                         active_subscriptions=active_subscriptions)

@bp.route('/users')
@admin_required
def users():
    users = User.query.filter(User.role != 'mega_admin').all()
    return render_template('admin/users.html', users=users)

@bp.route('/settings', methods=['GET', 'POST'])
@admin_required
def settings():
    setting = PharmacySettings.query.first()
    if request.method == 'POST':
        if not setting:
            setting = PharmacySettings()
            db.session.add(setting)
        setting.name = request.form.get('name', 'My Pharmacy')
        setting.ceo_name = request.form.get('ceo_name', '')
        setting.contact = request.form.get('contact', '')
        setting.policies = request.form.get('policies', '{}')
        db.session.commit()
        flash('Settings updated!', 'success')
    
    return render_template('admin/settings.html', setting=setting)

@bp.route('/subscription/manage/<int:user_id>', methods=['POST'])
@admin_required
def manage_subscription(user_id):
    user = User.query.get_or_404(user_id)
    plan = request.form.get('plan')
    sub = Subscription.query.filter_by(user_id=user_id).first()
    
    if not sub:
        sub = Subscription(user_id=user_id, plan=plan, fee_amount=29.99 if plan == 'premium' else 0)
        db.session.add(sub)
    else:
        sub.plan = plan
        sub.fee_amount = 29.99 if plan == 'premium' else 0
    
    db.session.commit()
    flash(f'{user.username} subscription updated to {plan}', 'success')
    return redirect(url_for('admin.users'))

