from app.models import FrameLog
from app.config.database import db


class FrameLogRepository:
    @staticmethod
    def get_by_violation(v_id):
        return FrameLog.query.filter_by(violation_id=v_id).all()

    @staticmethod
    def create(data):
        db.session.add(data)
        db.session.commit()
        return data

    @staticmethod
    def add_list_frame_logs(data):
        db.session.add_all(data)
        db.session.commit()