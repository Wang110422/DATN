
from flask import Blueprint, jsonify,request

from app.services.video_log_service import VideoLogService

video_log_bp = Blueprint('video_log_bp', __name__)

@video_log_bp.route('/create', methods=['POST'])
def create_video_log():
    data = request.get_json()
    result = VideoLogService.add_video_log(data)
    return jsonify(result.to_dict()), 201

@video_log_bp.route('/get_list/<int:violation_id>', methods=['GET'])
def get_list(violation_id):
    result = VideoLogService.get_list_by_violation_id(violation_id)
    return jsonify(result), 200