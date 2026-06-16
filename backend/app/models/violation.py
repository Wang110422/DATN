from app.config.database import db


class Violation(db.Model):
    __tablename__ = 'violations'
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.String(50), nullable=False)
    student_name = db.Column(db.String(100), nullable=False)
    room_id = db.Column(db.Integer, db.ForeignKey('rooms.id'), nullable=False)
    time = db.Column(db.DateTime)
    reason = db.Column(db.String(255))
    image = db.Column(db.String(255))
    video_url = db.Column(db.String(255))

    # Relationships
    frame_logs = db.relationship('FrameLog', backref='violation', lazy=True, cascade="all, delete-orphan")
    video_logs = db.relationship('VideoLog', backref='violation', lazy=True, cascade="all, delete-orphan")
