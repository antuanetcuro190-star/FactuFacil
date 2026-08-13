from flask import Blueprint

comprobantes_bp = Blueprint('comprobantes', __name__)

from comprobantes import routes
