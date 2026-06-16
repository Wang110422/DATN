import { apiClient } from "./client";
import type { FrameLog } from "@/types/models";

export const frameLogsApi = {
    create: async (payload: Omit<FrameLog, "id" | "room">): Promise<FrameLog> => {
        const { data } = await apiClient.post<FrameLog>("/framelogs/create", payload);
        return data;
    },
    // Tạo nhiều frame_log cùng lúc
    createList: async (payloads: Omit<FrameLog, "id" | "room">[]): Promise<FrameLog[]> => {
        const { data } = await apiClient.post<FrameLog[]>("/framelogs/create_list", payloads);
        return data;
    },
    listByViolation: async (violationId: number): Promise<FrameLog[]> => {
        const { data } = await apiClient.get<FrameLog[]>(`/framelogs/get_list/${violationId}`);
        return data;
    }
};