import os

from datetime import datetime
from dotenv import load_dotenv
from flask import abort, flash, Flask, redirect, render_template, request, url_for, send_from_directory
from flask_login import current_user, LoginManager, login_user, logout_user, login_required
from flask_wtf import CSRFProtect
from flask_wtf.csrf import CSRFError
from werkzeug.security import check_password_hash


from .models import db, Cat, Gender, User
from .utils import save_cat_image, delete_cat_image


load_dotenv()


# ============
# Flask Config
# ============
app = Flask(__name__)
app.config.from_object('config')


# =============================================
# Serve uploaded images from persistent storage
# =============================================
@app.route('/uploads/<path:filename>')
def uploaded_image(filename):
    return send_from_directory(
        app.config['UPLOAD_FOLDER'],
        filename
    )
    
    
# ==================
# Flask-Login Config
# ==================
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


# ===========
# CSRF Config
# ===========
csrf = CSRFProtect(app)


# =============
# PUBLIC ROUTES
# =============
# Homepage
@app.route('/')
def index():
    return render_template('bengalsdezeus/index.html')


# Breeding
@app.route('/notre-elevage')
def breeding():
    return render_template('bengalsdezeus/breeding.html')


# Bengal
@app.route('/le-bengal')
def bengal():
    return render_template('bengalsdezeus/bengal.html')


# Females
@app.route('/nos-femelles')
def females():
    females = Cat.query.filter_by(gender=Gender['female'], is_kitten=False).all()

    return render_template('bengalsdezeus/females.html', females=females)


# Males
@app.route('/nos-males')
def males():
    males = Cat.query.filter_by(gender=Gender['male'], is_kitten=False).all()

    return render_template('bengalsdezeus/males.html', males=males)


# Kittens
@app.route('/nos-chatons')
def kittens():
    kittens = Cat.query.filter_by(is_kitten=True).all()

    return render_template('bengalsdezeus/kittens.html', kittens=kittens)


# Contact
@app.route('/contact')
def contact():
    return render_template('bengalsdezeus/contact.html')


# Legal Notice
@app.route('/mentions-legales')
def legalNotice():
    return render_template('bengalsdezeus/legal-notice.html')


# Error 404
@app.errorhandler(404)
def pageNotFound(e):
    return render_template('bengalsdezeus/error404.html'), 404


# CSRF Error 
@app.errorhandler(CSRFError)
def handle_csrf_error(e):
    return render_template('bengalsdezeus/csrf-error.html'), 400


# =============
# AUTH ROUTES
# =============
# Login
@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))

    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        # Check all fields is completed
        if not username or not password:
            flash('Tous les champs sont obligatoires', 'error')
            return redirect(url_for('login'))

        # Check user in DB
        user = User.query.filter_by(username=username).first()

        if user and check_password_hash(user.password, password) :
            login_user(user)

            return redirect(url_for('dashboard'))

        else:
            flash('Identifiant et/ou mot de passe invalide(s).', 'error')
            return redirect(url_for('login'))

    else:
        return render_template('bengalsdezeus/login.html')


@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))


# ================
# DASHBOARD ROUTES
# ================
# Dashboard
@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('bengalsdezeus/dashboard.html')


# Dashboard - Cats
@app.route('/dashboard-cats')
@login_required
def dashboardCats():
    cats = Cat.query.filter_by(is_kitten=False).all()

    return render_template('bengalsdezeus/dashboard-cats.html', cats=cats)


# Dashboard - Kittens
@app.route('/dashboard-kittens')
@login_required
def dashboardKittens():
    kittens = Cat.query.filter_by(is_kitten=True).all()

    return render_template('bengalsdezeus/dashboard-kittens.html', kittens=kittens)


# Add a cat
@app.route('/add', methods=['GET', 'POST'])
@login_required
def add():
    if request.method == 'POST':
        is_kitten = request.form.get('is_kitten') == 'on'
        name = request.form.get('name')
        birth_date = datetime.strptime(request.form.get('birth_date'),'%Y-%m-%d').strftime('%d/%m/%Y')
        gender = request.form.get('gender').lower()
        dress = request.form.get('dress').capitalize()
        eyes = request.form.get('eyes').capitalize()
        loof_number = request.form.get('loof_number') or None
        father = request.form.get('father').capitalize() or None
        mother = request.form.get('mother').capitalize() or None
        img_file = request.files.get('img_file')

        if not name or not birth_date or not gender or not dress or not eyes or not img_file or not img_file.filename:
            flash('Tous les champs sont requis.', 'error')
            return redirect(url_for('add'))

        if gender not in Gender.__members__:
            flash('Le genre sélectionné est invalide.', 'error')
            return redirect(url_for('add'))

        # Register file
        img_path = save_cat_image(img_file)

        if not img_path:
            flash('Format d’image non autorisé.', 'error')
            return redirect(url_for('add'))

        # Add a cat
        new_cat = Cat(
            img_path=img_path,
            is_kitten=is_kitten,
            name=name,
            birth_date=birth_date,
            gender=Gender[gender],
            dress=dress,
            eyes=eyes,
            loof_number=loof_number,
            father=father,
            mother=mother,
            user_id=current_user.id
        )

        db.session.add(new_cat)
        db.session.commit()

        flash(f'{name} a été ajouté avec succès !', 'success')
        return redirect(url_for('add'))
        
    else:
        return render_template('bengalsdezeus/add.html')


# Delete a cat
@app.route('/delete/<int:cat_id>', methods=['POST'])
@login_required
def delete(cat_id):
    if request.method == 'POST':
        cat = Cat.query.get_or_404(cat_id)

        delete_cat_image(cat.img_path)

        if not cat:
            flash('Aucun chat trouvé', 'error')
            return redirect(url_for('dashboard'))
        

        db.session.delete(cat)        
        db.session.commit()

        flash("Le chat a bien été supprimé.", "success")
        return redirect(url_for('dashboard'))


# Edit a cat
@app.route('/edit/<int:cat_id>', methods=['GET', 'POST'])
@login_required
def edit(cat_id):

    # Retrieve existing cat
    cat = Cat.query.get_or_404(cat_id)

    if cat.user_id != current_user.id:
        abort(403)

    if request.method == 'POST':

        # Retrieve form data
        is_kitten = request.form.get('is_kitten') == 'on'
        name = (request.form.get('name') or '').strip().capitalize()
        birth_date = datetime.strptime(request.form.get('birth_date'),'%Y-%m-%d').strftime('%d/%m/%Y')
        gender = (request.form.get('gender') or '').lower()
        dress = (request.form.get('dress') or '').strip().capitalize()
        eyes = (request.form.get('eyes') or '').strip().capitalize()
        loof_number = request.form.get('loof_number') or None
        father = (request.form.get('father') or '').strip().capitalize() or None
        mother = (request.form.get('mother') or '').strip().capitalize() or None
        img_file = request.files.get('img_file')

        # Validate required fields
        if not name or not birth_date or not gender or not dress or not eyes:
            flash('Tous les champs sont requis.', 'error')
            return redirect(url_for('edit', cat_id=cat.id))

        # Validate gender
        if gender not in Gender.__members__:
            flash('Le genre sélectionné est invalide.', 'error')
            return redirect(url_for('edit', cat_id=cat.id))

        # Register new image only if one was uploaded
        if img_file and img_file.filename:

            img_path = save_cat_image(img_file)

            if not img_path:
                flash('Format d’image non autorisé.', 'error')
                return redirect(url_for('edit', cat_id=cat.id))

            cat.img_path = img_path

        # Update existing cat
        cat.is_kitten = is_kitten
        cat.name = name
        cat.birth_date = birth_date
        cat.gender = Gender[gender]
        cat.dress = dress
        cat.eyes = eyes
        cat.loof_number = loof_number
        cat.father = father
        cat.mother = mother

        db.session.commit()

        flash(f'{name} a été modifié avec succès !', 'success')

        return redirect(url_for('edit', cat_id=cat.id))

    # Format date for HTML input
    birth_date_input = datetime.strptime(
        cat.birth_date, '%d/%m/%Y'
    ).strftime('%Y-%m-%d')

    return render_template(
        'bengalsdezeus/edit.html',
        cat=cat, birth_date_input=birth_date_input
    )