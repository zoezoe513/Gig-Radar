import Link from "next/link";
import { Radar, Briefcase, UserCircle, ArrowRight } from "lucide-react";

export default function Home() {
  return (
    <main className="flex min-h-screen flex-col items-center justify-center p-8 text-center sm:p-24">
      <div className="z-10 max-w-5xl w-full items-center justify-center font-mono text-sm flex flex-col gap-6">
        <Radar className="w-24 h-24 text-primary animate-pulse" />
        
        <h1 className="text-5xl font-extrabold tracking-tight sm:text-7xl bg-clip-text text-transparent bg-gradient-to-r from-primary to-secondary">
          Gig-Radar
        </h1>
        
        <p className="text-lg sm:text-xl text-gray-600 dark:text-gray-300 max-w-2xl mt-4">
          The ultimate AI-powered part-time job platform. Upload your resume, and let our semantic matching engine find the perfect gig for you.
        </p>

        <div className="flex flex-col sm:flex-row gap-6 mt-12 w-full justify-center">
          <Link
            href="/dashboard?role=seeker"
            className="group flex items-center justify-center gap-3 bg-primary hover:bg-indigo-700 text-white px-8 py-4 rounded-full text-lg font-medium transition-all shadow-lg hover:shadow-indigo-500/30 hover:-translate-y-1"
          >
            <UserCircle className="w-6 h-6" />
            I'm a Seeker
            <ArrowRight className="w-5 h-5 group-hover:translate-x-1 transition-transform" />
          </Link>
          
          <Link
            href="/dashboard?role=boss"
            className="group flex items-center justify-center gap-3 bg-white dark:bg-gray-800 text-gray-900 dark:text-white border-2 border-gray-200 dark:border-gray-700 hover:border-secondary dark:hover:border-secondary px-8 py-4 rounded-full text-lg font-medium transition-all shadow-md hover:shadow-secondary/20 hover:-translate-y-1"
          >
            <Briefcase className="w-6 h-6 text-secondary" />
            I'm a Boss
            <ArrowRight className="w-5 h-5 group-hover:translate-x-1 transition-transform text-secondary" />
          </Link>
        </div>
      </div>
    </main>
  );
}
