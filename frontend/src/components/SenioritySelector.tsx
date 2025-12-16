'use client';

interface SenioritySelectorProps {
  seniorityLevels: string[];
  selectedLevels: string[];
  onChange: (levels: string[]) => void;
}

export default function SenioritySelector({
  seniorityLevels,
  selectedLevels,
  onChange,
}: SenioritySelectorProps) {
  const handleToggle = (level: string) => {
    if (selectedLevels.includes(level)) {
      onChange(selectedLevels.filter((l) => l !== level));
    } else {
      onChange([...selectedLevels, level]);
    }
  };

  return (
    <div className="space-y-2">
      <p className="text-sm text-gray-600 mb-3">
        Select one or more target seniority levels to match against:
      </p>
      <div className="flex flex-wrap gap-2">
        {seniorityLevels.map((level) => (
          <button
            key={level}
            onClick={() => handleToggle(level)}
            className={`px-4 py-2 rounded-lg border-2 transition-colors ${
              selectedLevels.includes(level)
                ? 'bg-blue-600 text-white border-blue-600'
                : 'bg-white text-gray-700 border-gray-300 hover:border-blue-400'
            }`}
          >
            {level}
          </button>
        ))}
      </div>
      <p className="text-sm text-gray-500 mt-2">
        Selected: {selectedLevels.length > 0 ? selectedLevels.join(', ') : 'None'}
      </p>
    </div>
  );
}
