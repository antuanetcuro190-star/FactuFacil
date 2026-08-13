import pytest
from models import User, Comprobante

def login(client):
    """Helper to login a test user."""
    client.post('/auth/register', data={
        'username': 'Comprobante Test',
        'email': 'comp@example.com',
        'password': 'password123',
        'confirm_password': 'password123'
    })
    return client.post('/auth/login', data={
        'email': 'comp@example.com',
        'password': 'password123'
    }, follow_redirects=True)

def test_emitir_comprobante(client, app):
    """Test receipt emission and total calculation."""
    login(client)

    response = client.post('/comprobantes/emitir', data={
        'cliente_nombre': 'Juan Perez',
        'cliente_documento': '12345678',
        'descripcion[]': ['Producto A', 'Producto B'],
        'cantidad[]': ['2', '1'],
        'precio[]': ['10.5', '20.0']
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b'emitido correctamente' in response.data

    with app.app_context():
        comp = Comprobante.query.filter_by(cliente_nombre='Juan Perez').first()
        assert comp is not None
        assert comp.numero == 1
        # 2 * 10.5 + 1 * 20.0 = 21.0 + 20.0 = 41.0
        assert comp.total == 41.0

def test_correlative_numbering(client, app):
    """Test that numbers increment correctly."""
    login(client)

    # Emit first
    client.post('/comprobantes/emitir', data={
        'cliente_nombre': 'Cliente 1',
        'cliente_documento': '001',
        'descripcion[]': ['P1'],
        'cantidad[]': ['1'],
        'precio[]': ['10']
    })

    # Emit second
    client.post('/comprobantes/emitir', data={
        'cliente_nombre': 'Cliente 2',
        'cliente_documento': '002',
        'descripcion[]': ['P2'],
        'cantidad[]': ['1'],
        'precio[]': ['20']
    })

    with app.app_context():
        c1 = Comprobante.query.filter_by(cliente_nombre='Cliente 1').first()
        c2 = Comprobante.query.filter_by(cliente_nombre='Cliente 2').first()
        assert c1.numero == 1
        assert c2.numero == 2


def test_rejected_receipts_do_not_count_toward_monthly_limit(client, app):
    """Rejected or failed transmission should not count as valid emitted receipts."""
    login(client)

    response = client.post('/comprobantes/emitir', data={
        'cliente_nombre': 'Cliente Rechazado',
        'cliente_documento': '999',
        'descripcion[]': ['Servicio rechazado'],
        'cantidad[]': ['1'],
        'precio[]': ['100'],
        'estado': 'rechazado'
    }, follow_redirects=True)

    assert response.status_code == 200

    with app.app_context():
        from services.comprobante_service import ComprobanteService
        usage = ComprobanteService.get_monthly_usage(1, 2026, 8)
        assert usage['used'] == 0
        assert usage['remaining'] == 30
