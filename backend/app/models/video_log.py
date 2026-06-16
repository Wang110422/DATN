
from app.config.database import db

class VideoLog(db.Model):
    __tablename__ = 'video_logs'
    id = db.Column(db.Integer, primary_key=True)
    violation_id = db.Column(db.Integer, db.ForeignKey('violations.id'), nullable=False)
    behavior = db.Column(db.String(100))
    start_time = db.Column(db.Float)
    end_time = db.Column(db.Float)

    def to_dict(self):
        return {
            "id": self.id,
            "violation_id": self.violation_id,
            "behavior": self.behavior,
            "start_time": self.start_time,
            "end_time": self.end_time
        }