from flask import render_template, request
from flask_login import login_required, current_user
from dashboard import dashboard_bp
from datetime import datetime
from services.comprobante_service import ComprobanteService

@dashboard_bp.route('/')
@login_required
def index():
    now = datetime.utcnow()
    usage = ComprobanteService.get_monthly_usage(current_user.id, now.year, now.month)
    return render_template('dashboard.html',
                           monthly_receipts_count=usage['used'],
                           limit=usage['limit'],
                           remaining=usage['remaining'])

@dashboard_bp.route('/resumen')
@login_required
def resumen():
    now = datetime.utcnow()
    month = request.args.get('month', default=now.month, type=int)
    year = request.args.get('year', default=now.year, type=int)

    months = {
        1: 'Enero', 2: 'Febrero', 3: 'Marzo', 4: 'Abril',
        5: 'Mayo', 6: 'Junio', 7: 'Julio', 8: 'Agosto',
        9: 'Setiembre', 10: 'Octubre', 11: 'Noviembre', 12: 'Diciembre'
    }
    years = [now.year, now.year - 1]
    summary = ComprobanteService.get_monthly_sales_summary(current_user.id, year, month)

    return render_template('resumen.html',
                           summary=summary,
                           months=months,
                           years=years,
                           selected_month=month,
                           selected_year=year)
