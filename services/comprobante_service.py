from datetime import datetime
from flask import current_app
from sqlalchemy import func
from extensions import db
from models import Comprobante, ItemComprobante

class ComprobanteService:
    @staticmethod
    def get_monthly_limit():
        return current_app.config.get('MONTHLY_RECEIPT_LIMIT', 30)

    @staticmethod
    def get_next_number_for_user(user_id, serie='B001'):
        ultimo_numero = db.session.query(func.max(Comprobante.numero)).filter(
            Comprobante.usuario_id == user_id,
            Comprobante.serie == serie
        ).scalar() or 0
        return ultimo_numero + 1

    @staticmethod
    def create_comprobante(user_id, serie, cliente_nombre, cliente_documento, items_data, estado='emitido'):
        if not cliente_nombre or not cliente_documento:
            raise ValueError('El cliente es obligatorio.')

        if not items_data or len(items_data) == 0:
            raise ValueError('Debe agregar al menos un item para emitir el comprobante.')

        if estado not in ('emitido', 'rechazado', 'fallido'):
            estado = 'emitido'

        # Validate monthly limit only for valid emitted receipts
        from datetime import date
        today = date.today()
        monthly_count = db.session.query(Comprobante).filter(
            Comprobante.usuario_id == user_id,
            Comprobante.estado == 'emitido',
            func.strftime('%Y', Comprobante.emitido_en) == str(today.year),
            func.strftime('%m', Comprobante.emitido_en) == f'{today.month:02d}'
        ).count()

        monthly_limit = ComprobanteService.get_monthly_limit()
        if monthly_count >= monthly_limit:
            raise ValueError(f'Se alcanzó el límite de {monthly_limit} comprobantes para este mes.')


        numero = ComprobanteService.get_next_number_for_user(user_id, serie)
        comprobante = Comprobante(
            usuario_id=user_id,
            serie=serie,
            numero=numero,
            cliente_nombre=cliente_nombre.strip(),
            cliente_documento=cliente_documento.strip(),
            estado=estado,
            emitido_en=datetime.utcnow()
        )

        total = 0.0
        for item_data in items_data:
            descripcion = item_data.get('descripcion', '').strip()
            try:
                cantidad = int(item_data.get('cantidad', 0))
                precio_unitario = float(item_data.get('precio_unitario', 0.0))
            except (TypeError, ValueError):
                raise ValueError('Cantidad y precio deben ser números válidos.')

            if cantidad < 1:
                raise ValueError('Cantidad debe ser al menos 1.')
            if precio_unitario < 0:
                raise ValueError('Precio unitario no puede ser negativo.')
            if not descripcion:
                raise ValueError('Cada item debe tener descripción.')

            subtotal = cantidad * precio_unitario
            item = ItemComprobante(
                descripcion=descripcion,
                cantidad=cantidad,
                precio_unitario=precio_unitario,
                subtotal=subtotal
            )
            comprobante.items.append(item)
            total += subtotal

        comprobante.total = total
        db.session.add(comprobante)
        try:
            db.session.commit()
        except Exception:
            db.session.rollback()
            raise

        return comprobante

    @staticmethod
    def get_monthly_usage(user_id, year, month):
        cantidad = db.session.query(Comprobante).filter(
            Comprobante.usuario_id == user_id,
            Comprobante.estado == 'emitido',
            func.strftime('%Y', Comprobante.emitido_en) == str(year),
            func.strftime('%m', Comprobante.emitido_en) == f'{month:02d}'
        ).count()
        monthly_limit = ComprobanteService.get_monthly_limit()
        return {
            'used': cantidad,
            'limit': monthly_limit,
            'remaining': max(0, monthly_limit - cantidad)
        }

    @staticmethod
    def get_monthly_sales_summary(user_id, year, month):
        total_ventas = db.session.query(func.coalesce(func.sum(Comprobante.total), 0.0)).filter(
            Comprobante.usuario_id == user_id,
            Comprobante.estado == 'emitido',
            func.strftime('%Y', Comprobante.emitido_en) == str(year),
            func.strftime('%m', Comprobante.emitido_en) == f'{month:02d}'
        ).scalar() or 0.0
        cantidad = db.session.query(Comprobante).filter(
            Comprobante.usuario_id == user_id,
            Comprobante.estado == 'emitido',
            func.strftime('%Y', Comprobante.emitido_en) == str(year),
            func.strftime('%m', Comprobante.emitido_en) == f'{month:02d}'
        ).count()
        return {
            'month': month,
            'year': year,
            'count': cantidad,
            'total_sales': float(total_ventas)
        }


