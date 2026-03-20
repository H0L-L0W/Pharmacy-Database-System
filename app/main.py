from flask import Blueprint, render_template, redirect, url_for
from flask_login import login_required
from app.models import Dispense, Drug

bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    from flask import render_template
    return render_template('index.html')

@bp.route('/dashboard')
@login_required
def dashboard():
    recent_sales = Dispense.query.order_by(Dispense.date.desc()).limit(5).all()
    low_stock_drugs = Drug.query.filter(Drug.stock < 10).all()
    return render_template('dashboard.html', sales=recent_sales, low_stock=low_stock_drugs)

