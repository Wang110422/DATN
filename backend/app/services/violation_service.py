from datetime import datetime

from app.models import Violation, FrameLog, VideoLog
from app.repositories.room_repository import RoomRepository
from app.repositories.violation_repository import ViolationRepository
from app.config.database import db


class ViolationService:
    @staticmethod
    def get_violations_by_room(room_id):
        violations = ViolationRepository.get_by_room(room_id)
        return [v.to_dict() for v in violations]
    @staticmethod
    def get_all_violations():
        violations = ViolationRepository.get_all()
        result = []
        for s in violations:
            room = RoomRepository.get_room_by_id(s.room_id)
            result.append({
                "id" : s.id,
                "student_id": s.student_id,
                "student_name" : s.student_name,
                "room_id":s.room_id,
                "time":s.time,
                "reason": s.reason,
                "image": s.image,
                "video_url": s.video_url,
                "room": {
                    "id": room.id,
                    "name": room.room_name,
                    "class_name": room.class_name,
                    "floor": room.floor,
                    "building": room.building,
                    "total_students": room.total_students,
                    "present": room.present_students,
                    "absent": room.absent_students,
                    "status": room.status,
                    "startTime": room.start_time.isoformat() if room.start_time else "",
                    "endTime": room.end_time.isoformat() if room.end_time else "",
                    "cam_id": room.camera.id if room.camera else None,
                    "supervisor_name": room.supervisor.name if room.supervisor else "Chưa phân công"
                } if room else None
            })
        return result

    @staticmethod
    def create_violation(data):
        time_str = data.get('time')
        dt = datetime.fromisoformat(time_str.replace("Z", "+00:00"))
        formatted_time = dt.strftime("%Y-%m-%d %H:%M:%S")

        new_violation = Violation(
            student_id = data.get('student_id'),
            student_name = data.get('student_name'),
            room_id = data.get('room_id'),
            time = formatted_time,
            reason = data.get('reason'),
            image = data.get('image'),
            video_url = data.get('video_url')
        )
        return ViolationRepository.create(new_violation)


