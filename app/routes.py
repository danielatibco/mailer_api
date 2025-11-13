from flask import Blueprint, request, jsonify, render_template, current_app
from werkzeug.utils import secure_filename
import os
from app.models import db, UnsubscribeLog, HostedImage

main = Blueprint("main", __name__)

@main.route("/")
def index():
    return render_template("index.html")



import uuid

@main.route("/upload", methods=["POST"])
def upload_image():
    file = request.files.get("image")
    if not file:
        return jsonify({"error": "No image uploaded"}), 400

    filename = secure_filename(file.filename)
    path = os.path.join(current_app.config["UPLOAD_FOLDER"], filename)
    file.save(path)

    public_url = f"{request.url_root}static/uploads/{filename}"
    delete_token = str(uuid.uuid4())

    hosted = HostedImage(filename=filename, public_url=public_url, delete_token=delete_token)
    db.session.add(hosted)
    db.session.commit()

    return jsonify({
        "public_url": public_url,
        "delete_url": f"{request.url_root}delete/{delete_token}"
    })

@main.route("/unsubscribe/<token>")
def unsubscribe(token):
    existing = UnsubscribeLog.query.filter_by(token=token).first()
    if not existing:
        log = UnsubscribeLog(token=token)
        db.session.add(log)
        db.session.commit()
    return render_template("unsubscribed.html")

@main.route("/delete/<token>", methods=["GET", "POST"])
def delete_image(token):
    hosted = HostedImage.query.filter_by(delete_token=token).first()
    if not hosted:
        return jsonify({"error": "Invalid delete token"}), 404

    path = os.path.join(current_app.config["UPLOAD_FOLDER"], hosted.filename)
    if os.path.exists(path):
        os.remove(path)

    db.session.delete(hosted)
    db.session.commit()
    return jsonify({"message": "Image deleted successfully"})

@main.route("/api/unsubscribed")
def get_unsubscribed():
    logs = UnsubscribeLog.query.all()
    tokens = [log.token for log in logs]
    return jsonify({"tokens": tokens})

@main.route("/api/images")
def list_images():
    images = HostedImage.query.all()
    return jsonify([
        {
            "filename": img.filename,
            "public_url": img.public_url,
            "delete_url": f"{request.url_root}delete/{img.delete_token}"
        }
        for img in images
    ])
