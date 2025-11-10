import axios from 'axios';
import { authService } from './authService';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:5000';

export interface Lead {
  id: number;
  name: string;
  email: string;
  phone: string;
  status: 'New' | 'In Progress' | 'Converted';
}

interface CreateLeadData {
  name: string;
  email: string;
  phone: string;
  status: 'New' | 'In Progress' | 'Converted';
}

export const leadsService = {
  async getLeads(): Promise<Lead[]> {
    const token = authService.getToken();
    const response = await axios.get(`${API_BASE_URL}/api/leads`, {
      headers: {
        Authorization: `Bearer ${token}`
      }
    });
    return response.data;
  },

  async createLead(leadData: CreateLeadData): Promise<Lead> {
    const token = authService.getToken();
    const response = await axios.post(`${API_BASE_URL}/api/leads`, leadData, {
      headers: {
        Authorization: `Bearer ${token}`
      }
    });
    return response.data;
  },

  async updateLead(id: number, leadData: Partial<CreateLeadData>): Promise<Lead> {
    const token = authService.getToken();
    const response = await axios.put(`${API_BASE_URL}/api/leads/${id}`, leadData, {
      headers: {
        Authorization: `Bearer ${token}`
      }
    });
    return response.data;
  },

  async deleteLead(id: number): Promise<void> {
    const token = authService.getToken();
    await axios.delete(`${API_BASE_URL}/api/leads/${id}`, {
      headers: {
        Authorization: `Bearer ${token}`
      }
    });
  }
};