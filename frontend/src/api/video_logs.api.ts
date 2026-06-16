import { apiClient } from "./client";
import type { VideoLog } from "@/types/models";

export const VideoLogsApi = {
    create: async (payload: Omit<VideoLog, "id" | "room">): Promise<VideoLog> => {
        const { data } = await apiClient.post<VideoLog>("/videologs/create", payload);
        return data;
    },
    listByViolation: async (violationId: number): Promise<VideoLog[]> => {
        const { data } = await apiClient.get<VideoLog[]>(`/videologs/get_list/${violationId}`);
        return data;
    },
};