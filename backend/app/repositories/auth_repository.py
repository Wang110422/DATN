from app.models.user import User

class AuthRepository:
    @staticmethod
    def get_user_by_email(email: str):
        return User.query.filter_by(email=email).first()
