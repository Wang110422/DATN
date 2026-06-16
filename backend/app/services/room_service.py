from app.repositories.room_repository import RoomRepository
from app.models.room import Room
from app.config.database import db

class RoomService:
    @staticmethod
    def create_new_room(room_data):
        try:
            new_room = Room(
                room_name=room_data.get('name'),
                class_name=room_data.get('class_name'),
                floor=room_data.get('floor'),
                building=room_data.get('building'),
                total_students=int(room_data.get('total_students') or 0),
                present_students=int(room_data.get('present_students') or 0),
                absent_students=int(room_data.get('absent_students') or 0),
                start_time = room_data.get("startTime"),
                end_time = room_data.get("endTime"),
                status="upcoming"
            )
            supervisor_id = room_data.get("supervisor_id")
            return  RoomRepository.create_room(new_room,supervisor_id)

        except Exception as e:
            return e

    @staticmethod
    def update_room(room_data,room_id):
        room = Room.query.get(room_id)
        room.room_name = room_data.get('name')
        room.class_name = room_data.get('class_name')
        room.floor = room_data.get('floor')
        room.building = room_data.get('building')
        room.total_students = room_data.get('total_students')
        room.start_time = room_data.get('startTime')
        room.end_time = room_data.get('endTime')
        supervisor_id = room_data.get('supervisor_id')
        return RoomRepository.update_room(room,supervisor_id)
    @staticmethod
    def get_all_rooms():
        rooms = RoomRepository.get_all_room()
        result = []
        for r in rooms:
            result.append({
                "id": r.id,
                "name": r.room_name,
                "class_name": r.class_name,
                "floor": r.floor,
                "building": r.building,
                "total_students": r.total_students,
                "present": r.present_students,
                "absent": r.absent_students,
                "status": r.status,
                "startTime": r.start_time,
                "endTime": r.end_time,
                "cam_id": r.camera.id if r.camera else None,
                "supervisor_name": r.supervisor.name if r.supervisor else "Chưa phân công",
                "supervisor_id": r.supervisor.id if r.supervisor else ""
            })
        return result

    @staticmethod
    def get_list_room_no_cam():
        rooms = RoomRepository.get_list_room_no_cam()
        result = []
        for r in rooms:
            result.append({
                "id": r.id,
                "name": r.room_name,
                "class_name": r.class_name,
                "floor": r.floor,
                "building": r.building,
                "total_students": r.total_students,
                "present": r.present_students,
                "absent": r.absent_students,
                "status": r.status,
                "startTime": r.start_time.isoformat() if r.start_time else "",
                "endTime": r.end_time.isoformat() if r.end_time else "",
                "cam_id": r.camera.id if r.camera else None,
                "supervisor_name": r.supervisor.name if r.supervisor else "Chưa phân công",
                "supervisor_id": r.supervisor.id if r.supervisor else ""
            })
        return result
    @staticmethod
    def delete_room(room_id):
        room = RoomRepository.get_room_by_id(room_id)
        if not room:
            return False, "Phòng không tồn tại"
        try:
            RoomRepository.delete(room)
            return True, "Xóa phòng thành công"
        except Exception as e:
            return False, f"Không thể xóa phòng do có dữ liệu liên quan: {str(e)}"


    @staticmethod
    def update_status(room_data,room_id):
        room = Room.query.get(room_id)
        room.status = room_data.get("status")
        return RoomRepository.upadate_status(room)

    @staticmethod
    def update_student(room_data, room_id):
        room = Room.query.get(room_id)
        room.present_students = room_data.get("presentStudent")
        room.absent_students = room.total_students-room.present_students
        return RoomRepository.upadate_status(room)
