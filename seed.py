from app import create_app, db
from app.models import User, Category, Course

app = create_app('development')

with app.app_context():
    db.create_all()
    # Admin
    if not User.query.filter_by(email='admin@conseilux.com').first():
        admin = User(username='admin', email='admin@conseilux.com', is_admin=True)
        admin.set_password('admin123')
        db.session.add(admin)
        print('Created admin: admin@conseilux.com / admin123')
    # Demo category
    cat = Category.query.filter_by(name='Développement').first()
    if not cat:
        cat = Category(name='Développement', description='Programmation, frameworks, outils')
        db.session.add(cat)
    # Demo course
    if not Course.query.filter_by(title='Apprendre Flask').first():
        c = Course(title='Apprendre Flask', description='Initiez-vous à Flask avec un projet complet.',
                   price=0, category=cat, instructor_id=1, image_url=None, is_published=True)
        db.session.add(c)
    db.session.commit()
    print('Seeding done.')
