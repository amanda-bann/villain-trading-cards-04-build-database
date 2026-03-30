from os import name
from xml.parsers.expat import errors

from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timezone


# Initialize the Flask application
app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///villain.db"
db = SQLAlchemy(app)
class Villain(db.Model):
  id = db.Column(db.Integer, primary_key=True)
  name = db.Column(db.String(80), unique=True, nullable=False)
  description = db.Column(db.String(250), nullable=False)
  interests = db.Column(db.String(250), nullable=False)
  url = db.Column(db.String(250), nullable=False)
  date_added = db.Column(db.DateTime, nullable=False, default=datetime.now(timezone.utc))
  def __repr__(self):
     return "<Villain " + self.name + ">"

with app.app_context():
   db.create_all()
   db.session.commit()

@app.route("/")
def villains_cards():
  return render_template("villain.html", villains=Villain.query.all())

@app.route("/add_villain", methods=["GET"])
def add_villain():
  return render_template("addvillain.html", errors=[])

@app.route("/add_villain", methods=["POST"])
def add_user():
   errors = []
   name = request.form.get("name")
   if not name:
      errors.append("Oh no! Looks like you forgot to add a name for your villain!")
   description = request.form.get("description")
   if not description:
      errors.append("Woops! Please add a description for your villain!")
   interests = request.form.get("interests")
   if not interests:
      errors.append("Looks like your villain needs some interests added!")
   url = request.form.get("url")
   if not url:
      errors.append("Don't forget to add a headshot for your villain, please!")
   villain = Villain.query.filter_by(name=name).first()
   if villain:
      errors.append("Blast! A villain with that name already exists! Please choose a different name.")

   if errors:
    return render_template("addvillain.html", errors=errors)
   else:
      new_villain = Villain(name=name, description=description, interests=interests, url=url)
      db.session.add(new_villain)
      db.session.commit()
      return render_template("villain.html", villains=Villain.query.all())
   
@app.route("/delete_villain", methods=["GET"])
def delete_villain():
   return render_template("deletevillain.html", errors=[])

@app.route("/delete_villain", methods=["POST"])
def delete_user():
   errors = []
   name = (request.form.get("name") or "").strip()
   villain = Villain.query.filter(
      db.func.lower(db.func.trim(Villain.name)) == name.lower()
   ).first()
   if villain:
      db.session.delete(villain)
      db.session.commit()
      return render_template("villain.html", villains=Villain.query.all())
   else:
      return render_template("deletevillain.html", errors=["Aw shucks! That villain doesn't exist!"])
   
# Run the flask server
if __name__ == "__main__":
    app.run()