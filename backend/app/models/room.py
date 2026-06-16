
from app.config.database import db


class Room(db.Model):
    __tablename__ = 'rooms'
    id = db.Column(db.Integer, primary_key=True)
    room_name = db.Column(db.String(50), unique=True)  # Ví dụ: "Phòng 101"
    class_name = db.Column(db.String(50))
    floor = db.Column(db.String(20))
    building = db.Column(db.String(20))
    total_students = db.Column(db.Integer, default=30)
    present_students = db.Column(db.Integer,default = 0)
    absent_students = db.Column(db.Integer,default=0)
    start_time = db.Column(db.DateTime)
    end_time = db.Column(db.DateTime)
    status = db.Column(db.String(10))
    # Quan hệ 1-1 với Giám thị
    supervisor = db.relationship('Supervisor', back_populates='room',uselist=False)
    # Quan hệ 1-1 với Camera
    camera = db.relationship('Camera', back_populates='room',uselist=False)
    # 1 Room có nhiều Vi phạm
    violations = db.relationship('Violation', backref='room_info', lazy=True)