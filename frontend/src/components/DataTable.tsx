'use client';

import { useState } from 'react';

interface DataTableProps {
  data: any[];
}

export default function DataTable({ data }: DataTableProps) {
  const [currentPage, setCurrentPage] = useState(1);
  const itemsPerPage = 20;

  if (!data || data.length === 0) {
    return <div className="text-center text-gray-500">No data to display</div>;
  }

  const totalPages = Math.ceil(data.length / itemsPerPage);
  const startIndex = (currentPage - 1) * itemsPerPage;
  const endIndex = startIndex + itemsPerPage;
  const currentData = data.slice(startIndex, endIndex);

  const columns = Object.keys(data[0]);

  return (
    <div className="space-y-4">
      <div className="overflow-x-auto">
        <table className="min-w-full divide-y divide-gray-200">
          <thead className="bg-gray-50">
            <tr>
              {columns.map((column) => (
                <th
                  key={column}
                  className="px-4 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                >
                  {column}
                </th>
              ))}
            </tr>
          </thead>
          <tbody className="bg-white divide-y divide-gray-200">
            {currentData.map((row, rowIndex) => (
              <tr key={startIndex + rowIndex} className="hover:bg-gray-50">
                {columns.map((column) => {
                  const value = row[column];
                  let displayValue = value;
                  let cellClass = 'px-4 py-3 text-sm text-gray-900';

                  // Special formatting for certain columns
                  if (column === 'Match_Status') {
                    if (value === 'full match') {
                      cellClass += ' font-semibold text-green-600';
                    } else if (value === 'partial match') {
                      cellClass += ' font-semibold text-yellow-600';
                    } else if (value === 'no match') {
                      cellClass += ' font-semibold text-red-600';
                    }
                  } else if (column.includes('Score')) {
                    cellClass += ' font-mono';
                  }

                  return (
                    <td key={column} className={cellClass}>
                      {displayValue !== null && displayValue !== undefined
                        ? String(displayValue)
                        : '-'}
                    </td>
                  );
                })}
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {/* Pagination */}
      {totalPages > 1 && (
        <div className="flex items-center justify-between px-4 py-3 bg-white border-t border-gray-200">
          <div className="text-sm text-gray-700">
            Showing {startIndex + 1} to {Math.min(endIndex, data.length)} of {data.length} results
          </div>
          <div className="flex space-x-2">
            <button
              onClick={() => setCurrentPage((p) => Math.max(1, p - 1))}
              disabled={currentPage === 1}
              className="px-3 py-1 text-sm border rounded hover:bg-gray-50 disabled:opacity-50 disabled:cursor-not-allowed"
            >
              Previous
            </button>
            <span className="px-3 py-1 text-sm">
              Page {currentPage} of {totalPages}
            </span>
            <button
              onClick={() => setCurrentPage((p) => Math.min(totalPages, p + 1))}
              disabled={currentPage === totalPages}
              className="px-3 py-1 text-sm border rounded hover:bg-gray-50 disabled:opacity-50 disabled:cursor-not-allowed"
            >
              Next
            </button>
          </div>
        </div>
      )}
    </div>
  );
}
