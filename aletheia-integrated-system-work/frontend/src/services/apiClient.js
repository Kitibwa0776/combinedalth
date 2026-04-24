const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000/api/v1";

const STORAGE_KEYS = {
  access: "aletheia_access_token",
  refresh: "aletheia_refresh_token"
};

export function getStoredTokens() {
  return {
    access: localStorage.getItem(STORAGE_KEYS.access),
    refresh: localStorage.getItem(STORAGE_KEYS.refresh)
  };
}

export function setStoredTokens({ access, refresh }) {
  if (access) localStorage.setItem(STORAGE_KEYS.access, access);
  if (refresh) localStorage.setItem(STORAGE_KEYS.refresh, refresh);
}

export function clearStoredTokens() {
  localStorage.removeItem(STORAGE_KEYS.access);
  localStorage.removeItem(STORAGE_KEYS.refresh);
}

async function request(path, options = {}) {
  const headers = new Headers(options.headers || {});
  const { access } = getStoredTokens();

  if (access && !headers.has("Authorization")) {
    headers.set("Authorization", `Bearer ${access}`);
  }

  const isFormData = options.body instanceof FormData;
  if (!isFormData && !headers.has("Content-Type") && options.body) {
    headers.set("Content-Type", "application/json");
  }

  const response = await fetch(`${API_BASE_URL}${path}`, {
    ...options,
    headers
  });

  const contentType = response.headers.get("content-type") || "";
  const data = contentType.includes("application/json")
    ? await response.json()
    : await response.text();

  if (!response.ok) {
    const message =
      data?.detail ||
      data?.error ||
      data?.message ||
      (typeof data === "string" ? data : "Request failed.");
    throw new Error(message);
  }

  return data;
}

export const apiClient = {
  get: (path) => request(path),
  post: (path, body, options = {}) =>
    request(path, { method: "POST", body: body instanceof FormData ? body : JSON.stringify(body), ...options }),
  patch: (path, body, options = {}) =>
    request(path, { method: "PATCH", body: body instanceof FormData ? body : JSON.stringify(body), ...options }),
  delete: (path) => request(path, { method: "DELETE" })
};

export { API_BASE_URL, STORAGE_KEYS };
