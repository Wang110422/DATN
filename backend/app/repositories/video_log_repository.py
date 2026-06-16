from app.config.database import db
from app.models import VideoLog


class VideoLogRepository:
    @staticmethod
    def get_by_violation_id(v_id):
        result = VideoLog.query.filter_by(violation_id=v_id).all()
        return result

    @staticmethod
    def create(data):
        db.session.add(data)
        db.session.commit()
        return data