import { apiClient } from "./apiClient";

export const complianceService = {
  async getAll(params = {}) {
    const query = new URLSearchParams(params).toString();
    const data = await apiClient.get(`/compliance/results/${query ? `?${query}` : ""}`);
    return data.results || data;
  },
  getById(id) {
    return apiClient.get(`/compliance/results/${id}/`);
  },
  analyzeReport(report_id, parc_version = "2023") {
    return apiClient.post("/compliance/results/analyze-report/", { report_id, parc_version });
  }
};
