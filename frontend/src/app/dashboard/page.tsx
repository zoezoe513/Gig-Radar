"use client";

import React, { useState, useEffect } from "react";
import { useSearchParams } from "next/navigation";
import { UploadCloud, Radar, ArrowLeft } from "lucide-react";
import Link from "next/link";
import { JobCard } from "@/components/JobCard";
import { PostJobForm } from "@/components/PostJobForm";

interface Job {
  id: number;
  title: string;
  description: string;
  requirements: string;
  location: string;
  salary: string;
  posted_by: string;
  match_score?: number;
}

export default function Dashboard() {
  const searchParams = useSearchParams();
  const role = searchParams.get("role") || "seeker";
  
  const [jobs, setJobs] = useState<Job[]>([]);
  const [resumeText, setResumeText] = useState("");
  const [loading, setLoading] = useState(false);

  const fetchJobs = async () => {
    try {
      const res = await fetch("http://localhost:8000/jobs/");
      if (res.ok) {
        const data = await res.json();
        setJobs(data);
      }
    } catch (error) {
      console.error("Failed to fetch jobs", error);
    }
  };

  useEffect(() => {
    fetchJobs();
  }, []);

  const handleMatch = async () => {
    if (!resumeText.trim()) return;
    setLoading(true);
    try {
      const res = await fetch("http://localhost:8000/match/", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ resume_text: resumeText }),
      });
      if (res.ok) {
        const data = await res.json();
        setJobs(data); // Returns sorted by match_score
      }
    } catch (error) {
      console.error("Failed to match resume", error);
      alert("Error matching resume. Is backend running?");
    } finally {
      setLoading(false);
    }
  };

  const handleApply = async (jobId: number) => {
    try {
      const res = await fetch("http://localhost:8000/apply/", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          job_id: jobId,
          applicant_name: "John Doe", // Mock user
          resume_text: resumeText || "No resume provided",
        }),
      });
      if (!res.ok) {
        alert("Failed to apply");
      }
    } catch (error) {
      console.error(error);
    }
  };

  return (
    <div className="min-h-screen bg-gray-50 dark:bg-gray-900 p-6 sm:p-12">
      <div className="max-w-6xl mx-auto">
        <header className="flex items-center justify-between mb-12">
          <div className="flex items-center gap-3">
            <Link href="/" className="p-2 hover:bg-gray-200 dark:hover:bg-gray-800 rounded-full transition-colors mr-2">
              <ArrowLeft className="w-5 h-5" />
            </Link>
            <Radar className="w-8 h-8 text-primary" />
            <h1 className="text-2xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-primary to-secondary">
              Gig-Radar Dashboard
            </h1>
          </div>
          <div className="px-4 py-2 bg-white dark:bg-gray-800 rounded-full shadow-sm font-medium text-sm border border-gray-200 dark:border-gray-700">
            Role: <span className="text-primary capitalize">{role}</span>
          </div>
        </header>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* Left Column: Form/Actions */}
          <div className="lg:col-span-1 space-y-6">
            {role === "boss" ? (
              <PostJobForm onSuccess={fetchJobs} />
            ) : (
              <div className="bg-white dark:bg-gray-800 rounded-2xl shadow-sm border border-gray-100 dark:border-gray-700 p-6 sticky top-6">
                <h2 className="text-xl font-bold mb-4 flex items-center gap-2">
                  <UploadCloud className="w-5 h-5 text-secondary" />
                  AI Resume Match
                </h2>
                <p className="text-sm text-gray-600 dark:text-gray-400 mb-4">
                  Paste your resume or skills below to find the best matching gigs instantly.
                </p>
                <textarea
                  value={resumeText}
                  onChange={(e) => setResumeText(e.target.value)}
                  className="w-full h-48 px-4 py-3 rounded-xl border border-gray-200 dark:border-gray-600 focus:ring-2 focus:ring-secondary focus:border-transparent dark:bg-gray-700 dark:text-white transition-all resize-none mb-4"
                  placeholder="I am a software engineer with 3 years of experience in React and Node.js..."
                />
                <button
                  onClick={handleMatch}
                  disabled={loading || !resumeText.trim()}
                  className="w-full py-3 px-4 bg-secondary hover:bg-emerald-600 text-white rounded-xl font-bold transition-all shadow-md hover:shadow-emerald-500/30 disabled:opacity-50 disabled:cursor-not-allowed"
                >
                  {loading ? "Matching..." : "Find My Perfect Gig"}
                </button>
              </div>
            )}
          </div>

          {/* Right Column: Job List */}
          <div className="lg:col-span-2">
            <h2 className="text-2xl font-bold mb-6">
              {role === "boss" ? "Posted Gigs" : "Available Gigs"}
              <span className="ml-3 text-sm font-normal text-gray-500 bg-gray-200 dark:bg-gray-700 px-3 py-1 rounded-full">
                {jobs.length} total
              </span>
            </h2>
            
            {jobs.length === 0 ? (
              <div className="bg-white dark:bg-gray-800 rounded-2xl shadow-sm border border-gray-100 dark:border-gray-700 p-12 text-center">
                <Radar className="w-12 h-12 text-gray-300 dark:text-gray-600 mx-auto mb-4" />
                <h3 className="text-lg font-medium text-gray-900 dark:text-white">No jobs found</h3>
                <p className="text-gray-500 dark:text-gray-400 mt-2">
                  {role === "boss" ? "Post a job to get started!" : "Check back later for new opportunities."}
                </p>
              </div>
            ) : (
              <div className="space-y-4">
                {jobs.map((job) => (
                  <JobCard key={job.id} job={job} onApply={handleApply} />
                ))}
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
