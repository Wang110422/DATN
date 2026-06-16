import datetime

import jwt
from jwt.jwk import jwk_from_dict
from werkzeug.security import check_password_hash

from app.config.auth import JWT_ALGORITHM, JWT_EXP_DELTA_SECONDS, JWT_SECRET
from app.repositories.auth_repository import AuthRepository

class AuthService:
    @staticmethod
    def login(email: str, password: str):
        if not email or not password:
            raise ValueError('Email và mật khẩu là bắt buộc')

        user = AuthRepository.get_user_by_email(email)
        if user is None:
            raise ValueError('Email hoặc mật khẩu không đúng')

        if not check_password_hash(user.password_hash, password):
            raise ValueError('Email hoặc mật khẩu không đúng')

        payload = {
            'sub': user.id,
            'email': user.email,
            'role': user.role,
            'exp': int((datetime.datetime.utcnow() + datetime.timedelta(seconds=JWT_EXP_DELTA_SECONDS)).timestamp()),
        }

        jwk_key = jwk_from_dict({
            'kty': 'oct',
            'k': JWT_SECRET,
        })
        token = jwt.JWT().encode(payload, jwk_key, alg=JWT_ALGORITHM)

        return {
            'token': token,
            'user': user.to_dict(),
        }
