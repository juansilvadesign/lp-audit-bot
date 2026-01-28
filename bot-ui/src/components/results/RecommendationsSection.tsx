"use client";

import { motion } from "framer-motion";
import { Recommendation } from "@/lib/types";
import { useState } from "react";
import BusinessImpactDisplay from "./BusinessImpactDisplay";

interface RecommendationsSectionProps {
  recommendations: Recommendation[];
}

const CATEGORY_COLORS: {
  [key: string]: { icon: string; gradient: string; bg: string };
} = {
  "Visual Hierarchy": {
    icon: "🎨",
    gradient: "from-purple-500 to-pink-500",
    bg: "bg-purple-500 bg-opacity-10",
  },
  "Technical SEO": {
    icon: "🔍",
    gradient: "from-blue-500 to-cyan-500",
    bg: "bg-blue-500 bg-opacity-10",
  },
  "Code Efficiency": {
    icon: "⚡",
    gradient: "from-yellow-500 to-orange-500",
    bg: "bg-yellow-500 bg-opacity-10",
  },
  "UX/Conversion": {
    icon: "💡",
    gradient: "from-green-500 to-emerald-500",
    bg: "bg-green-500 bg-opacity-10",
  },
  Performance: {
    icon: "🚀",
    gradient: "from-cyan-500 to-blue-500",
    bg: "bg-cyan-500 bg-opacity-10",
  },
};

export default function RecommendationsSection({
  recommendations,
}: RecommendationsSectionProps) {
  const [expandedIdx, setExpandedIdx] = useState<number | null>(null);

  const getCategoryStyle = (category: string) => {
    return (
      CATEGORY_COLORS[category] || {
        icon: "💬",
        gradient: "from-gray-500 to-gray-600",
        bg: "bg-gray-500 bg-opacity-10",
      }
    );
  };

  return (
    <div className="bg-dark-800 border border-dark-700 rounded-2xl p-8 space-y-6">
      <div>
        <h2 className="text-3xl font-bold text-white mb-2">
          Strategic Recommendations
        </h2>
        <p className="text-gray-400">
          Actionable insights to optimize your landing page
        </p>
      </div>

      {recommendations.length === 0 ? (
        <motion.div
          className="p-8 text-center text-gray-500"
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
        >
          No recommendations at this time.
        </motion.div>
      ) : (
        <div className="space-y-3">
          {recommendations.map((rec, idx) => {
            const style = getCategoryStyle(rec.category);
            const isExpanded = expandedIdx === idx;

            return (
              <motion.div
                key={idx}
                className={`border border-dark-700 rounded-lg overflow-hidden transition-colors ${style.bg}`}
                initial={{ opacity: 0, y: 10 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: idx * 0.1 }}
              >
                <button
                  onClick={() =>
                    setExpandedIdx(isExpanded ? null : idx)
                  }
                  className="w-full p-5 flex items-start gap-4 hover:bg-dark-700 transition-colors text-left"
                >
                  <span className="text-2xl mt-1">{style.icon}</span>
                  <div className="flex-1">
                    <h3 className="font-semibold text-white">{rec.category}</h3>
                    <p className="text-sm text-gray-400 line-clamp-2 mt-1">
                      {rec.advice}
                    </p>
                  </div>
                  <motion.span
                    className="text-accent-cyan mt-1 flex-shrink-0"
                    animate={{ rotate: isExpanded ? 180 : 0 }}
                  >
                    ▼
                  </motion.span>
                </button>

                <motion.div
                  initial={{ height: 0, opacity: 0 }}
                  animate={{
                    height: isExpanded ? "auto" : 0,
                    opacity: isExpanded ? 1 : 0,
                  }}
                  transition={{ duration: 0.3 }}
                  className="overflow-hidden"
                >
                  <div className="px-5 pb-5 space-y-4 border-t border-dark-700">
                    <p className="text-gray-300 text-sm leading-relaxed">
                      {rec.advice}
                    </p>

                    {rec.business_impact && (
                      <BusinessImpactDisplay impact={rec.business_impact} type="gain" />
                    )}

                    {rec.code_snippet && (
                      <div className="space-y-2">
                        <p className="text-xs font-semibold text-gray-400 uppercase tracking-wider">
                          Implementation Example
                        </p>
                        <div className="bg-dark-900 border border-dark-700 rounded p-3 overflow-x-auto">
                          <pre className="text-xs text-gray-300 font-mono whitespace-pre-wrap break-words">
                            {rec.code_snippet}
                          </pre>
                        </div>
                      </div>
                    )}
                  </div>
                </motion.div>
              </motion.div>
            );
          })}
        </div>
      )}
    </div>
  );
}
