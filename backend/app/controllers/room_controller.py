
from flask import Blueprint, request, jsonify
from app.services.room_service import RoomService

room_bp = Blueprint('room_bp', __name__ )


@room_bp.route('/create', methods=['POST'])
def create_room():
    data = request.get_json()
    try:
        new_room = RoomService.create_new_room(data)
        return jsonify({
        }), 201
    except Exception as e:
        return jsonify({"error": e}), 409

@room_bp.route('/get_all',methods=['GET'])
def get_all():
    try:
        room_list = RoomService.get_all_rooms()
        return jsonify(room_list)
    except Exception as e :
        return jsonify({
            "success": False,
            "message": "Có lỗi xảy ra khi lấy danh sách phòng",
            "error": str(e)
        }), 500
@room_bp.route('/get_list_no_cam',methods = ['GET'])
def get_list():
    try:
        room_list = RoomService.get_list_room_no_cam()
        return jsonify(room_list)
    except Exception as e :
        return jsonify({
            "success": False,
            "message": "Có lỗi xảy ra khi lấy danh sách phòng",
            "error": str(e)
        }), 500
@room_bp.route('/delete/<int:id>', methods=['DELETE'])
def delete_room(id):
    success, message = RoomService.delete_room(id)
    if success:
        return '', 204
    else:
        return jsonify({"error": message}), 400

@room_bp.route('/update/<int:id>',methods=['PATCH'])
def update_room(id):
    data = request.get_json()
    message,success = RoomService.update_room(data,id)
    if success:
        return '', 204
    else:
        return jsonify({"error": message}), 400


@room_bp.route('/updateStatus/<int:id>',methods=['PATCH'])
def updateStatus_room(id):
    data = request.get_json()
    message,success,update_room = RoomService.update_status(data,id)
    if success:
        return '', 204
    else:
        return jsonify({"error": message}), 400

@room_bp.route('/updateStudent/<int:id>', methods=['PATCH'])
def updateStudent_room(id):
    data = request.get_json()
    message, success, update_room = RoomService.update_student(data, id)
    if success:
        return '', 204
    else:
        return jsonify({"error": message}), 400