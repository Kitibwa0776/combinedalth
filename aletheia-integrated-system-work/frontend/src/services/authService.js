import { apiClient, clearStoredTokens, setStoredTokens } from "./apiClient";

export const authService = {
  async login({ email, password }) {
    const data = await apiClient.post("/auth/login/", { email, password });
    setStoredTokens({ access: data.access, refresh: data.refresh });
    return data;
  },

  async register({ name, email, company, role, password }) {
    const parts = name.trim().split(/\s+/);
    const first_name = parts.shift() || "User";
    const last_name = parts.join(" ") || "Account";
    const username = email.split("@")[0].replace(/[^a-zA-Z0-9_]/g, "_");

    const data = await apiClient.post("/auth/register/", {
      email,
      username,
      first_name,
      last_name,
      company,
      role,
      password,
      password_confirm: password
    });
    setStoredTokens({ access: data.access, refresh: data.refresh });
    return data;
  },

  getProfile() {
    return apiClient.get("/auth/profile/");
  },

  updateProfile(payload) {
    return apiClient.patch("/auth/profile/", payload);
  },

  listUsers() {
    return apiClient.get("/auth/users/");
  },

  requestPasswordReset(email) {
    return apiClient.post("/auth/password/reset-request/", { email });
  },

  changePassword(payload) {
    return apiClient.post("/auth/password/change/", payload);
  },

  async logout(refresh) {
    try {
      if (refresh) {
        await apiClient.post("/auth/logout/", { refresh });
      }
    } finally {
      clearStoredTokens();
    }
  }
};
