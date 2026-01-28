"use client";

import { motion } from "framer-motion";
import { CriticalFix } from "@/lib/types";
import clsx from "clsx";
import BusinessImpactDisplay from "./BusinessImpactDisplay";

interface CriticalFixesGridProps {
  fixes: CriticalFix[];
}

export default function CriticalFixesGrid({ fixes }: CriticalFixesGridProps) {
  const getPriorityColor = (priority: string) => {
    switch (priority) {
      case "High":
        return "from-red-500 to-red-600 text-white";
      case "Medium":
        return "from-yellow-500 to-orange-600 text-white";
      case "Low":
        return "from-blue-500 to-cyan-600 text-white";
      default:
        return "from-gray-500 to-gray-600 text-white";
    }
  };

  const getPriorityBorder = (priority: string) => {
    switch (priority) {
      case "High":
        return "border-red-500 border-opacity-30";
      case "Medium":
        return "border-yellow-500 border-opacity-30";
      case "Low":
        return "border-blue-500 border-opacity-30";
      default:
        return "border-gray-500 border-opacity-30";
    }
  };

  const getPriorityIcon = (priority: string) => {
    switch (priority) {
      case "High":
        return "🔴";
      case "Medium":
        return "🟡";
      case "Low":
        return "🟢";
      default:
        return "⚪";
    }
  };

  return (
    <div className="space-y-4">
      <div className="flex items-center justify-between">
        <h2 className="text-2xl font-bold text-white">Critical Fixes</h2>
        <span className="px-3 py-1 bg-red-500 bg-opacity-10 border border-red-500 border-opacity-30 rounded-full text-red-400 text-sm font-semibold">
          {fixes.length} Issues
        </span>
      </div>

      {fixes.length === 0 ? (
        <motion.div
          className="p-8 bg-dark-800 border border-green-500 border-opacity-30 rounded-xl text-center"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
        >
          <div className="text-3xl mb-2">✨</div>
          <p className="text-green-400 font-semibold">No Critical Issues</p>
          <p className="text-green-400 text-opacity-70 text-sm mt-1">
            Great work! Your page is in good shape.
          </p>
        </motion.div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {fixes.map((fix, idx) => (
            <motion.div
              key={idx}
              className={clsx(
                "p-5 bg-dark-800 border-l-4 rounded-lg space-y-3",
                getPriorityBorder(fix.priority)
              )}
              initial={{ opacity: 0, x: -20 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: idx * 0.1 }}
              whileHover={{ scale: 1.02 }}
            >
              <div className="flex items-start justify-between">
                <h3 className="font-semibold text-white flex-1">{fix.issue}</h3>
                <span
                  className={clsx(
                    "ml-2 px-3 py-1 rounded-full text-xs font-bold whitespace-nowrap bg-gradient-to-r",
                    getPriorityColor(fix.priority)
                  )}
                >
                  {getPriorityIcon(fix.priority)} {fix.priority}
                </span>
              </div>
              <p className="text-sm text-gray-300">{fix.suggestion}</p>

              {fix.business_impact && (
                <BusinessImpactDisplay impact={fix.business_impact} type="loss" />
              )}
            </motion.div>
          ))}
        </div>
      )}
    </div>
  );
}
