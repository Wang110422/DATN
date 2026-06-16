from app.models.camera import Camera
from app.config.database import db
from app.models.room import Room

class  CameraRepository:
    @staticmethod
    def get_all():
        return Camera.query.all()

    @staticmethod
    def get_by_id(camera_id):
        return Camera.query.get(camera_id)

    @staticmethod
    def create(data):
        db.session.add(data)
        db.session.commit()
        return data


    @staticmethod
    def update(cam):
        room = Room.query.get(cam.room_id)
        room.status = "live"
        db.session.commit()
        return "Cập nhật thành công", True, cam

    @staticmethod
    def delete(cam):
        db.session.delete(cam)
        db.session.commit()
        return True
