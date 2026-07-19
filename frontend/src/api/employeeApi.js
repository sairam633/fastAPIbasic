import api from "./axiosInstance";
import { cleanParams } from "./params";

export const employeeApi = {
  getEmployees: (params) => api.get("/employees", { params: cleanParams(params) }).then((res) => res.data),
  getEmployee: (id) => api.get(`/employees/${id}`).then((res) => res.data),
  createEmployee: (data) => api.post("/employees", data).then((res) => res.data),
  updateEmployee: (id, data) => api.patch(`/employees/${id}`, data).then((res) => res.data),
  deleteEmployee: (id) => api.delete(`/employees/${id}`)
};
