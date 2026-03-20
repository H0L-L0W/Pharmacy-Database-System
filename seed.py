from app import create_app, db
from app.models import User, Drug, PharmacySettings, Subscription
from werkzeug.security import generate_password_hash
from datetime import datetime, timedelta

app = create_app()

with app.app_context():
    db.drop_all()
    db.create_all()
    
    # Create mega_admin
    mega_admin = User(username='mega_admin', email='ceo@pharmacy.com', role='mega_admin')
    mega_admin.set_password('admin123')
    db.session.add(mega_admin)
    
    # Create test pharmacist
    pharmacist = User(username='pharm1', email='pharm1@pharmacy.com', role='pharmacist')
    pharmacist.set_password('pharm123')
    db.session.add(pharmacist)
    
    # Premium subscription for pharmacist
    sub = Subscription(user_id=pharmacist.id, plan='premium', fee_amount=29.99)
    db.session.add(sub)
    
    # Add sample drugs
    drugs = [
        Drug(name='Paracetamol 500mg', category='Analgesic', stock=100, price=0.50, expiry_date=datetime.now().date() + timedelta(days=365), added_by_id=pharmacist.id),
        Drug(name='Amoxicillin 500mg', category='Antibiotic', stock=50, price=1.20, expiry_date=datetime.now().date() + timedelta(days=180), added_by_id=pharmacist.id),
        Drug(name='Ibuprofen 400mg', category='Analgesic', stock=75, price=0.75, expiry_date=datetime.now().date() + timedelta(days=365), added_by_id=pharmacist.id),
    ]
    db.session.bulk_save_objects(drugs)
    
    # Pharmacy settings
    settings = PharmacySettings(name='HealthPlus Pharmacy', ceo_name='Dr. John Smith', contact='info@healthplus.com')
    db.session.add(settings)
    
    db.session.commit()
    print("Database seeded successfully!")
    print("Mega Admin: mega_admin / admin123")
    print("Pharmacist: pharm1 / pharm123")

