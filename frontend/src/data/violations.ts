

import { Room } from "@/types/models";

// Frame log: chi tiết từng frame trong video
export interface FrameLog {
  id: number;
  violationId: number;
  frameId: number;
  behavior: string;
  confidence: number;     // Từ 0-1
}

// Video log: đoạn video có hành vi vi phạm
export interface VideoLog {
  id: number;
  violationId: number;
  behavior: string;
  startTime: number;
  endTime: number;
}

// Violation: bản ghi vi phạm
export interface Violation {
  id: number;
  studentId: string;
  studentName: string;
  room_name: string;
  time: string;
  reason: string;
  image: string;
  videoUrl: string;
  frameLogs: FrameLog[];
  videoLogs: VideoLog[];
  // Hydrated từ backend (join với bảng Room)
  room?: Room;
}

export const violations: Violation[] = [];
