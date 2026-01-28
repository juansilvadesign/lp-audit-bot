"use client";

import { motion } from "framer-motion";

interface BusinessImpactSummaryProps {
  totalMonthlyLoss?: number;
  totalPotentialGain?: number;
  netMonthlyOpportunity?: number;
  annualizedImpact?: number;
}

// Utility for currency formatting using Intl.NumberFormat
const formatCurrency = (value: number | undefined): string => {
  if (value === undefined || value === null) return "$0";
  return new Intl.NumberFormat("en-US", {
    style: "currency",
    currency: "USD",
    minimumFractionDigits: 0,
    maximumFractionDigits: 0,
  }).format(value);
};

export default function BusinessImpactSummary({
  totalMonthlyLoss,
  totalPotentialGain,
  netMonthlyOpportunity,
  annualizedImpact,
}: BusinessImpactSummaryProps) {
  // Calculate values if not provided (for backward compatibility)
  const loss = totalMonthlyLoss ?? 0;
  const gain = totalPotentialGain ?? 0;
  const netImpact = netMonthlyOpportunity ?? (gain - loss);
  const annualized = annualizedImpact ?? (netImpact * 12);
  
  const isPositive = netImpact >= 0;
  const isHighOpportunity = netImpact > 0;

  return (
    <motion.div
      className="bg-gradient-to-r from-dark-700 to-dark-800 border border-dark-600 rounded-2xl p-8 space-y-6"
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.6 }}
    >
      <div className="flex items-center gap-3">
        <span className="text-3xl">📊</span>
        <h2 className="text-3xl font-bold text-white">Business Impact Summary</h2>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        {/* Current Loss */}
        {loss > 0 && (
          <motion.div
            className="p-6 bg-red-500 bg-opacity-10 border border-red-500 border-opacity-30 rounded-xl text-center space-y-2"
            whileHover={{ scale: 1.05 }}
            transition={{ duration: 0.3 }}
          >
            <div className="text-sm font-semibold uppercase tracking-wide text-red-300">
              Current Monthly Loss
            </div>
            <div className="text-4xl font-bold text-red-400">
              {formatCurrency(loss)}
            </div>
            <p className="text-xs text-red-300">Due to identified issues</p>
          </motion.div>
        )}

        {/* Potential Gain */}
        {gain > 0 && (
          <motion.div
            className="p-6 bg-green-500 bg-opacity-10 border border-green-500 border-opacity-30 rounded-xl text-center space-y-2"
            whileHover={{ scale: 1.05 }}
            transition={{ duration: 0.3 }}
          >
            <div className="text-sm font-semibold uppercase tracking-wide text-green-300">
              Potential Monthly Gain
            </div>
            <div className="text-4xl font-bold text-green-400">
              {formatCurrency(gain)}
            </div>
            <p className="text-xs text-green-300">By implementing recommendations</p>
          </motion.div>
        )}

        {/* Net Impact - Updated with Conditional Highlighting */}
        <motion.div
          className={`p-6 rounded-xl text-center space-y-2 border ${
            isHighOpportunity
              ? "bg-teal-500 bg-opacity-10 border-teal-500 border-opacity-30"
              : "bg-orange-500 bg-opacity-10 border-orange-500 border-opacity-30"
          }`}
          whileHover={{ scale: 1.05 }}
          transition={{ duration: 0.3 }}
        >
          <div className={`text-sm font-semibold uppercase tracking-wide ${isHighOpportunity ? "text-teal-300" : "text-orange-300"}`}>
            Net Monthly Opportunity
          </div>
          <div className={`text-4xl font-bold ${isHighOpportunity ? "text-teal-400" : "text-orange-400"}`}>
            {formatCurrency(Math.abs(netImpact))}
          </div>
          <p className={`text-xs ${isHighOpportunity ? "text-teal-300" : "text-orange-300"}`}>
            {isHighOpportunity ? "High-value upside" : "Requires attention"}
          </p>
        </motion.div>
      </div>

      {/* Annual Projection - Updated with formatCurrency */}
      <motion.div
        className="p-4 bg-dark-700 border border-dark-600 rounded-lg text-center"
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ delay: 0.3, duration: 0.5 }}
      >
        <div className="text-sm text-gray-400 mb-2">📈 Annualized Impact</div>
        <div className="text-3xl font-bold">
          <span className={isHighOpportunity ? "text-emerald-400" : "text-red-400"}>
            {formatCurrency(Math.abs(netImpact) * 12)}
          </span>
          <span className="text-gray-400 text-sm ml-2">/year</span>
        </div>
        <p className="text-xs text-gray-500 mt-2">
          Based on projections of current identified issues vs. recommended improvements
        </p>
      </motion.div>

      {/* Call to Action */}
      <motion.div
        className="p-4 bg-accent-blue bg-opacity-10 border border-accent-blue border-opacity-30 rounded-lg text-center"
        whileHover={{ scale: 1.02 }}
      >
        <p className="text-accent-cyan font-semibold mb-2">🎯 Priority:</p>
        <p className="text-sm text-gray-300">
          Focus on the{" "}
          <span className="font-bold text-accent-blue">High Priority</span> issues
          first—they typically represent the highest financial impact.
        </p>
      </motion.div>
    </motion.div>
  );
}
