import { apiClient } from "./client";
import type { Room, Violation } from "@/types/models";


export const roomsApi = {

  list: async (): Promise<Room[]> => {
    const { data } = await apiClient.get<Room[]>("/rooms/get_all");
    return Array.isArray(data) ? data : [];
  },

  /**
   * GET /rooms/:id
   * Lấy chi tiết một phòng thi theo id.
   * Response: Room  (có thể kèm `violations` đã hydrate)
   */
  get: async (id: number): Promise<Room> => {
    const { data } = await apiClient.get<Room>(`/rooms/${id}`);
    return data;
  },

  /**
   * GET /rooms/:id/violations
   * Quan hệ 1-N: trả về toàn bộ vi phạm thuộc phòng này.
   * Response: Violation[]
   */
  listViolations: async (roomId: number): Promise<Violation[]> => {
    const { data } = await apiClient.get<Violation[]>(`/rooms/${roomId}/violations`);
    return Array.isArray(data) ? data : [];
  },

  /**
   * POST /rooms
   * Tạo phòng mới. FE luôn gửi status="upcoming" cho phòng vừa tạo.
   * Body: Omit<Room, "id" | "violations">
   * Response: Room (đã có id)
   */
  create: async (payload: Omit<Room, "id" | "violations">): Promise<Room> => {
    const { data } = await apiClient.post<Room>("/rooms/create", payload);
    return data;
  },

  /**
   * PATCH /rooms/:id
   * Cập nhật một phần thông tin phòng. FE dùng cho cả "sửa phòng" và
   * "đổi trạng thái" (live/ended/upcoming) khi camera được gắn / video phát hết.
   * Body: Partial<Room>
   * Response: Room
   */
  update: async (id: number, patch: Partial<Room>): Promise<Room> => {
    const { data } = await apiClient.patch<Room>(`/rooms/update/${id}`, patch);
    return data;
  },
  updateStatus: async (id: number, patch: Partial<Room>): Promise<Room> => {
    const { data } = await apiClient.patch<Room>(`/rooms/updateStatus/${id}`, patch);
    return data;
  },
  updateStudent: async (id: number, presentStudent: number): Promise<Room> => {
    const { data } = await apiClient.patch<Room>(`/rooms/updateStudent/${id}`, {
      presentStudent,
    });
    return data;
  },
  /**
   * DELETE /rooms/:id
   * Xóa phòng. Backend nên xử lý cascade hoặc trả 409 nếu phòng còn camera/violation.
   */
  remove: async (id: number): Promise<void> => {
    await apiClient.delete(`/rooms/delete/${id}`);
  },
};