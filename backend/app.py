from flask import Flask, render_template, request, redirect, session, url_for, jsonify
from config import Config
from database import db
from models import User, VM, Storage, APIKey, AIJob, Payment
from auth import auth_bp
from admin import admin_bp
from docker_engine import create_vm, stop_vm, list_vms
from storage_engine import create_bucket
from ai_engine import run_ai_job
from payments import init_payment
from api_keys import generate_key

app = Flask(__name__, template_folder='../frontend/templates', static_folder='../frontend/static')
app.config.from_object(Config)

db.init_app(app)

app.register_blueprint(auth_bp)
app.register_blueprint(admin_bp)

@app.route('/')
def home():
    if 'user_id' not in session:
        return redirect('/login')
    user = User.query.get(session['user_id'])
    return render_template('dashboard.html', user=user)

@app.route('/vms')
def vms():
    user = User.query.get(session['user_id'])
    vms = VM.query.filter_by(user_id=user.id).all()
    return render_template('vms.html', vms=vms)

@app.route('/vms/create', methods=['POST'])
def create_vm_route():
    name = request.form['name']
    vm = create_vm(name)
    new_vm = VM(name=name, status='running', user_id=session['user_id'])
    db.session.add(new_vm)
    db.session.commit()
    return redirect('/vms')

@app.route('/storage', methods=['GET', 'POST'])
def storage():
    if request.method == 'POST':
        bucket = create_bucket(request.form['name'])
        s = Storage(name=request.form['name'], user_id=session['user_id'])
        db.session.add(s)
        db.session.commit()
    storage = Storage.query.filter_by(user_id=session['user_id']).all()
    return render_template('storage.html', storage=storage)

@app.route('/ai', methods=['GET', 'POST'])
def ai():
    if request.method == 'POST':
        job = run_ai_job(request.form['task'])
        a = AIJob(task=request.form['task'], status='running', user_id=session['user_id'])
        db.session.add(a)
        db.session.commit()
    jobs = AIJob.query.filter_by(user_id=session['user_id']).all()
    return render_template('ai.html', jobs=jobs)

@app.route('/payments', methods=['GET', 'POST'])
def payments():
    if request.method == 'POST':
        pay = init_payment(session['user_id'], request.form['amount'])
        return jsonify(pay)
    return render_template('payments.html')

@app.route('/api-keys', methods=['GET', 'POST'])
def api_keys():
    if request.method == 'POST':
        key = generate_key(session['user_id'])
        return jsonify({'key': key})
    keys = APIKey.query.filter_by(user_id=session['user_id']).all()
    return render_template('api_keys.html', keys=keys)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
