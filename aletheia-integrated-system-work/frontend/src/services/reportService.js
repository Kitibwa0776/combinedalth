import { apiClient } from "./apiClient";

export const reportService = {
  async getAll(params = {}) {
    const query = new URLSearchParams(params).toString();
    const data = await apiClient.get(`/reports/${query ? `?${query}` : ""}`);
    return data.results || data;
  },
  upload(payload) {
    const formData = new FormData();
    Object.entries(payload).forEach(([key, value]) => {
      if (value !== undefined && value !== null && value !== "") {
        formData.append(key, value);
      }
    });
    return apiClient.post("/reports/upload/", formData);
  }
};
