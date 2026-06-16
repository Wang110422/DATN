from app.config.database import db


class Camera(db.Model):
    __tablename__ = 'cameras'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    room_id = db.Column(db.Integer, db.ForeignKey('rooms.id'), unique=True, nullable=False)
    note = db.Column(db.Text, nullable=True)
    video = db.Column(db.String(255), nullable=True)

    # Quan hệ 1-1 với Room
    room = db.relationship("Room", back_populates="camera")
