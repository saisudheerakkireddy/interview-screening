import axios from "axios";
import type { InternalAxiosRequestConfig } from "axios";

const baseURL = import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000";

type AuthRole = "candidate" | "admin";

const resolveToken = (role: AuthRole | null): string => {
  if (role === "candidate") return localStorage.getItem("candidateToken") || "";
  if (role === "admin") return localStorage.getItem("adminToken") || "";
  return localStorage.getItem("candidateToken") || localStorage.getItem("adminToken") || "";
};

export const api = axios.create({
  baseURL,
});

api.interceptors.request.use((config: InternalAxiosRequestConfig) => {
  const roleHeader = config.headers?.["X-Auth-Role"];
  const role = roleHeader === "admin" || roleHeader === "candidate" ? roleHeader : null;
  const token = resolveToken(role);

  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }

  if (config.headers?.["X-Auth-Role"]) {
    delete config.headers["X-Auth-Role"];
  }

  return config;
});