from flask import render_template, request, redirect, url_for, flash
from Scripts import Hands, Train, Prediction, Paligema
import os
from werkzeug.utils import secure_filename

def init_app(app):
    UPLOAD_FOLDER = 'uploads/'
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
    app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

    def allowed_file(filename):
        return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

    @app.route('/')
    def index():
        return render_template('index.html')

    @app.route('/hands', methods=['GET', 'POST'])
    def hands():
        if request.method == 'POST':
            letra = request.form['letra']
            tipo = request.form['tipo']
            Hands.capture_hand(letra, tipo)
            flash(f'Captura para la letra {letra} finalizada')
            return redirect(url_for('index'))
        return render_template('hands.html')

    @app.route('/train', methods=['GET', 'POST'])
    def train():
        if request.method == 'POST':
            Train.train_model()
            flash('Entrenamiento finalizado')
            return redirect(url_for('index'))
        return render_template('train.html')

    @app.route('/predict', methods=['GET', 'POST'])
    def predict():
        if request.method == 'POST':
            Prediction.realtime_prediction()
            return redirect(url_for('index'))
        return render_template('predict.html')

    @app.route('/paligemma', methods=['GET', 'POST'])
    def paligemma():
        if request.method == 'POST':
            if 'image' not in request.files:
                flash('No se subió ninguna imagen')
                return redirect(request.url)
            file = request.files['image']
            if file.filename == '':
                flash('No se seleccionó ninguna imagen')
                return redirect(request.url)
            if file and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(filepath)
                Paligemma.process_image(filepath)
                flash('Imagen subida y procesada')
                return redirect(url_for('paligemma'))
        return render_template('Paligemma.html')
