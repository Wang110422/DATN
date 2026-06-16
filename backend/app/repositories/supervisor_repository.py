from app.config.database import db
from app.models.supervisor import Supervisor

class SupervisorRepository:
    @staticmethod
    def create(obj):
        db.session.add(obj)
        db.session.commit()
        return obj

    @staticmethod
    def get_all_supervisor():
        return Supervisor.query.all()

    @staticmethod
    def get_by_id(supervisor_id):
        return Supervisor.query.get(supervisor_id)

    @staticmethod
    def delete(supervisor):
        db.session.delete(supervisor)
        db.session.commit()
        return True