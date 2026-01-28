"use client";

import { motion } from "framer-motion";

interface ScoreCardProps {
  score: number;
  summary: string;
}

export default function ScoreCard({ score, summary }: ScoreCardProps) {
  const getScoreColor = (s: number) => {
    if (s >= 80) return "from-green-500 to-emerald-500";
    if (s >= 60) return "from-yellow-500 to-orange-500";
    return "from-red-500 to-pink-500";
  };

  const getScoreLabelColor = (s: number) => {
    if (s >= 80) return "text-green-400";
    if (s >= 60) return "text-yellow-400";
    return "text-red-400";
  };

  const getScoreLabel = (s: number) => {
    if (s >= 80) return "Excellent";
    if (s >= 60) return "Good";
    return "Needs Work";
  };

  return (
    <motion.div
      className="sticky top-6 bg-dark-800 border border-dark-700 rounded-2xl p-8 text-center space-y-6 h-fit"
      whileHover={{ scale: 1.02 }}
      transition={{ duration: 0.3 }}
    >
      {/* Score Circle */}
      <div className="relative w-40 h-40 mx-auto">
        <svg className="w-full h-full transform -rotate-90" viewBox="0 0 160 160">
          <circle
            cx="80"
            cy="80"
            r="70"
            fill="none"
            stroke="#2d3666"
            strokeWidth="8"
          />
          <motion.circle
            cx="80"
            cy="80"
            r="70"
            fill="none"
            stroke="url(#scoreGradient)"
            strokeWidth="8"
            strokeDasharray={`${(score / 100) * 440} 440`}
            initial={{ strokeDasharray: "0 440" }}
            animate={{ strokeDasharray: `${(score / 100) * 440} 440` }}
            transition={{ duration: 1.5, ease: "easeOut" }}
            strokeLinecap="round"
          />
          <defs>
            <linearGradient id="scoreGradient" x1="0%" y1="0%" x2="100%" y2="100%">
              <stop offset="0%" stopColor="#3b82f6" />
              <stop offset="100%" stopColor="#06b6d4" />
            </linearGradient>
          </defs>
        </svg>
        <div className="absolute inset-0 flex items-center justify-center">
          <motion.div
            className="text-center"
            initial={{ scale: 0, opacity: 0 }}
            animate={{ scale: 1, opacity: 1 }}
            transition={{ delay: 0.5, duration: 0.5 }}
          >
            <div className="text-5xl font-bold text-accent-cyan">{score}</div>
            <div className="text-sm text-gray-400">/100</div>
          </motion.div>
        </div>
      </div>

      {/* Label */}
      <div className={`text-3xl font-bold ${getScoreLabelColor(score)}`}>
        {getScoreLabel(score)}
      </div>

      {/* Summary */}
      <div className="text-sm text-gray-300 leading-relaxed">{summary}</div>

      {/* Stats */}
      <div className="pt-6 border-t border-dark-700 space-y-3">
        <div className="text-xs text-gray-500 uppercase tracking-wide">
          Score Breakdown
        </div>
        <div className="space-y-2 text-sm">
          <div className="flex justify-between items-center">
            <span className="text-gray-400">Design & UX</span>
            <span className="font-semibold text-accent-cyan">
              {Math.round(score * 0.3)}%
            </span>
          </div>
          <div className="flex justify-between items-center">
            <span className="text-gray-400">Technical SEO</span>
            <span className="font-semibold text-accent-blue">
              {Math.round(score * 0.35)}%
            </span>
          </div>
          <div className="flex justify-between items-center">
            <span className="text-gray-400">Performance</span>
            <span className="font-semibold text-accent-purple">
              {Math.round(score * 0.35)}%
            </span>
          </div>
        </div>
      </div>
    </motion.div>
  );
}
