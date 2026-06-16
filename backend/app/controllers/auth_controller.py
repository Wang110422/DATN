from flask import Blueprint, jsonify, request

from app.services.auth_service import AuthService

auth_bp = Blueprint('auth_bp', __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json() or {}
    email = data.get('email')
    password = data.get('password')

    try:
        auth_result = AuthService.login(email, password)
        print(auth_result)
        return jsonify(auth_result), 200

    except ValueError as err:
        return jsonify({
            'success': False,
            'message': str(err),
        }), 401

    except Exception as err:
        return jsonify({
            'success': False,
            'message': 'Lỗi máy chủ khi đăng nhập',
            'error': str(err),
        }), 500
