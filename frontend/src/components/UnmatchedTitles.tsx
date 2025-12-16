'use client';

import { useState } from 'react';

interface UnmatchedTitlesProps {
  unmatchedTitles: string[];
  jobFunctions: string[];
  data: any[];
  onManualAssign: (rowIndex: number, jobFunction: string) => void;
}

export default function UnmatchedTitles({
  unmatchedTitles,
  jobFunctions,
  data,
  onManualAssign,
}: UnmatchedTitlesProps) {
  const [selectedTitle, setSelectedTitle] = useState<string | null>(null);
  const [selectedFunction, setSelectedFunction] = useState<string>('');
  const [searchTerm, setSearchTerm] = useState('');

  const handleAssign = () => {
    if (!selectedTitle || !selectedFunction) {
      alert('Please select a title and job function');
      return;
    }

    // Find all rows with this title
    const rowsToUpdate = data
      .map((row, index) => ({ row, index }))
      .filter(({ row }) => row.Title === selectedTitle && row.Detected_Job_Function === 'Unmatched');

    if (rowsToUpdate.length === 0) {
      alert('No unmatched rows found with this title');
      return;
    }

    // Update the first matching row
    onManualAssign(rowsToUpdate[0].index, selectedFunction);

    // Reset selections
    setSelectedTitle(null);
    setSelectedFunction('');
  };

  const filteredTitles = unmatchedTitles.filter((title) =>
    title.toLowerCase().includes(searchTerm.toLowerCase())
  );

  if (unmatchedTitles.length === 0) {
    return (
      <div className="text-center py-8">
        <svg
          className="mx-auto h-12 w-12 text-green-500"
          fill="none"
          viewBox="0 0 24 24"
          stroke="currentColor"
        >
          <path
            strokeLinecap="round"
            strokeLinejoin="round"
            strokeWidth={2}
            d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"
          />
        </svg>
        <h3 className="mt-2 text-lg font-medium text-gray-900">All Titles Matched!</h3>
        <p className="mt-1 text-sm text-gray-500">
          All job titles have been successfully matched to job functions.
        </p>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <div>
        <h3 className="text-lg font-semibold mb-2">Unmatched Titles</h3>
        <p className="text-sm text-gray-600">
          These job titles could not be automatically matched to any job function.
          Select a title and assign it to a job function manually.
        </p>
      </div>

      {/* Search */}
      <div>
        <input
          type="text"
          placeholder="Search unmatched titles..."
          value={searchTerm}
          onChange={(e) => setSearchTerm(e.target.value)}
          className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
        />
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Unmatched Titles List */}
        <div className="bg-gray-50 rounded-lg p-4">
          <h4 className="font-medium mb-3">
            Select Title ({filteredTitles.length})
          </h4>
          <div className="space-y-2 max-h-96 overflow-y-auto">
            {filteredTitles.map((title, index) => (
              <button
                key={index}
                onClick={() => setSelectedTitle(title)}
                className={`w-full text-left px-3 py-2 rounded border transition-colors ${
                  selectedTitle === title
                    ? 'bg-blue-100 border-blue-300 text-blue-900'
                    : 'bg-white border-gray-200 hover:border-blue-200'
                }`}
              >
                {title}
              </button>
            ))}
          </div>
        </div>

        {/* Job Function Selection */}
        <div className="bg-gray-50 rounded-lg p-4">
          <h4 className="font-medium mb-3">Assign to Job Function</h4>
          {selectedTitle ? (
            <div className="space-y-4">
              <div className="bg-blue-50 border border-blue-200 rounded p-3">
                <p className="text-sm text-blue-800">Selected Title:</p>
                <p className="font-medium text-blue-900">{selectedTitle}</p>
              </div>

              <select
                value={selectedFunction}
                onChange={(e) => setSelectedFunction(e.target.value)}
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500"
              >
                <option value="">-- Select Job Function --</option>
                {jobFunctions.map((func) => (
                  <option key={func} value={func}>
                    {func}
                  </option>
                ))}
              </select>

              <button
                onClick={handleAssign}
                disabled={!selectedFunction}
                className="w-full bg-blue-600 text-white px-4 py-2 rounded-lg font-medium hover:bg-blue-700 disabled:bg-gray-300 disabled:cursor-not-allowed"
              >
                Assign Job Function
              </button>
            </div>
          ) : (
            <div className="text-center text-gray-500 py-8">
              Select a title from the left to assign a job function
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
