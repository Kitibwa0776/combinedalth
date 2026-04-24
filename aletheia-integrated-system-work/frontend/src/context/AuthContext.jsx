import { createContext, useContext, useEffect, useMemo, useState } from "react";
import { authService } from "../services/authService";
import { getStoredTokens } from "../services/apiClient";

const AuthContext = createContext(null);

export function AuthProvider({ children }) {
  const [currentUser, setCurrentUser] = useState(null);
  const [users, setUsers] = useState([]);
  const [isBootstrapping, setIsBootstrapping] = useState(true);

  const loadUsers = async () => {
    try {
      const data = await authService.listUsers();
      setUsers(data.results || data || []);
    } catch {
      setUsers(currentUser ? [currentUser] : []);
    }
  };

  useEffect(() => {
    const init = async () => {
      const { access } = getStoredTokens();
      if (!access) {
        setIsBootstrapping(false);
        return;
      }

      try {
        const profile = await authService.getProfile();
        setCurrentUser(profile);
      } catch {
        setCurrentUser(null);
      } finally {
        setIsBootstrapping(false);
      }
    };

    init();
  }, []);

  useEffect(() => {
    if (!currentUser) {
      setUsers([]);
      return;
    }
    loadUsers();
  }, [currentUser?.id]);

  const login = async ({ email, password }) => {
    try {
      const data = await authService.login({ email, password });
      setCurrentUser(data.user);
      return { success: true, user: data.user };
    } catch (error) {
      return { success: false, message: error.message || "Login failed." };
    }
  };

  const register = async ({ name, email, company, role, password }) => {
    try {
      const data = await authService.register({ name, email, company, role, password });
      setCurrentUser(data.user);
      return { success: true, user: data.user };
    } catch (error) {
      return { success: false, message: error.message || "Registration failed." };
    }
  };

  const refreshProfile = async () => {
    const profile = await authService.getProfile();
    setCurrentUser(profile);
    return profile;
  };

  const logout = async () => {
    const { refresh } = getStoredTokens();
    await authService.logout(refresh);
    setCurrentUser(null);
    setUsers([]);
  };

  const value = useMemo(
    () => ({
      currentUser,
      users,
      isAuthenticated: Boolean(currentUser),
      isBootstrapping,
      login,
      register,
      logout,
      refreshProfile,
      loadUsers
    }),
    [currentUser, users, isBootstrapping]
  );

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}

export function useAuth() {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error("useAuth must be used within an AuthProvider.");
  }
  return context;
}
