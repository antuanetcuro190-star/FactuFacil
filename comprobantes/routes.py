from flask import render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from comprobantes import comprobantes_bp
from services.comprobante_service import ComprobanteService
from services.historial_service import HistorialService

@comprobantes_bp.route('/emitir', methods=['GET', 'POST'])
@login_required
def emitir():
    """Handle receipt emission."""
    if request.method == 'POST':
        cliente_nombre = request.form.get('cliente_nombre')
        cliente_documento = request.form.get('cliente_documento')

        descripciones = request.form.getlist('descripcion[]')
        cantidades = request.form.getlist('cantidad[]')
        precios = request.form.getlist('precio[]')

        items = []
        for descripcion, cantidad, precio in zip(descripciones, cantidades, precios):
            items.append({
                'descripcion': descripcion,
                'cantidad': cantidad,
                'precio_unitario': precio
            })

        estado = request.form.get('estado', 'emitido')

        try:
            comprobante = ComprobanteService.create_comprobante(
                user_id=current_user.id,
                serie='B001',
                cliente_nombre=cliente_nombre,
                cliente_documento=cliente_documento,
                items_data=items,
                estado=estado
            )
        except ValueError as exc:
            flash(str(exc), 'danger')
            return redirect(url_for('comprobantes.emitir'))
        except Exception:
            flash('Error al emitir el comprobante. Inténtalo nuevamente.', 'danger')
            return redirect(url_for('comprobantes.emitir'))

        flash(f'Comprobante {comprobante.serie}-{comprobante.numero:06d} emitido correctamente.', 'success')
        return redirect(url_for('comprobantes.detalle', id=comprobante.id))

    return render_template('emitir.html')

@comprobantes_bp.route('/historial')
@login_required
def historial():
    """View receipt history for the logged-in user."""
    comprobantes = HistorialService.list_user_comprobantes(current_user.id)
    return render_template('historial.html', comprobantes=comprobantes)

@comprobantes_bp.route('/detalle/<int:id>')
@login_required
def detalle(id):
    """View details of a specific receipt."""
    comprobante = HistorialService.get_comprobante_detail(current_user.id, id)
    if comprobante is None:
        return render_template('404.html'), 404
    return render_template('detalle.html', comprobante=comprobante)
