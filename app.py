from flask import Flask, render_template, request, url_for
import os
from werkzeug.utils import secure_filename
from detect import run_detection

app = Flask(__name__)

UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html', result_img=None, prediction=None)

@app.route('/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return render_template('index.html', result_img=None, prediction=None)

    file = request.files['file']
    if file.filename == '':
        return render_template('index.html', result_img=None, prediction=None)

    filename = secure_filename(file.filename)
    upload_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(upload_path)

    label, confidence, _ = run_detection(upload_path)

    result_img = url_for('static', filename=f'uploads/{filename}')
    if label:
        prediction = f"This animal is a {label} with {confidence:.2%} confidence."
    else:
        prediction = "No animal detected."

    return render_template('index.html', result_img=result_img, prediction=prediction)

if __name__ == '__main__':
    app.run(debug=True)
