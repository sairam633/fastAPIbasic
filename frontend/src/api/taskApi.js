import api from "./axiosInstance";
import { cleanParams } from "./params";

export const taskApi = {
  getTasks: (params) => api.get("/tasks", { params: cleanParams(params) }).then((res) => res.data),
  getTask: (id) => api.get(`/tasks/${id}`).then((res) => res.data),
  createTask: (data) => api.post("/tasks", data).then((res) => res.data),
  updateTask: (id, data) => api.patch(`/tasks/${id}`, data).then((res) => res.data),
  updateTaskStatus: (id, status) => api.patch(`/tasks/${id}/status`, { status }).then((res) => res.data),
  deleteTask: (id) => api.delete(`/tasks/${id}`)
};
