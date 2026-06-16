from app.config.database import db
from app.models import Violation, VideoLog, FrameLog


class ViolationRepository:
    @staticmethod
    def get_by_room(room_id):
        return Violation.query.filter_by(room_id=room_id).all()

    @staticmethod
    def get_by_id(v_id):
        return Violation.query.get(v_id)

    @staticmethod
    def get_all():
        return Violation.query.all()

    @staticmethod
    def create(data):
        db.session.add(data)
        db.session.commit()
        return data