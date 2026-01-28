"use client";

import { motion } from "framer-motion";
import { BusinessImpact } from "@/lib/types";

interface BusinessImpactDisplayProps {
  impact: BusinessImpact;
  type: "loss" | "gain";
}

export default function BusinessImpactDisplay({
  impact,
  type,
}: BusinessImpactDisplayProps) {
  const isLoss = type === "loss";
  const currency = isLoss ? impact.monthly_loss : impact.monthly_gain;
  const percentage = isLoss
    ? impact.estimated_conversion_loss
    : impact.potential_uplift;

  const bgColor = isLoss ? "bg-red-500 bg-opacity-10" : "bg-green-500 bg-opacity-10";
  const borderColor = isLoss ? "border-red-500" : "border-green-500";
  const textColor = isLoss ? "text-red-400" : "text-green-400";
  const labelColor = isLoss ? "text-red-300" : "text-green-300";

  return (
    <motion.div
      className={`p-4 rounded-lg border ${borderColor} border-opacity-30 ${bgColor} space-y-2`}
      initial={{ opacity: 0, scale: 0.95 }}
      animate={{ opacity: 1, scale: 1 }}
      transition={{ duration: 0.3 }}
    >
      <div className="flex items-center justify-between">
        <div className="flex items-center gap-2">
          <span className="text-lg">{isLoss ? "💸" : "💰"}</span>
          <span className={`text-xs font-semibold uppercase tracking-wide ${labelColor}`}>
            {isLoss ? "Financial Loss" : "Potential Gain"}
          </span>
        </div>
      </div>

      {currency && (
        <div>
          <div className={`text-2xl font-bold ${textColor}`}>
            ${currency.toLocaleString()}/mo
          </div>
          <p className="text-xs text-gray-400">monthly {isLoss ? "loss" : "opportunity"}</p>
        </div>
      )}

      {percentage && (
        <div className="pt-2 border-t border-gray-700">
          <div className="flex items-baseline gap-1">
            <span className={`text-lg font-bold ${textColor}`}>{percentage}%</span>
            <span className="text-xs text-gray-400">
              {isLoss ? "conversion loss" : "potential uplift"}
            </span>
          </div>
        </div>
      )}

      <p className="text-sm text-gray-300 pt-2 leading-relaxed">
        {impact.impact_explanation}
      </p>
    </motion.div>
  );
}
