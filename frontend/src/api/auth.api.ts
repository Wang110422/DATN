import { apiClient } from "@/api/client";

export interface AuthUser {
    id: number;
    name: string;
    email: string;
    role?: string;
}

export interface LoginResponse {
    token: string;
    user: AuthUser;
}

export const login = async (email: string, password: string) => {
    const { data } = await apiClient.post<LoginResponse>("/auth/login", {
        email,
        password,
    });
    return data;
};
