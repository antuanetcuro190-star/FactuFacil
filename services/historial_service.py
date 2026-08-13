from extensions import db
from models import Comprobante

class HistorialService:
    @staticmethod
    def list_user_comprobantes(user_id):
        return Comprobante.query.filter_by(usuario_id=user_id).order_by(Comprobante.emitido_en.desc()).all()

    @staticmethod
    def get_comprobante_detail(user_id, comprobante_id):
        return Comprobante.query.filter_by(id=comprobante_id, usuario_id=user_id).first()
