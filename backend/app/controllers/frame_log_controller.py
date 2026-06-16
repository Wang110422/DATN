from flask import Blueprint, jsonify,request

from app.services.frame_log_service import FrameLogService

# FrameLog Controller
frame_bp = Blueprint('frame_bp', __name__)

@frame_bp.route('/violations/<int:v_id>/frames', methods=['GET'])
def get_frames(v_id):
    data = FrameLogService.get_logs_for_violation(v_id)
    return jsonify(data), 200

@frame_bp.route('/create', methods=['POST'])
def create_frame_log():
    data = request.get_json()
    result = FrameLogService.add_frame_log(data)
    return jsonify(result), 201

@frame_bp.route('/create_list', methods=['POST'])
def create_list_frame_logs():
    data = request.get_json()
    result = FrameLogService.add_list_frame_log(data)
    return jsonify(result), 201

@frame_bp.route('/get_list/<int:violation_id>', methods=['GET'])
def get_list(violation_id):
    result = FrameLogService.get_list_by_violation_id(violation_id)
    return jsonify(result), 200