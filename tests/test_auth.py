import pytest
from models import User

def test_register(client, app):
    """Test user registration."""
    response = client.post('/auth/register', data={
        'username': 'Test Business',
        'email': 'test@example.com',
        'password': 'password123',
        'confirm_password': 'password123'
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b'Registro completo' in response.data

    with app.app_context():
        user = User.query.filter_by(email='test@example.com').first()
        assert user is not None
        assert user.nombre_negocio == 'Test Business'

def test_login_logout(client, app):
    """Test user login and logout."""
    # First register
    client.post('/auth/register', data={
        'username': 'Login Test',
        'email': 'login@example.com',
        'password': 'password123',
        'confirm_password': 'password123'
    })

    # Try login
    response = client.post('/auth/login', data={
        'email': 'login@example.com',
        'password': 'password123'
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b'Hola, Login Test' in response.data

    # Try logout
    response = client.get('/auth/logout', follow_redirects=True)
    assert response.status_code == 200
    assert b'Te has desconectado' in response.data
