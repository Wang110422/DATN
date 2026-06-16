from app.models import FrameLog
from app.repositories.frame_log_repository import FrameLogRepository


class FrameLogService:
    @staticmethod
    def get_logs_for_violation(v_id):
        logs = FrameLogRepository.get_by_violation(v_id)
        return [log.to_dict() for log in logs]

    @staticmethod
    def add_frame_log(data):
        new_f = FrameLog(
            violation_id=data.get('violation_id'),
            frame_id=data.get('frameId'),
            behavior=data.get('behavior'),
            confidence=data.get('confidence')
        )
        return  FrameLogRepository.create(new_f)

    @staticmethod
    def add_list_frame_log(data):
        frame_log_lists = []
        for frame_log in data:
            new_f = FrameLog(
                violation_id=frame_log.get('violation_id'),
                frame_id=frame_log.get('frame_id'),
                behavior=frame_log.get('behavior'),
                confidence=frame_log.get('confidence')
            )
            frame_log_lists.append(new_f)
        return  FrameLogRepository.add_list_frame_logs(frame_log_lists)

    @staticmethod
    def get_list_by_violation_id(violation_id:int):
        logs = FrameLogRepository.get_by_violation(violation_id)
        return [log.to_dict() for log in logs]
