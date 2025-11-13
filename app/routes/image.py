# routes/image.py
@image_bp.route('/upload', methods=['POST'])
def upload_image():
    file = request.files.get('image')
    if not file:
        return jsonify({'error': 'No image uploaded'}), 400

    filename = secure_filename(file.filename)
    path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
    file.save(path)

    public_url = url_for('static', filename=f'uploads/{filename}', _external=True)
    return jsonify({'url': public_url})