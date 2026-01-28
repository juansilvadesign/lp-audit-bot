"use client";

import { motion } from "framer-motion";
import { AuditResult } from "@/lib/types";
import ScoreCard from "./results/ScoreCard";
import CriticalFixesGrid from "./results/CriticalFixesGrid";
import RecommendationsSection from "./results/RecommendationsSection";
import MetricsDisplay from "./results/MetricsDisplay";
import BusinessImpactSummary from "./results/BusinessImpactSummary";
import { useState } from "react";

interface AuditResultsProps {
  result: AuditResult;
  onReset: () => void;
}

export default function AuditResults({ result, onReset }: AuditResultsProps) {
  const [isDownloading, setIsDownloading] = useState(false);

  const handleDownloadReport = async () => {
    try {
      setIsDownloading(true);
      
      if (!result.url) {
        alert("URL not found. Cannot download report.");
        return;
      }
      
      // Extract domain from URL
      const urlObj = new URL(result.url);
      const domain = urlObj.hostname.replace("www.", "");
      
      // Fetch the latest report for this domain
      const reportsResponse = await fetch("http://localhost:8000/reports");
      const reportsData = await reportsResponse.json();
      
      // Find the latest report for this domain
      const relevantReports = reportsData.reports.filter((r: string) => 
        r.startsWith(domain + "_")
      );
      
      if (relevantReports.length === 0) {
        alert("Report not found. Please try again.");
        return;
      }
      
      const latestReport = relevantReports[relevantReports.length - 1];
      
      // Download the report
      const response = await fetch(`http://localhost:8000/reports/${latestReport}`);
      if (!response.ok) {
        throw new Error("Failed to download report");
      }
      
      const blob = await response.blob();
      const downloadUrl = window.URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = downloadUrl;
      a.download = latestReport;
      document.body.appendChild(a);
      a.click();
      window.URL.revokeObjectURL(downloadUrl);
      document.body.removeChild(a);
    } catch (error) {
      console.error("Download error:", error);
      alert("Failed to download report. Make sure the backend is running.");
    } finally {
      setIsDownloading(false);
    }
  };

  return (
    <div className="min-h-screen px-4 py-12 md:py-20">
      <div className="max-w-7xl mx-auto">
        {/* Header */}
        <motion.div
          className="mb-12"
          initial={{ opacity: 0, y: -20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6 }}
        >
          <button
            onClick={onReset}
            className="mb-6 px-4 py-2 text-accent-blue hover:text-accent-cyan transition-colors flex items-center gap-2"
          >
            ← Run Another Audit
          </button>
          <h1 className="text-4xl md:text-5xl font-bold text-white mb-2">
            Audit Results
          </h1>
          <p className="text-gray-400">
            Completed at{" "}
            {result.audit_timestamp
              ? new Date(result.audit_timestamp).toLocaleString()
              : "now"}
          </p>
        </motion.div>

        {/* Main Layout: Score Card + Sidebar */}
        <div className="grid grid-cols-1 lg:grid-cols-4 gap-6 mb-12">
          {/* Left Sidebar - Score Card + Download Button */}
          <div className="space-y-4">
            <motion.div
              initial={{ opacity: 0, x: -20 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: 0.1, duration: 0.6 }}
            >
              <ScoreCard score={result.score} summary={result.summary} />
            </motion.div>

            {/* Download Report Button */}
            <motion.button
              onClick={handleDownloadReport}
              disabled={isDownloading}
              initial={{ opacity: 0, x: -20 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: 0.2, duration: 0.6 }}
              className="w-full px-6 py-3 bg-gradient-to-r from-green-600 to-emerald-600 hover:from-green-700 hover:to-emerald-700 disabled:from-gray-600 disabled:to-gray-700 text-white font-semibold rounded-lg transition-all flex items-center justify-center gap-2 shadow-lg hover:shadow-xl disabled:cursor-not-allowed"
            >
              {isDownloading ? (
                <>
                  <span className="inline-block animate-spin">⏳</span>
                  Downloading...
                </>
              ) : (
                <>
                  <span>📥</span>
                  Download Report
                </>
              )}
            </motion.button>
          </div>

          {/* Main Content */}
          <div className="lg:col-span-3 space-y-6">
            {/* Critical Fixes */}
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.2, duration: 0.6 }}
            >
              <CriticalFixesGrid fixes={result.critical_fixes} />
            </motion.div>

            {/* Performance Metrics */}
            {Object.keys(result.metrics).length > 0 && (
              <motion.div
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: 0.3, duration: 0.6 }}
              >
                <MetricsDisplay metrics={result.metrics} />
              </motion.div>
            )}
          </div>
        </div>

        {/* Recommendations */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.4, duration: 0.6 }}
        >
          <RecommendationsSection recommendations={result.recommendations} />
        </motion.div>

        {/* Business Impact Summary */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.5, duration: 0.6 }}
        >
          <BusinessImpactSummary
            totalMonthlyLoss={result.total_estimated_monthly_loss}
            totalPotentialGain={result.total_potential_monthly_gain}
            netMonthlyOpportunity={result.net_monthly_opportunity}
            annualizedImpact={result.annualized_impact}
          />
        </motion.div>

        {/* Screenshot Section */}
        {result.screenshot_base64 && (
          <motion.div
            className="mt-12"
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.6, duration: 0.6 }}
          >
            <div className="bg-dark-800 border border-dark-700 rounded-2xl p-6">
              <h2 className="text-2xl font-bold text-white mb-6">
                Website Screenshot
              </h2>
              <div className="rounded-lg overflow-hidden border border-dark-600 bg-dark-900">
                <img
                  src={`data:image/png;base64,${result.screenshot_base64}`}
                  alt="Website screenshot"
                  className="w-full h-auto"
                />
              </div>
            </div>
          </motion.div>
        )}
      </div>
    </div>
  );
}
