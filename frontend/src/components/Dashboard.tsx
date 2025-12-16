'use client';

import { useEffect, useRef } from 'react';
import {
  Chart as ChartJS,
  ArcElement,
  BarElement,
  CategoryScale,
  LinearScale,
  Tooltip,
  Legend,
} from 'chart.js';
import { Pie, Bar } from 'react-chartjs-2';

ChartJS.register(
  ArcElement,
  BarElement,
  CategoryScale,
  LinearScale,
  Tooltip,
  Legend
);

interface DashboardProps {
  analytics: {
    seniority_counts: Record<string, number>;
    job_function_counts: Record<string, number>;
    total_count: number;
  };
}

export default function Dashboard({ analytics }: DashboardProps) {
  const { seniority_counts, job_function_counts, total_count } = analytics;

  // Prepare Pie Chart data (Seniority)
  const seniorityLabels = Object.keys(seniority_counts);
  const seniorityValues = Object.values(seniority_counts);

  const pieData = {
    labels: seniorityLabels,
    datasets: [
      {
        label: 'Leads by Seniority',
        data: seniorityValues,
        backgroundColor: [
          '#3B82F6', // blue
          '#10B981', // green
          '#F59E0B', // yellow
          '#EF4444', // red
          '#8B5CF6', // purple
          '#EC4899', // pink
        ],
        borderColor: '#ffffff',
        borderWidth: 2,
      },
    ],
  };

  const pieOptions = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: {
        position: 'right' as const,
      },
      tooltip: {
        callbacks: {
          label: function (context: any) {
            const label = context.label || '';
            const value = context.parsed || 0;
            const percentage = ((value / total_count) * 100).toFixed(1);
            return `${label}: ${value} (${percentage}%)`;
          },
        },
      },
    },
  };

  // Prepare Bar Chart data (Job Functions)
  const jobFunctionLabels = Object.keys(job_function_counts);
  const jobFunctionValues = Object.values(job_function_counts);

  const barData = {
    labels: jobFunctionLabels,
    datasets: [
      {
        label: 'Number of Leads',
        data: jobFunctionValues,
        backgroundColor: '#3B82F6',
        borderColor: '#2563EB',
        borderWidth: 1,
      },
    ],
  };

  const barOptions = {
    responsive: true,
    maintainAspectRatio: false,
    indexAxis: 'y' as const,
    plugins: {
      legend: {
        display: false,
      },
      tooltip: {
        callbacks: {
          label: function (context: any) {
            return `Leads: ${context.parsed.x}`;
          },
        },
      },
    },
    scales: {
      x: {
        beginAtZero: true,
        ticks: {
          stepSize: 1,
        },
      },
    },
  };

  return (
    <div className="space-y-8">
      {/* Summary Stats */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div className="bg-blue-50 rounded-lg p-4">
          <h3 className="text-sm font-medium text-blue-800 mb-1">Total Leads</h3>
          <p className="text-3xl font-bold text-blue-900">{total_count}</p>
        </div>
        <div className="bg-green-50 rounded-lg p-4">
          <h3 className="text-sm font-medium text-green-800 mb-1">Seniority Levels</h3>
          <p className="text-3xl font-bold text-green-900">{seniorityLabels.length}</p>
        </div>
        <div className="bg-purple-50 rounded-lg p-4">
          <h3 className="text-sm font-medium text-purple-800 mb-1">Job Functions</h3>
          <p className="text-3xl font-bold text-purple-900">{jobFunctionLabels.length}</p>
        </div>
      </div>

      {/* Charts */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Pie Chart - Seniority */}
        <div className="bg-white border rounded-lg p-6">
          <h3 className="text-lg font-semibold mb-4">Leads by Seniority Level</h3>
          <div style={{ height: '350px' }}>
            {seniorityLabels.length > 0 ? (
              <Pie data={pieData} options={pieOptions} />
            ) : (
              <div className="flex items-center justify-center h-full text-gray-500">
                No seniority data available
              </div>
            )}
          </div>
        </div>

        {/* Bar Chart - Job Functions */}
        <div className="bg-white border rounded-lg p-6">
          <h3 className="text-lg font-semibold mb-4">Leads by Job Function</h3>
          <div style={{ height: '350px' }}>
            {jobFunctionLabels.length > 0 ? (
              <Bar data={barData} options={barOptions} />
            ) : (
              <div className="flex items-center justify-center h-full text-gray-500">
                No job function data available
              </div>
            )}
          </div>
        </div>
      </div>

      {/* Detailed Breakdown */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Seniority Breakdown */}
        <div className="bg-white border rounded-lg p-6">
          <h3 className="text-lg font-semibold mb-4">Seniority Breakdown</h3>
          <div className="space-y-2">
            {seniorityLabels.map((label) => {
              const count = seniority_counts[label];
              const percentage = ((count / total_count) * 100).toFixed(1);
              return (
                <div key={label} className="flex justify-between items-center">
                  <span className="text-sm font-medium text-gray-700">{label}</span>
                  <div className="flex items-center space-x-2">
                    <span className="text-sm text-gray-600">{count}</span>
                    <span className="text-xs text-gray-500">({percentage}%)</span>
                  </div>
                </div>
              );
            })}
          </div>
        </div>

        {/* Job Function Breakdown */}
        <div className="bg-white border rounded-lg p-6">
          <h3 className="text-lg font-semibold mb-4">Top Job Functions</h3>
          <div className="space-y-2 max-h-64 overflow-y-auto">
            {jobFunctionLabels
              .sort((a, b) => job_function_counts[b] - job_function_counts[a])
              .slice(0, 10)
              .map((label) => {
                const count = job_function_counts[label];
                return (
                  <div key={label} className="flex justify-between items-center">
                    <span className="text-sm font-medium text-gray-700">{label}</span>
                    <span className="text-sm text-gray-600">{count}</span>
                  </div>
                );
              })}
          </div>
        </div>
      </div>
    </div>
  );
}
