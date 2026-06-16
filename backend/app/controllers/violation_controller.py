from flask import Blueprint, jsonify, request

from app.models import Violation
from app.services.violation_service import ViolationService

violation_bp = Blueprint('violation_bp', __name__)

@violation_bp.route('/get_all', methods=['GET'])
def get_violations():
    try:
        violations = ViolationService.get_all_violations()
        return jsonify(violations), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@violation_bp.route('/<int:id>', methods=['GET'])
def get_violation_detail(id):
    v = Violation.query.get(id)
    return jsonify(v.to_dict()) if v else (jsonify({"error": "Not found"}), 404)


@violation_bp.route('/create', methods=['POST'])
def create_violation():
    try:
        data = request.get_json()
        result = ViolationService.create_violation(data)
        return jsonify({"id":result.id}), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 500