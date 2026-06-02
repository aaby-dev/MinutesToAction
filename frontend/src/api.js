import axios from "axios";

const api = axios.create({ baseURL: "http://localhost:8000" });

export const createMeeting = (data) => api.post("/api/meetings", data);
export const getMeeting = (id) => api.get(`/api/meetings/${id}`);
export const extractItems = (meetingId) => api.post(`/api/meetings/${meetingId}/extract`);

export const createActionItem = (data) => api.post("/api/action-items", data);
export const listActionItems = (params) => api.get("/api/action-items", { params });
export const updateActionItem = (id, data) => api.patch(`/api/action-items/${id}`, data);
export const deleteActionItem = (id) => api.delete(`/api/action-items/${id}`);
