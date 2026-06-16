import { apiClient } from "./client";
import type { Camera } from "@/types/models";

/**
 * Cameras API — axios thuần. Camera KHÔNG có trường status; trạng thái nằm trên Room.
 */
export const camerasApi = {
  /**
   * GET /cameras
   * Lấy danh sách camera. BE nên hydrate `room` để FE không phải join thủ công.
   * Response: Camera[]
   */
  list: async (): Promise<Camera[]> => {
    const { data } = await apiClient.get<Camera[]>("/cameras/get_all");
    return Array.isArray(data) ? data : [];
  },

  /**
   * GET /cameras/:id
   * Response: Camera
   */
  get: async (id: number): Promise<Camera> => {
    const { data } = await apiClient.get<Camera>(`/cameras/get_all/${id}`);
    return { ...data, id: data.id };
  },


  create: async (payload: Omit<Camera, "id" | "room">): Promise<Camera> => {
    const { data } = await apiClient.post<Camera>("/cameras/create", payload);
    return data;
  },

  /**
   * PATCH /cameras/:id
   * Body: Partial<Omit<Camera, "id" | "room">>
   * Response: Camera
   */
  update: async (id: number, patch: Partial<Omit<Camera, "id" | "room">>): Promise<Camera> => {
    const { data } = await apiClient.patch<Camera>(`/cameras/update/${id}`, patch);
    return data;
  },

  /**
   * DELETE /cameras/:id
   */
  remove: async (id: number): Promise<void> => {
    await apiClient.delete(`/cameras/delete/${id}`);
  },

  /**
   * POST /cameras/:id/video  (multipart/form-data, field "video")
   * Upload file video cho camera; backend trả url đã lưu.
   * Response: { url: string }
   */
  uploadVideo: async (id: number, file: File): Promise<{ url: string }> => {
    const form = new FormData();
    form.append("video", file);
    const { data } = await apiClient.post<{ url: string }>(`/cameras/update/${id}/video`, form, {
      headers: { "Content-Type": "multipart/form-data" },
    });
    return data;
  },
};