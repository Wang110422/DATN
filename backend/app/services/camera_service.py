from app.models import Camera
from app.repositories.camera_repository import CameraRepository

class CameraService:
    @staticmethod
    def get_all_cameras():
        cameras = CameraRepository.get_all()
        result = []
        for s in cameras:
            result.append({
                "id" : s.id,
                "name": s.name,
                "room_id" : s.room_id,
                "note":s.note,
                "video":s.video
            })
        return result
    @staticmethod
    def create_camera(data):
        new_cam = Camera(
            name=data.get('name'),
            room_id=data.get('room_id'),
            note=data.get('note'),
            video=data.get('video')
        )
        return CameraRepository.create(new_cam)

    @staticmethod
    def update_camera(camera_data,id):
        camera = Camera.query.get(id)
        print(camera)
        camera.name = camera_data.get('name')
        camera.note = camera_data.get('note')
        camera.video = camera_data.get('video')
        camera.room_id = camera_data.get('room_id')
        return CameraRepository.update(camera)

    @staticmethod
    def delete_camera(camera_id):
        camera = CameraRepository.get_by_id(camera_id)
        if not camera:
            return False, "Camera không tồn tại"
        try:
            CameraRepository.delete(camera)
            return True, "Xóa camera thành công"
        except Exception as e:
            return False, f"Không thể xóa camera: {str(e)}"