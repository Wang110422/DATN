from app.config.database import db


class FrameLog(db.Model):
    __tablename__ = 'frame_logs'
    id = db.Column(db.Integer, primary_key=True)
    violation_id = db.Column(db.Integer, db.ForeignKey('violations.id'), nullable=False)
    frame_id = db.Column(db.Integer, nullable=False)
    behavior = db.Column(db.String(100))
    confidence = db.Column(db.Float)

    def to_dict(self):
        return {
            "id": self.id,
            "violation_id": self.violation_id,
            "frame_id": self.frame_id,
            "behavior": self.behavior,
            "confidence": self.confidence
        }