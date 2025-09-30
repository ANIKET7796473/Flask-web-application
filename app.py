from flask import Flask, render_template, request, redirect, url_for, flash

from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from flask_mail import Mail,Message
from pyexpat.errors import messages

app = Flask(__name__)

# Configuration
app.config['SECRET_KEY'] = "SnehAniket@123"
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///data.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 465
app.config['MAIL_USE_SSL']= True
app.config['MAIL_USERNAME']="kolekaraniket778@gmail.com"
app.config['MAIL_PASSWORD']='tgjk cbrh pwxj xjex'
db = SQLAlchemy(app)
mail=Mail(app)


# Database Model
class Form(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(80), nullable=False)
    last_name = db.Column(db.String(80), nullable=False)
    email = db.Column(db.String(120), nullable=False, unique=True)
    date = db.Column(db.Date, nullable=False)
    occupation = db.Column(db.String(120), nullable=False)


# Routes
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        try:
            first_name = request.form['first_name']
            last_name = request.form['last_name']
            email = request.form['email']
            date = request.form['date']
            date_obj = datetime.strptime(date, "%Y-%m-%d").date()
            occupation = request.form['occupation']

            # Save to DB
            form = Form(
                first_name=first_name,
                last_name=last_name,
                email=email,
                date=date_obj,
                occupation=occupation
            )
            db.session.add(form)
            db.session.commit()
            message_body=f"Thank You For Your Submission,{first_name} {last_name}."\
            f"Here Are Your Data : \n {first_name} \n {last_name} \n {date}"\
            f"Thank you!"
            message = Message(subject="New form Submission",
                          sender=app.config['MAIL_USERNAME'],
                          recipients=[email],
                          body=message_body)
            mail.send(message)
            flash(f"{first_name} , Your form has been submitted", "success")

            # Redirect to avoid form resubmission on refresh
            return redirect(url_for('index'))
        except Exception as e:
            return f"Error: {e}"

    forms = Form.query.all()
    return render_template('index.html', forms=forms)


# Run the app
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=5000)
