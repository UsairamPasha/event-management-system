from flask import Flask, render_template, request, redirect, flash, url_for
from utils.db import db, User, Event, Registration, Notification
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'super_secret_key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

@app.route("/")
def home():
   return render_template("index.html")




@app.route("/login", methods=["GET"])
def login_landing():
    return render_template("auth/login_landing.html")



@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]
        confirm_password = request.form["confirm_password"]

        # ---------------- Validations ----------------
        if password != confirm_password:
            flash("Passwords do not match")
            return redirect(url_for('register'))
        if len(password) < 8:
            flash("Password must be at least 8 characters")
            return redirect(url_for('register'))
        if User.query.filter_by(email=email).first():
            flash("Email already registered")
            return redirect(url_for('register'))

        # ---------------- Create User ----------------
        new_user = User(
            name=name,
            email=email,
            password_hash=generate_password_hash(password),
            role="user"  # default role
        )
        db.session.add(new_user)
        db.session.commit()
        flash("Account created successfully! Please login.")
        return redirect(url_for('login_landing'))

    return render_template("auth/register.html")

def login_handler(role):
    email = request.form["email"]
    password = request.form["password"]

    user = User.query.filter_by(email=email).first()
    if not user:
        flash("Email not registered")
        return redirect(request.url)

    if not user.is_active:
        flash("Your account is deactivated. Contact admin.")
        return redirect(request.url)

    if not check_password_hash(user.password_hash, password):
        flash("Incorrect password")
        return redirect(request.url)

    if user.role != role:
        flash(f"This is not the correct portal for your role: {user.role}")
        return redirect(request.url)

    session['user_id'] = user.id
    session['role'] = user.role
    session['name'] = user.name

    return redirect(url_for(f"{role}_dashboard"))



@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        return login_handler("admin")  # shared login logic
    return render_template("auth/admin_login.html")

@app.route("/organizer/login", methods=["GET", "POST"])
def organizer_login():
    if request.method == "POST":
        return login_handler("organizer")
    return render_template("auth/organizer_login.html")

@app.route("/user/login", methods=["GET", "POST"])
def user_login():
    if request.method == "POST":
        return login_handler("user")
    return render_template("auth/user_login.html")



from flask import session

@app.route("/login/<role>", methods=["POST"])
def login(role):
    email = request.form["email"]
    password = request.form["password"]

    user = User.query.filter_by(email=email).first()

    if not user:
        flash("Email not registered")
        return redirect(url_for('login_landing'))

    if not user.is_active:
        flash("Your account is deactivated. Contact admin.")
        return redirect(url_for('login_landing'))

    if not check_password_hash(user.password_hash, password):
        flash("Incorrect password")
        return redirect(url_for('login_landing'))

    if user.role != role:
        flash(f"This is not the correct portal for your role: {user.role}")
        return redirect(url_for('login_landing'))

    # Successful login
    session['user_id'] = user.id
    session['role'] = user.role
    session['name'] = user.name

    # Redirect to respective dashboard
    if role == 'admin':
        return redirect(url_for('admin_dashboard'))
    elif role == 'organizer':
        return redirect(url_for('organizer_dashboard'))
    else:
        return redirect(url_for('user_dashboard'))
#___________________________dash boards____________________________________
@app.route("/admin/dashboard")
def admin_dashboard():
    if 'role' not in session or session['role'] != 'admin':
        flash("You are not authorized to access this page")
        return redirect(url_for('login_landing'))

    users = User.query.all()
    return render_template("admin/admin_dashboard.html", users=users)


@app.route("/organizer/dashboard")
def organizer_dashboard():
    if 'role' not in session or session['role'] != 'organizer':
        flash("Unauthorized access")
        return redirect(url_for('login_landing'))

    # Organizer events
    events = Event.query.filter_by(
        organizer_id=session['user_id']
    ).all()

    # Unread notifications for organizer
    notifications = Notification.query.filter_by(
        user_id=session['user_id'],
        is_read=False
    ).all()

    return render_template(
        "organizer/organizer_dashboard.html",
        events=events,
        notifications=notifications
    )



@app.route("/user/dashboard")
def user_dashboard():
    if 'role' not in session or session['role'] != 'user':
        flash("Unauthorized access")
        return redirect(url_for('login_landing'))

    events = Event.query.all()
    registrations = Registration.query.filter_by(user_id=session['user_id']).all()

    return render_template(
        "user/user_dashboard.html",
        events=events,
        registrations=registrations
    )


#_______________________________admin promote__________________________________
@app.route("/admin/promote/<int:user_id>")
def promote_user(user_id):
    if 'role' not in session or session['role'] != 'admin':
        flash("Unauthorized access")
        return redirect(url_for('login_landing'))

    user = User.query.get(user_id)
    if user:
        user.role = 'organizer'
        db.session.commit()
        flash(f"{user.name} promoted to Organizer")
    return redirect(url_for('admin_dashboard'))
#_________________________admin toogle_______________________________________
@app.route("/admin/toggle_user/<int:user_id>")
def toggle_user(user_id):
    if 'role' not in session or session['role'] != 'admin':
        flash("Unauthorized access")
        return redirect(url_for('login_landing'))

    user = User.query.get(user_id)
    if user:
        user.is_active = not user.is_active
        db.session.commit()
        flash("User status updated")
    return redirect(url_for('admin_dashboard'))
#________________________Organizer create & Delete evemt_______________________________
@app.route("/organizer/create-event", methods=["GET", "POST"])
def create_event():
    if 'role' not in session or session['role'] != 'organizer':
        flash("Unauthorized access")
        return redirect(url_for('login_landing'))

    if request.method == "POST":
        title = request.form["title"]
        description = request.form["description"]
        date = request.form["date"]
        time = request.form["time"]
        venue = request.form["venue"]
        budget = request.form["budget"]

        event = Event(
            title=title,
            description=description,
            date=date,
            time=time,
            venue=venue,
            budget=budget,
            organizer_id=session['user_id']
        )
        db.session.add(event)
        db.session.commit()
        flash("Event created successfully")
        return redirect(url_for('organizer_dashboard'))

    return render_template("organizer/create_event.html")

@app.route("/organizer/delete-event/<int:event_id>")
def delete_event(event_id):
    if 'role' not in session or session['role'] != 'organizer':
        flash("Unauthorized access")
        return redirect(url_for('login_landing'))

    event = Event.query.get(event_id)
    if event and event.organizer_id == session['user_id']:
        db.session.delete(event)
        db.session.commit()
        flash("Event deleted")

    return redirect(url_for('organizer_dashboard'))

@app.route("/organizer/participants/<int:event_id>")
def view_participants(event_id):
    if 'role' not in session or session['role'] != 'organizer':
        flash("Unauthorized access")
        return redirect(url_for('login_landing'))

    registrations = Registration.query.filter_by(event_id=event_id).all()
    return render_template("organizer/view_participants.html", registrations=registrations)

@app.route("/user/register-event/<int:event_id>")
def register_event(event_id):
    if 'role' not in session or session['role'] != 'user':
        flash("Unauthorized access")
        return redirect(url_for('login_landing'))

    existing = Registration.query.filter_by(
        user_id=session['user_id'],
        event_id=event_id
    ).first()

    if existing:
        flash("You are already registered for this event")
        return redirect(url_for('user_dashboard'))

    reg = Registration(
        user_id=session['user_id'],
        event_id=event_id
    )
    db.session.add(reg)

    # Organizer notification
    event = Event.query.get(event_id)
    notify = Notification(
        user_id=event.organizer_id,
        message="A new participant registered for your event",
        timestamp=str(datetime.utcnow())
    )
    db.session.add(notify)

    db.session.commit()
    flash("Event registered successfully. Ticket generated.")
    return redirect(url_for('user_dashboard'))


#_________________________________Cancel Registration______________________________
from datetime import datetime, timedelta

@app.route("/user/cancel/<int:reg_id>")
def cancel_registration(reg_id):
    if 'role' not in session or session['role'] != 'user':
        flash("Unauthorized access")
        return redirect(url_for('login_landing'))

    reg = Registration.query.get(reg_id)
    event = Event.query.get(reg.event_id)

    event_date = datetime.strptime(event.date, "%Y-%m-%d")
    if event_date - datetime.utcnow() < timedelta(days=7):
        flash("You cannot cancel within 7 days of the event")
        return redirect(url_for('user_dashboard'))

    reg.status = 'cancelled'
    db.session.commit()
    flash("Registration cancelled")
    return redirect(url_for('user_dashboard'))




if __name__ == "__main__":
    app.run(debug=True)