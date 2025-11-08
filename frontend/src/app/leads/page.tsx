'use client';

import { useState, useEffect } from 'react';
import { useRouter } from 'next/navigation';
import { authService } from '@/services/authService';
import { leadsService, Lead } from '@/services/leadsService';
import LeadTable from '@/components/LeadTable';
import AddLeadModal from '@/components/AddLeadModal';

export default function LeadsPage() {
  const [leads, setLeads] = useState<Lead[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string>('');
  const [showAddModal, setShowAddModal] = useState(false);
  const router = useRouter();

  const fetchLeads = async () => {
    try {
      const data = await leadsService.getLeads();
      setLeads(data);
    } catch (err: unknown) {
      if (err instanceof Error && 'response' in err && typeof err.response === 'object' && err.response !== null) {
        const response = err.response as { status?: number };
        if (response.status === 401) {
          authService.logout();
          router.push('/login');
        } else {
          setError('Failed to fetch leads');
        }
      } else {
        setError('Failed to fetch leads');
      }
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    if (!authService.isAuthenticated()) {
      router.push('/login');
      return;
    }
    
    fetchLeads();
  }, [router]);

  const handleAddLead = () => {
    setShowAddModal(true);
  };

  const handleLeadAdded = () => {
    setShowAddModal(false);
    fetchLeads(); // Refresh the leads list
  };

  const handleEditLead = (lead: Lead) => {
    // For now, we'll just refresh the list
    fetchLeads();
  };

  const handleDeleteLead = async (id: number) => {
    try {
      await leadsService.deleteLead(id);
      fetchLeads(); // Refresh the leads list
    } catch (err) {
      setError('Failed to delete lead');
    }
  };

  const handleExportLeads = async () => {
    try {
      const token = authService.getToken();
      if (!token) {
        throw new Error('No authentication token found');
      }

      const response = await fetch('http://localhost:5000/api/leads/export', {
        headers: {
          'Authorization': `Bearer ${token}`
        }
      });

      if (!response.ok) {
        throw new Error('Export failed');
      }

      const blob = await response.blob();
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = 'leads.csv';
      document.body.appendChild(a);
      a.click();
      window.URL.revokeObjectURL(url);
      document.body.removeChild(a);
    } catch (err) {
      setError('Failed to export leads');
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-indigo-600"></div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
        <div className="px-4 py-6 sm:px-0">
          <div className="flex justify-between items-center mb-6">
            <h1 className="text-2xl font-bold text-gray-900">Leads Management</h1>
            <div className="flex space-x-2">
              <button
                onClick={handleExportLeads}
                className="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md shadow-sm text-white bg-green-600 hover:bg-green-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-green-500"
              >
                Export CSV
              </button>
              <button
                onClick={handleAddLead}
                className="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md shadow-sm text-white bg-indigo-600 hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500"
              >
                Add New Lead
              </button>
            </div>
          </div>

          {error && (
            <div className="rounded-md bg-red-50 p-4 mb-6">
              <div className="text-sm text-red-700">
                {error}
              </div>
            </div>
          )}

          <div className="bg-white shadow overflow-hidden sm:rounded-lg">
            <LeadTable 
              leads={leads} 
              onEdit={handleEditLead}
              onDelete={handleDeleteLead}
            />
          </div>
        </div>
      </div>

      {showAddModal && (
        <AddLeadModal 
          onClose={() => setShowAddModal(false)} 
          onLeadAdded={handleLeadAdded}
        />
      )}
    </div>
  );
}