'use client';

import { useState, useEffect } from 'react';
import { apiService, ProcessedData, Config } from '@/lib/api';
import SenioritySelector from '@/components/SenioritySelector';
import FileUpload from '@/components/FileUpload';
import Dashboard from '@/components/Dashboard';
import DataTable from '@/components/DataTable';
import FilterPanel from '@/components/FilterPanel';
import UnmatchedTitles from '@/components/UnmatchedTitles';

export default function Home() {
  const [config, setConfig] = useState<Config | null>(null);
  const [targetSeniorities, setTargetSeniorities] = useState<string[]>([]);
  const [uploadedFile, setUploadedFile] = useState<File | null>(null);
  const [uploadStatus, setUploadStatus] = useState<string>('');
  const [processedData, setProcessedData] = useState<ProcessedData | null>(null);
  const [loading, setLoading] = useState(false);
  const [seniorityFilters, setSeniorityFilters] = useState<string[]>([]);
  const [jobFunctionFilters, setJobFunctionFilters] = useState<string[]>([]);
  const [activeTab, setActiveTab] = useState<'dashboard' | 'data' | 'unmatched'>('dashboard');

  // Load configuration on mount
  useEffect(() => {
    const loadConfig = async () => {
      try {
        const configData = await apiService.getConfig();
        setConfig(configData);
      } catch (error) {
        console.error('Error loading config:', error);
      }
    };
    loadConfig();
  }, []);

  const handleFileUpload = async (file: File) => {
    setUploadedFile(file);
    setLoading(true);
    setUploadStatus('Uploading...');

    try {
      const response = await apiService.uploadCSV(file);
      setUploadStatus(`Uploaded successfully: ${response.row_count} rows`);
    } catch (error: any) {
      setUploadStatus(`Error: ${error.response?.data?.detail || error.message}`);
    } finally {
      setLoading(false);
    }
  };

  const handleProcess = async () => {
    if (!uploadedFile) {
      alert('Please upload a CSV file first');
      return;
    }

    if (targetSeniorities.length === 0) {
      alert('Please select at least one target seniority level');
      return;
    }

    setLoading(true);
    try {
      const data = await apiService.processData(targetSeniorities);
      setProcessedData(data);
      setUploadStatus('Processing complete!');
    } catch (error: any) {
      setUploadStatus(`Error: ${error.response?.data?.detail || error.message}`);
    } finally {
      setLoading(false);
    }
  };

  const handleFilterChange = async () => {
    if (!processedData) return;

    setLoading(true);
    try {
      const data = await apiService.filterData(
        targetSeniorities,
        seniorityFilters,
        jobFunctionFilters
      );
      setProcessedData(data);
    } catch (error: any) {
      console.error('Error filtering data:', error);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    if (processedData) {
      handleFilterChange();
    }
  }, [seniorityFilters, jobFunctionFilters]);

  const handleExport = async () => {
    try {
      const blob = await apiService.exportCSV(
        targetSeniorities,
        seniorityFilters,
        jobFunctionFilters
      );
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = 'lead_list_results.csv';
      document.body.appendChild(a);
      a.click();
      window.URL.revokeObjectURL(url);
      document.body.removeChild(a);
    } catch (error: any) {
      alert(`Error exporting: ${error.message}`);
    }
  };

  const handleManualAssign = async (rowIndex: number, jobFunction: string) => {
    try {
      await apiService.manualAssign(rowIndex, jobFunction);
      // Refresh data after manual assignment
      if (targetSeniorities.length > 0) {
        const data = await apiService.processData(targetSeniorities);
        setProcessedData(data);
      }
    } catch (error: any) {
      alert(`Error assigning job function: ${error.message}`);
    }
  };

  const handleClearFilters = () => {
    setSeniorityFilters([]);
    setJobFunctionFilters([]);
  };

  if (!config) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-xl">Loading configuration...</div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Header */}
        <div className="bg-white rounded-lg shadow-sm p-6 mb-6">
          <h1 className="text-3xl font-bold text-gray-900 mb-2">
            Lead List Checker V6
          </h1>
          <p className="text-gray-600">
            Analyze and score lead data based on seniority levels and job functions
          </p>
        </div>

        {/* Upload Section */}
        <div className="bg-white rounded-lg shadow-sm p-6 mb-6">
          <h2 className="text-xl font-semibold mb-4">Step 1: Select Target Seniority Levels</h2>
          <SenioritySelector
            seniorityLevels={config.seniority_levels}
            selectedLevels={targetSeniorities}
            onChange={setTargetSeniorities}
          />

          <h2 className="text-xl font-semibold mt-6 mb-4">Step 2: Upload CSV File</h2>
          <FileUpload onFileUpload={handleFileUpload} />

          {uploadStatus && (
            <div className={`mt-4 p-3 rounded ${
              uploadStatus.includes('Error') ? 'bg-red-100 text-red-700' : 'bg-green-100 text-green-700'
            }`}>
              {uploadStatus}
            </div>
          )}

          <button
            onClick={handleProcess}
            disabled={!uploadedFile || targetSeniorities.length === 0 || loading}
            className="mt-4 bg-blue-600 text-white px-6 py-3 rounded-lg font-medium hover:bg-blue-700 disabled:bg-gray-300 disabled:cursor-not-allowed"
          >
            {loading ? 'Processing...' : 'Process Data'}
          </button>
        </div>

        {/* Results Section */}
        {processedData && (
          <>
            {/* Filter Panel */}
            <div className="bg-white rounded-lg shadow-sm p-6 mb-6">
              <FilterPanel
                seniorityLevels={config.seniority_levels}
                jobFunctions={config.job_functions}
                seniorityFilters={seniorityFilters}
                jobFunctionFilters={jobFunctionFilters}
                onSeniorityFilterChange={setSeniorityFilters}
                onJobFunctionFilterChange={setJobFunctionFilters}
                onClearFilters={handleClearFilters}
              />

              <button
                onClick={handleExport}
                className="mt-4 bg-green-600 text-white px-6 py-3 rounded-lg font-medium hover:bg-green-700"
              >
                Export to CSV
              </button>
            </div>

            {/* Tabs */}
            <div className="bg-white rounded-lg shadow-sm mb-6">
              <div className="border-b border-gray-200">
                <nav className="flex -mb-px">
                  <button
                    onClick={() => setActiveTab('dashboard')}
                    className={`px-6 py-3 border-b-2 font-medium text-sm ${
                      activeTab === 'dashboard'
                        ? 'border-blue-500 text-blue-600'
                        : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
                    }`}
                  >
                    Dashboard
                  </button>
                  <button
                    onClick={() => setActiveTab('data')}
                    className={`px-6 py-3 border-b-2 font-medium text-sm ${
                      activeTab === 'data'
                        ? 'border-blue-500 text-blue-600'
                        : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
                    }`}
                  >
                    Data ({processedData.analytics.total_count})
                  </button>
                  <button
                    onClick={() => setActiveTab('unmatched')}
                    className={`px-6 py-3 border-b-2 font-medium text-sm ${
                      activeTab === 'unmatched'
                        ? 'border-blue-500 text-blue-600'
                        : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
                    }`}
                  >
                    Unmatched Titles ({processedData.analytics.unmatched_titles?.length || 0})
                  </button>
                </nav>
              </div>

              <div className="p-6">
                {activeTab === 'dashboard' && (
                  <Dashboard analytics={processedData.analytics} />
                )}
                {activeTab === 'data' && (
                  <DataTable data={processedData.data} />
                )}
                {activeTab === 'unmatched' && (
                  <UnmatchedTitles
                    unmatchedTitles={processedData.analytics.unmatched_titles || []}
                    jobFunctions={config.job_functions}
                    data={processedData.data}
                    onManualAssign={handleManualAssign}
                  />
                )}
              </div>
            </div>
          </>
        )}
      </div>
    </div>
  );
}
