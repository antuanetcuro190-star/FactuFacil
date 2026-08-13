from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from extensions import db

class User(UserMixin, db.Model):
    """User model for authentication and business details."""
    id = db.Column(db.Integer, primary_key=True)
    nombre_negocio = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), index=True, unique=True, nullable=False)
    password_hash = db.Column(db.String(128))
    fecha_creacion = db.Column(db.DateTime, default=datetime.utcnow)
    comprobantes = db.relationship('Comprobante', backref='usuario', lazy='dynamic')

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Comprobante(db.Model):
    """Comprobante model to store receipt headers."""
    __table_args__ = (
        db.UniqueConstraint('usuario_id', 'serie', 'numero', name='uq_usuario_serie_numero'),
    )

    id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    serie = db.Column(db.String(4), default='B001')
    numero = db.Column(db.Integer, nullable=False)
    cliente_nombre = db.Column(db.String(100), nullable=False)
    cliente_documento = db.Column(db.String(20), nullable=False)
    emitido_en = db.Column(db.DateTime, index=True, default=datetime.utcnow)
    total = db.Column(db.Float, default=0.0)
    estado = db.Column(db.String(20), default='emitido')
    items = db.relationship('ItemComprobante', backref='comprobante', lazy='dynamic', cascade="all, delete-orphan")

    @property
    def fecha(self):
        return self.emitido_en

    @property
    def total_calculado(self):
        return sum(item.subtotal for item in self.items)

class ItemComprobante(db.Model):
    """Item model for individual lines in a Comprobante."""
    id = db.Column(db.Integer, primary_key=True)
    comprobante_id = db.Column(db.Integer, db.ForeignKey('comprobante.id'), nullable=False)
    descripcion = db.Column(db.String(200), nullable=False)
    cantidad = db.Column(db.Integer, default=1)
    precio_unitario = db.Column(db.Float, nullable=False)
    subtotal = db.Column(db.Float, nullable=False)

    @property
    def subtotal_calculado(self):
        return self.cantidad * self.precio_unitario
