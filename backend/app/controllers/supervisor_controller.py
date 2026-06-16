
from flask import Blueprint, request, jsonify
from app.services.supervisor_service import SupervisorService

supervisor_bp = Blueprint('supervisor_bp', __name__)


@supervisor_bp.route('/create', methods=['POST'])
def create_supervisor():
    data = request.get_json()
    try:
        new_supervisor = SupervisorService.create_new_supervisor(data)
        print(new_supervisor)
        return jsonify({
        }), 201
    except Exception as e:
        return jsonify({"error": e}), 409

@supervisor_bp.route('/get_all',methods=['GET'])
def get_all():
    try:
        supervisor_list = SupervisorService.get_all_supervisors()
        if not supervisor_list:
            return jsonify({
                "success": True,
                "message": "Danh sách đang trống",
                "data": []
            }), 200
        return jsonify(supervisor_list)
    except Exception as e :
        return jsonify({
            "success": False,
            "message": "Có lỗi xảy ra khi lấy danh sách",
            "error": str(e)
        }), 500

@supervisor_bp.route('/delete/<int:supervisor_id>', methods=['DELETE'])
def delete_supervisor(supervisor_id):
    try:
        result = SupervisorService.delete_supervisor(supervisor_id)
        if "error" in result:
            return jsonify({
                "success": False,
                "message": result["error"]
            }), 404
        return jsonify({
            "success": True,
            "message": result["message"]
        }), 200
    except Exception as e:
        return jsonify({
            "success": False,
            "message": "Có lỗi xảy ra khi xóa supervisor",
            "error": str(e)
        }), 500