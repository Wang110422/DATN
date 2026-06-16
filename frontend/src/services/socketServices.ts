import { io, Socket } from "socket.io-client";
import axios from "axios";

const SOCKET_URL = import.meta.env.VITE_SOCKET_URL || "http://localhost:5000";
const HTTP_URL = import.meta.env.VITE_BACKEND_HTTP_URL || SOCKET_URL;

class SocketService {
  private socket: Socket | null = null;
  private refCount = 0;

  connect(): Socket {
    if (!this.socket || this.socket.disconnected) {
      this.socket = io(SOCKET_URL, {
        transports: ["websocket"],
        autoConnect: true,
        reconnection: true,
      });
    }
    this.refCount += 1;
    return this.socket;
  }

  release() {
    this.refCount = Math.max(0, this.refCount - 1);
    if (this.refCount === 0 && this.socket) {
      this.socket.removeAllListeners();
      this.socket.disconnect();
      this.socket = null;
    }
  }

  disconnect() {
    this.refCount = 0;
    if (this.socket) {
      this.socket.removeAllListeners();
      this.socket.disconnect();
      this.socket = null;
    }
  }

  getSocket() {
    return this.socket;
  }

  async sendVideo(video_name: string, cam_id: number) {
    try {
      await axios.post(`${HTTP_URL}/api/send-video`, { video_name, cam_id });
    } catch (err) {
      console.error("[sendVideo] failed", err);
    }
  }
}

export const socketService = new SocketService();