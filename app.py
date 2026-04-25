from flask import Flask, request
from flask import render_template
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)




app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///sidhu.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
class Signin(db.Model):
    sno = db.Column(db.Integer, primary_key=True)
    userName = db.Column(db.String(200), nullable=False)
    password = db.Column(db.String(500), nullable=False)
    date_created = db.Column(db.DateTime, default=datetime.utcnow)

   
    def __repr__(self) -> str:
        return f"{self.sno} - {self.userName}"

# Create DB AFTER model definition
with app.app_context():
    db.create_all()



from flask import request, render_template

@app.route("/", methods=['GET', 'POST'])
def hello_world():
    if request.method == "POST":
        userName = request.form['userName']
        password = request.form['password']

        user = Signin(userName=userName, password=password)
        db.session.add(user)
        db.session.commit()

    all_users = Signin.query.all()
    return render_template("index.html", signin=all_users)
print("Hello World")


@app.route('/show')
def show():
    sign=Signin.query.all()
    print(sign)
    return "This is the show page"
    # return render_template("show.html", signin=signin)



if __name__ == "__main__":
    app.run(debug=True)