import { apiClient } from "./apiClient";

export const workspaceService = {
  getDashboard() {
    return apiClient.get("/workspace/dashboard/");
  },
  getAnalytics() {
    return apiClient.get("/workspace/analytics/");
  },
  async getTeam() {
    const data = await apiClient.get("/workspace/team/");
    return data.results || data;
  },
  async getNotifications() {
    const data = await apiClient.get("/workspace/notifications/");
    return data.results || data;
  },
  markNotificationRead(id) {
    return apiClient.post(`/workspace/notifications/${id}/mark-read/`, {});
  },
  async getHelpArticles() {
    const data = await apiClient.get("/workspace/help-articles/");
    return data.results || data;
  },
  getSettings() {
    return apiClient.get("/workspace/settings/");
  },
  updateSettings(payload) {
    return apiClient.patch("/workspace/settings/", payload);
  }
};
