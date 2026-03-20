from flask import Blueprint, render_template, request
from flask_login import login_required, current_user
from app.models import Dispense, Drug
from app import db
from datetime import datetime, timedelta
from sqlalchemy import func

bp = Blueprint('sales', __name__, url_prefix='/sales')

@bp.route('/daily')
@login_required
def daily():
    today = datetime.now().date()
    sales = db.session.query(
        Dispense, Drug
    ).join(Drug).filter(
        func.date(Dispense.date) == today
    ).order_by(Dispense.date.desc()).all()
    
    total_revenue = db.session.query(func.sum(Dispense.total_price)).filter(
        func.date(Dispense.date) == today
    ).scalar() or 0
    
    total_fees = db.session.query(func.sum(Dispense.total_price * 0.05)).filter(
        func.date(Dispense.date) == today
    ).scalar() or 0
    
    return render_template('sales/daily.html', sales=sales, total_revenue=total_revenue, total_fees=total_fees)

@bp.route('/reports')
@login_required
def reports():
    period = request.args.get('period', 'week')
    
    if period == 'week':
        period_start = datetime.now().date() - timedelta(days=7)
    elif period == 'month':
        period_start = datetime.now().date().replace(day=1)
    else:
        period_start = datetime.now().date()
    
    sales = db.session.query(
        func.date(Dispense.date).label('date'),
        func.count(Dispense.id).label('count'),
        func.sum(Dispense.total_price).label('revenue'),
        func.sum(Dispense.total_price * 0.05).label('fees')
    ).filter(
        Dispense.date >= period_start
    ).group_by(func.date(Dispense.date)).order_by('date').all()
    
    return render_template('sales/reports.html', sales=sales, period=period)

@bp.route('/pharmacist/<username>')
@login_required
def pharmacist_report(username):
    if current_user.role != 'mega_admin':
        return redirect(url_for('main.dashboard'))
    
    pharmacist_sales = db.session.query(
        func.date(Dispense.date).label('date'),
        func.count(Dispense.id).label('count'),
        func.sum(Dispense.total_price).label('revenue')
    ).filter(
        Dispense.pharmacist.has(username=username)
    ).group_by(func.date(Dispense.date)).all()
    
    return render_template('sales/pharmacist.html', username=username, sales=pharmacist_sales)

