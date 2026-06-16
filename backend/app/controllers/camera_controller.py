
from flask import Blueprint, jsonify, request
from app.services.camera_service import CameraService

camera_bp = Blueprint('camera_bp', __name__)

@camera_bp.route('/get_all', methods=['GET'])
def get_cameras():
    try:
        cameras = CameraService.get_all_cameras()
        return jsonify(cameras), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@camera_bp.route('/create', methods=['POST'])
def create_camera():
    try:
        data = request.get_json()
        new_cam = CameraService.create_camera(data)
        print(new_cam)
        return jsonify({"id": new_cam.id}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@camera_bp.route('/update/<int:id>',methods=['PATCH'])
def update_camera(id):
    data = request.get_json()
    message,success,update_room = CameraService.update_camera(data,id)
    if success:
        return '', 204
    else:
        return jsonify({"error": message}), 400

@camera_bp.route('/delete/<int:id>', methods=['DELETE'])
def delete_camera(id):
    success, message = CameraService.delete_camera(id)
    if success:
        return '', 204
    else:
        return jsonify({"error": message}), 400