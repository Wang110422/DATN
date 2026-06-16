
export type RoomStatus = "live" | "ended" | "upcoming";
export interface Room {
  id: number;
  name: string;            // VD: "Phòng 101"
  class_name: string;      // VD: "12A1"
  floor: string;           // VD: "Tầng 1"
  building: string;        // VD: "Nhà A"
  total_students: number;
  present: number;
  absent: number;
  status: RoomStatus;      // mặc định "upcoming" khi tạo mới
  startTime: string;       // ISO 8601
  endTime: string;         // ISO 8601
  cam_id: number | null;   // FK → Camera.id (1-1) — null khi chưa có cam
  supervisor_name: string;      // tên giám thị (rút gọn cho hiển thị)
  supervisor_id: number
  violations?: Violation[];
}

export interface Camera {
  id: number;
  name: string;
  room_id: number;
  note: string;
  video: string;
  room?: Room;
}

export interface FrameLog {
  id: number;
  violation_id: number;
  frame_id: number;
  behavior: string;
  confidence: number;
}

export interface VideoLog {
  id: number;
  behavior: string;
  violation_id: number;
  start_time: number;
  end_time: number;
}


export interface Violation {
  id: number;
  student_id: string;
  student_name: string;
  room_id: number;
  time: string;
  reason: string;
  image: string;
  video_url: string;
  // Hydrated:
  room?: Room;
}

export interface Supervisor {
  id: number;
  name: string;
  email: string;
  phone: string;
  gender: "Nam" | "Nữ";
  dob: string;
  address: string;
  department: string;
  assignedRoom: string | null;
}
