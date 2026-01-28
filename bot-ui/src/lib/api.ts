import axios from "axios";
import { AuditResult } from "./types";

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export const auditApi = {
  auditPage: async (url: string): Promise<AuditResult> => {
    const response = await axios.post(`${API_URL}/audit`, { url });
    return response.data;
  },

  healthCheck: async (): Promise<boolean> => {
    try {
      const response = await axios.get(`${API_URL}/health`);
      return response.status === 200;
    } catch {
      return false;
    }
  },
};
