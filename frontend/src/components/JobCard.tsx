import React, { useState } from 'react';
import { MapPin, DollarSign, Building, CheckCircle2 } from 'lucide-react';

interface Job {
  id: number;
  title: string;
  description: string;
  location: string;
  salary: string;
  posted_by: string;
  match_score?: number;
}

interface JobCardProps {
  job: Job;
  onApply: (jobId: number) => void;
}

export function JobCard({ job, onApply }: JobCardProps) {
  const [applied, setApplied] = useState(false);

  const handleApply = () => {
    onApply(job.id);
    setApplied(true);
  };

  return (
    <div className="bg-white dark:bg-gray-800 rounded-2xl shadow-sm hover:shadow-md border border-gray-100 dark:border-gray-700 p-6 transition-all duration-200">
      <div className="flex justify-between items-start mb-4">
        <div>
          <h3 className="text-xl font-bold text-gray-900 dark:text-white mb-1">{job.title}</h3>
          <div className="flex items-center text-sm text-gray-500 dark:text-gray-400 gap-4">
            <span className="flex items-center gap-1"><Building className="w-4 h-4"/> {job.posted_by}</span>
            <span className="flex items-center gap-1"><MapPin className="w-4 h-4"/> {job.location}</span>
          </div>
        </div>
        {job.match_score !== undefined && (
          <div className="flex flex-col items-end">
            <span className="text-xs font-semibold text-gray-500 dark:text-gray-400 mb-1">Match Score</span>
            <div className="flex items-center gap-2">
              <div className="w-24 h-2 bg-gray-200 dark:bg-gray-700 rounded-full overflow-hidden">
                <div 
                  className={`h-full rounded-full ${job.match_score > 75 ? 'bg-green-500' : job.match_score > 40 ? 'bg-yellow-400' : 'bg-red-400'}`}
                  style={{ width: `${job.match_score}%` }}
                />
              </div>
              <span className="font-bold text-sm">{job.match_score}%</span>
            </div>
          </div>
        )}
      </div>
      
      <div className="mt-4 mb-6">
        <span className="inline-flex items-center gap-1 px-3 py-1 rounded-full text-sm font-medium bg-green-50 text-green-700 dark:bg-green-900/30 dark:text-green-400 mb-4">
          <DollarSign className="w-4 h-4" />
          {job.salary}
        </span>
        <p className="text-gray-600 dark:text-gray-300 text-sm line-clamp-3">
          {job.description}
        </p>
      </div>

      <div className="flex justify-end pt-4 border-t border-gray-100 dark:border-gray-700">
        <button
          onClick={handleApply}
          disabled={applied}
          className={`flex items-center gap-2 px-6 py-2 rounded-xl font-medium transition-colors ${
            applied 
              ? 'bg-gray-100 text-gray-500 cursor-not-allowed dark:bg-gray-700 dark:text-gray-400' 
              : 'bg-primary hover:bg-indigo-700 text-white shadow-sm'
          }`}
        >
          {applied ? (
            <>
              <CheckCircle2 className="w-5 h-5" />
              Applied
            </>
          ) : (
            'One-Click Apply'
          )}
        </button>
      </div>
    </div>
  );
}
