from flask import Blueprint, render_template
from models import User, VM, Payment

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

@admin_bp.route('/')
def admin():
    return render_template('admin.html',
        users=User.query.all(),
        vms=VM.query.all(),
        payments=Payment.query.all())
