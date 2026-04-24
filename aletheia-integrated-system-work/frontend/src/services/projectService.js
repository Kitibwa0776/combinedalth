import { apiClient } from "./apiClient";

export const projectService = {
  async getAll() {
    const data = await apiClient.get("/projects/");
    return data.results || data;
  },
  getById(id) {
    return apiClient.get(`/projects/${id}/`);
  },
  create(payload) {
    return apiClient.post("/projects/", payload);
  }
};
