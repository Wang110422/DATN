from app.models import Supervisor
from app.repositories.supervisor_repository import SupervisorRepository

class SupervisorService:
    @staticmethod
    def create_new_supervisor(supervisor_data):

        try:
            new_supervisor = Supervisor(
                name=supervisor_data.get('name'),
                email=supervisor_data.get('email'),
                phone=supervisor_data.get('phone'),
                gender=supervisor_data.get('gender'),
                dob=supervisor_data.get('dob'),
                address=supervisor_data.get('address'),
                department=supervisor_data.get('department'),
                room_id = supervisor_data.get('room_id')
            )
            return SupervisorRepository.create(new_supervisor)
        except Exception as e:
            # Có thể log lỗi tại đây
            return {"error": str(e)}

    @staticmethod
    def get_all_supervisors():

        supervisors = SupervisorRepository.get_all_supervisor()
        result = []
        for s in supervisors:
            result.append({
                "id": s.id,
                "name": s.name,
                "email": s.email,
                "phone": s.phone,
                "gender": s.gender,
                "dob": s.dob,
                "address": s.address,
                "department": s.department,
                "assignedRoom": s.room.room_name if s.room else None
            })  
        return result

    @staticmethod
    def delete_supervisor(supervisor_id):
        try:
            supervisor = SupervisorRepository.get_by_id(supervisor_id)
            if not supervisor:
                raise ValueError("Supervisor không tồn tại")
            
            SupervisorRepository.delete(supervisor)
            return {"message": "Xóa supervisor thành công"}
        except Exception as e:
            return {"error": str(e)}
