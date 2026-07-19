import api from "./axiosInstance";
import { cleanParams } from "./params";

export const projectApi = {
  getProjects: (params) => api.get("/projects", { params: cleanParams(params) }).then((res) => res.data),
  getProject: (id) => api.get(`/projects/${id}`).then((res) => res.data),
  getProjectTasks: (id, params) => api.get(`/projects/${id}/tasks`, { params: cleanParams(params) }).then((res) => res.data),
  createProject: (data) => api.post("/projects", data).then((res) => res.data),
  updateProject: (id, data) => api.patch(`/projects/${id}`, data).then((res) => res.data),
  deleteProject: (id) => api.delete(`/projects/${id}`)
};
