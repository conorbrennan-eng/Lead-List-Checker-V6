'use client';

interface FilterPanelProps {
  seniorityLevels: string[];
  jobFunctions: string[];
  seniorityFilters: string[];
  jobFunctionFilters: string[];
  onSeniorityFilterChange: (filters: string[]) => void;
  onJobFunctionFilterChange: (filters: string[]) => void;
  onClearFilters: () => void;
}

export default function FilterPanel({
  seniorityLevels,
  jobFunctions,
  seniorityFilters,
  jobFunctionFilters,
  onSeniorityFilterChange,
  onJobFunctionFilterChange,
  onClearFilters,
}: FilterPanelProps) {
  const handleSeniorityToggle = (level: string) => {
    if (seniorityFilters.includes(level)) {
      onSeniorityFilterChange(seniorityFilters.filter((l) => l !== level));
    } else {
      onSeniorityFilterChange([...seniorityFilters, level]);
    }
  };

  const handleJobFunctionToggle = (func: string) => {
    if (jobFunctionFilters.includes(func)) {
      onJobFunctionFilterChange(jobFunctionFilters.filter((f) => f !== func));
    } else {
      onJobFunctionFilterChange([...jobFunctionFilters, func]);
    }
  };

  const hasActiveFilters = seniorityFilters.length > 0 || jobFunctionFilters.length > 0;

  return (
    <div className="space-y-4">
      <div className="flex items-center justify-between">
        <h3 className="text-lg font-semibold">Filters</h3>
        {hasActiveFilters && (
          <button
            onClick={onClearFilters}
            className="text-sm text-blue-600 hover:text-blue-800"
          >
            Clear All Filters
          </button>
        )}
      </div>

      {/* Seniority Filter */}
      <div>
        <h4 className="text-sm font-medium text-gray-700 mb-2">Filter by Seniority Level</h4>
        <div className="flex flex-wrap gap-2">
          {seniorityLevels.map((level) => (
            <button
              key={level}
              onClick={() => handleSeniorityToggle(level)}
              className={`px-3 py-1 text-sm rounded border transition-colors ${
                seniorityFilters.includes(level)
                  ? 'bg-blue-100 text-blue-700 border-blue-300'
                  : 'bg-white text-gray-600 border-gray-300 hover:border-blue-300'
              }`}
            >
              {level}
            </button>
          ))}
        </div>
      </div>

      {/* Job Function Filter */}
      <div>
        <h4 className="text-sm font-medium text-gray-700 mb-2">Filter by Job Function</h4>
        <div className="max-h-48 overflow-y-auto border border-gray-200 rounded p-2">
          <div className="grid grid-cols-2 md:grid-cols-3 gap-2">
            {jobFunctions.map((func) => (
              <label key={func} className="flex items-center space-x-2 text-sm">
                <input
                  type="checkbox"
                  checked={jobFunctionFilters.includes(func)}
                  onChange={() => handleJobFunctionToggle(func)}
                  className="rounded text-blue-600"
                />
                <span className="text-gray-700">{func}</span>
              </label>
            ))}
          </div>
        </div>
      </div>

      {hasActiveFilters && (
        <div className="text-sm text-gray-600">
          Active filters: {seniorityFilters.length + jobFunctionFilters.length}
        </div>
      )}
    </div>
  );
}
