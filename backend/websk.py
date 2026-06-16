import eventlet

from app.controllers.camera_controller import camera_bp
from app.controllers.frame_log_controller import frame_bp
from app.controllers.supervisor_controller import supervisor_bp
from app.controllers.video_log_controller import video_log_bp
from app.controllers.violation_controller import violation_bp

eventlet.monkey_patch()  # BẮT BUỘC: Dòng này giúp các socket không đá nhau

from flask import Flask, request, jsonify
from flask_socketio import SocketIO
from flask_cors import CORS
import socketio as socketio_client
from werkzeug.security import generate_password_hash

from app.config.database import init_db, db
from app.controllers.room_controller import room_bp
from app.controllers.auth_controller import auth_bp
from app.models import User

app = Flask(__name__)
CORS(app)

# Khởi tạo Server với mode eventlet
socketioServer = SocketIO(app, cors_allowed_origins="*", async_mode='eventlet')

# Khởi tạo Client kết nối Colab
colab_sio = socketio_client.Client()
COLAB_URL = "https://cable-erratic-resize.ngrok-free.dev"
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+mysqlconnector://root:123456@127.0.0.1:3306/camera_check'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Khởi tạo DB và đăng ký Blueprint
init_db(app)

# with app.app_context():
#     existing_admin = User.query.filter_by(email='admin1').first()
#     if not existing_admin:
#         admin_user = User(
#             name='Admin1',
#             email='admin2@gmail.com',
#             password_hash=generate_password_hash('admin2'),
#             role='admin'
#         )
#         db.session.add(admin_user)
#         db.session.commit()
#         print('Tạo tài khoản admin mặc định: admin1 / 123456')
#     else:
#         print('Tài khoản admin1 đã tồn tại')

app.register_blueprint(frame_bp , url_prefix='/api/framelogs')
app.register_blueprint(video_log_bp , url_prefix='/api/videologs')
app.register_blueprint(violation_bp, url_prefix='/api/violations')
app.register_blueprint(room_bp, url_prefix='/api/rooms')
app.register_blueprint(camera_bp, url_prefix='/api/cameras')
app.register_blueprint(supervisor_bp, url_prefix='/api/supervisors')
app.register_blueprint(auth_bp, url_prefix='/api/auth')

@colab_sio.event
def connect():
    print("Đã nối cầu tới Google Colab thành công!")


@colab_sio.on('from_colab')
def on_colab_response(data):
    cam_id = data.get('cam_id')
    results = data.get('results')
    frame_idx = data.get('frame_idx')
    if results:
        socketioServer.emit('data_box', {
            'cam_id': cam_id,
            'frame_idx': frame_idx,
            'results': results
        }, namespace='/')
        # Lệnh sleep(0) của eventlet để đẩy gói tin đi ngay lập tức
        socketioServer.sleep(0)


@app.route('/api/send-video', methods=['POST'])
def handle_video_api():
    data = request.json
    video_name = data.get('video_name')
    cam_id = data.get('cam_id')
    if colab_sio.connected:
        colab_sio.emit("to_colab", {'video_name': video_name,'cam_id':cam_id})
        print(f"➡️ Đã chuyển lệnh API tới Colab: {video_name,cam_id}")
        return jsonify({"status": "success", "message": "Video sent to Colab"}), 200
    return jsonify({"status": "error", "message": "Colab not connected"}), 500


if __name__ == '__main__':
    try:
        colab_sio.connect(COLAB_URL)
        print("Server chạy tại http://127.0.0.1:5000")
        socketioServer.run(app, port=5000)
    except Exception as e:
        print(f" Lỗi kết nối Colab: {e}")