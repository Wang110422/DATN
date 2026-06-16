from app.config.database import db

class Supervisor(db.Model):
    __tablename__ = 'supervisors' # Tên bảng phải khớp với ForeignKey ở bảng Room

    id = db.Column(db.Integer, primary_key=True) # Tương ứng id: number
    name = db.Column(db.String(100), nullable=False) # Tương ứng name: string
    email = db.Column(db.String(100), unique=True) # Tương ứng email: string
    phone = db.Column(db.String(20)) # Tương ứng phone: string
    gender = db.Column(db.String(10)) # Tương ứng gender: "Nam" | "Nữ"
    dob = db.Column(db.String(20)) # Tương ứng dob: string (Date of Birth)
    address = db.Column(db.String(200)) # Tương ứng address: string
    department = db.Column(db.String(100)) # Tương ứng department: string

    # Quan hệ 1-1 ngược lại với Room
    # back_populates='supervisor' trỏ tới thuộc tính 'supervisor' trong class Room
    room = db.relationship('Room', back_populates='supervisor')
    room_id = db.Column(db.Integer, db.ForeignKey('rooms.id'), unique=True, nullable=True)
