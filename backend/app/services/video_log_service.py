from app.models import VideoLog
from app.repositories.video_log_repository import VideoLogRepository


class VideoLogService:
    @staticmethod
    def add_video_log(data):
        new_v = VideoLog(
            violation_id=data.get('violation_id'),
            behavior=data.get('behavior'),
            start_time=data.get('start_time'),
            end_time=data.get('end_time')
        )
        return VideoLogRepository.create(new_v)

    @staticmethod
    def get_list_by_violation_id(violation_id:int):
        logs = VideoLogRepository.get_by_violation_id(violation_id)
        return [log.to_dict() for log in logs]