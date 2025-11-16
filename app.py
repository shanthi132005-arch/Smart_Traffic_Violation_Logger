from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
import qrcode
import os
from datetime import datetime

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///violations.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

QR_FOLDER = "static/qrcodes"
os.makedirs(QR_FOLDER, exist_ok=True)

class Violation(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    driver_name = db.Column(db.String(100), nullable=False)
    vehicle_number = db.Column(db.String(50), nullable=False)
    location = db.Column(db.String(150), nullable=False)
    offense = db.Column(db.String(150), nullable=False)
    fine_amount = db.Column(db.String(50), nullable=False)
    date = db.Column(db.String(50), default=datetime.now().strftime("%d-%m-%Y"))
    qr_code = db.Column(db.String(200))

with app.app_context():
    db.create_all()

@app.route("/")
def home():
    records = Violation.query.all()
    return render_template("index.html", records=records)

@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        name = request.form["driver_name"]
        vehicle = request.form["vehicle_number"]
        location = request.form["location"]
        offense = request.form["offense"]
        fine = request.form["fine_amount"]

        new_record = Violation(driver_name=name, vehicle_number=vehicle,
                               location=location, offense=offense, fine_amount=fine)
        db.session.add(new_record)
        db.session.commit()

        qr_content = f"Driver: {name}\nVehicle: {vehicle}\nOffense: {offense}\nFine: Rs {fine}"
        qr_img = qrcode.make(qr_content)
        qr_path = f"{QR_FOLDER}/{new_record.id}.png"
        qr_img.save(qr_path)

        new_record.qr_code = qr_path
        db.session.commit()

        return redirect(url_for("home"))

    return render_template("add.html")

@app.route("/view/<int:id>")
def view(id):
    record = Violation.query.get(id)
    return render_template("view.html", record=record)

@app.route("/delete/<int:id>")
def delete(id):
    record = Violation.query.get(id)
    if record:
        db.session.delete(record)
        db.session.commit()
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)
