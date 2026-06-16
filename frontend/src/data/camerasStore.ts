import { useEffect, useState } from "react";
import { camerasApi, roomsApi } from "@/api";
import type { Camera, Room } from "@/types/models";

export interface CameraData extends Omit<Camera, "room_id"> {
    room_id: number;
    roomId: number;
    roomName: string;
    room: string;
    className: string;
    students: number;
    present: number;
    absent: number;
    floor: string;
    building: string;
    supervisor_id: number | null;
    supervisor_name: string;
    startTime: string;
    endTime: string;
    image: string;
    roomStatus: string;
}

let store: CameraData[] = [];
let rawCameras: Camera[] = [];
const listeners = new Set<() => void>();
const emit = () => listeners.forEach((l) => l());

/**
 * BACKEND CALL: GET /cameras + GET /rooms
 * Tải lại toàn bộ danh sách camera, ghép thông tin phòng
 */
const refresh = async () => {
    try {
        const [cams, rooms] = await Promise.all([camerasApi.list(), roomsApi.list()]);
        rawCameras = cams;
        const roomMap = new Map(rooms.map((r: Room) => [r.id, r]));
        store = cams.map((c) => {
            const room = roomMap.get(c.room_id);
            return {
                ...c,
                roomId: c.room_id,
                roomName: room?.name ?? "Unknown",
                room: room?.name ?? "Unknown",
                className: room?.class_name ?? "",
                students: room?.total_students ?? 0,
                present: room?.present ?? 0,
                absent: room?.absent ?? 0,
                floor: room?.floor ?? "",
                building: room?.building ?? "",
                supervisor_id: room?.supervisor_id ?? null,
                supervisor_name: room?.supervisor_name ?? "",
                startTime: room?.startTime ?? "",
                endTime: room?.endTime ?? "",
                image: "",
                roomStatus: room?.status ?? "unknown",
            };
        });
        emit();
    } catch (err) {
        console.error("Failed to load cameras", err);
    }
};

export const refreshCameras = refresh;

// Initial fetch
refresh();

export const getCameras = () => store;
export const getRawCameras = () => rawCameras;

/**
 * Tạo camera mới
 * BACKEND CALL: POST /cameras
 */
export const addCamera = async (payload: Omit<Camera, "id">) => {
    try {
        const created = await camerasApi.create(payload);
        store = [...store, created];
        rawCameras = [...rawCameras, created];
        emit();
        await refresh();
        return created;
    } catch (err) {
        console.error("addCamera failed", err);
        throw err;
    }
};

/**
 * Cập nhật camera
 * BACKEND CALL: PATCH /cameras/:id
 */
export const updateCamera = async (id: number, patch: Partial<Omit<Camera, "id">>) => {
    try {
        const oldStore = store;
        const updated = await camerasApi.update(id, patch);
        store = store.map((c) => (c.id === id ? { ...c, ...updated } : c));
        rawCameras = rawCameras.map((c) => (c.id === id ? updated : c));
        emit();
        await refresh();
        return updated;
    } catch (err) {
        console.error("updateCamera failed", err);
        throw err;
    }
};

/**
 * Xóa camera
 * BACKEND CALL: DELETE /cameras/:id
 */
export const removeCamera = async (id: number) => {
    const oldStore = store;
    const oldRaw = rawCameras;
    store = store.filter((c) => c.id !== id);
    rawCameras = rawCameras.filter((c) => c.id !== id);
    emit();
    try {
        await camerasApi.remove(id);
        await refresh();
    } catch (err) {
        // Rollback on error
        store = oldStore;
        rawCameras = oldRaw;
        emit();
        console.error("removeCamera failed", err);
        throw err;
    }
};

export const useCamerasStore = (): CameraData[] => {
    const [, setTick] = useState(0);
    useEffect(() => {
        const fn = () => setTick((t) => t + 1);
        listeners.add(fn);
        return () => {
            listeners.delete(fn);
        };
    }, []);
    return store;
};
