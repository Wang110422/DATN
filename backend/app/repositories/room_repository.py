from app.config.database import db
from app.models import Supervisor, Camera, Violation, FrameLog, VideoLog
from app.models.room import Room


class RoomRepository:
    @staticmethod
    def create_room(room,supervisor_id):
        db.session.add(room)
        db.session.commit()
        print(supervisor_id)
        if supervisor_id:
            supervisor = Supervisor.query.get(supervisor_id)
            supervisor.room_id = room.id  # Gán ID phòng mới cho giám thị
            print(supervisor)
        db.session.commit()
        return room


    @staticmethod
    def update_room(room,supervisor_id):
        old_sup = Supervisor.query.filter_by(room_id=room.id).first()
        old_sup.room_id = None
        if supervisor_id == None:
            db.session.commit()
        else:
            new_sup = Supervisor.query.get(supervisor_id)
            new_sup.room_id = room.id
            db.session.commit()
        return "Cập nhật thành công", True, room

    @staticmethod
    def upadate_status(room):
        db.session.commit()
        return "Cập nhật Status thành công", True, room

    @staticmethod
    def upadate_student(room):
        db.session.commit()
        return "Cập nhật Student thành công", True, room

    @staticmethod
    def get_all_room():
        return Room.query.all()

    @staticmethod
    def get_list_room_no_cam():
        return Room.query.outerjoin(Camera, Room.id == Camera.room_id).filter(Camera.id == None).all()

    @staticmethod
    def get_room_by_id(room_id):
        return Room.query.get(room_id)

    @staticmethod
    def updata_room(room_obj):
        db.session.commit()
        return room_obj

    @staticmethod
    def delete(room):
        cameras = Camera.query.filter_by(room_id=room.id).all()
        for cam in cameras:
            db.session.delete(cam)

        violations = Violation.query.filter_by(room_id=room.id).all()
        for violation in violations:
            db.session.delete(violation)
            framelogs = FrameLog.query.filter_by(violation_id=violation.id).all()
            videologs = VideoLog.query.filter_by(violation_id=violation.id).all()
            for videolog in videologs:
                db.session.delete(videolog)
            for framelog in framelogs:
                db.session.delete(framelog)
        supervisors = Supervisor.query.filter_by(room_id=room.id).all()
        for sup in supervisors:
            sup.room_id = None
        db.session.delete(room)
        db.session.commit()