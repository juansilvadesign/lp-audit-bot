"use client";

import { motion } from "framer-motion";

interface MetricsDisplayProps {
  metrics: {
    fcp?: number;
    lcp?: number;
    cls?: number;
    fid?: number;
    ttfb?: number;
    load_time?: number;
  };
}

export default function MetricsDisplay({ metrics }: MetricsDisplayProps) {
  const formatMetric = (value: number | undefined, unit: string) => {
    if (!value) return "N/A";
    return `${(value / 1000).toFixed(2)}${unit}`;
  };

  const getMetricColor = (metricName: string, value: number | undefined) => {
    if (!value) return "text-gray-400";
    
    switch (metricName) {
      case "LCP":
        return value <= 2500 ? "text-green-400" : value <= 4000 ? "text-yellow-400" : "text-red-400";
      case "FCP":
        return value <= 1800 ? "text-green-400" : value <= 3000 ? "text-yellow-400" : "text-red-400";
      case "TTFB":
        return value <= 600 ? "text-green-400" : value <= 1200 ? "text-yellow-400" : "text-red-400";
      case "FID":
        return value <= 100 ? "text-green-400" : value <= 300 ? "text-yellow-400" : "text-red-400";
      case "CLS":
        return value <= 0.1 ? "text-green-400" : value <= 0.25 ? "text-yellow-400" : "text-red-400";
      default:
        return "text-gray-400";
    }
  };

  const metricsList = [
    { name: "Largest Contentful Paint (LCP)", key: "lcp", unit: "s" },
    { name: "First Contentful Paint (FCP)", key: "fcp", unit: "s" },
    { name: "Time to First Byte (TTFB)", key: "ttfb", unit: "s" },
    { name: "First Input Delay (FID)", key: "fid", unit: "s" },
    { name: "Cumulative Layout Shift (CLS)", key: "cls", unit: "" },
    { name: "Total Load Time", key: "load_time", unit: "s" },
  ];

  return (
    <div className="bg-dark-800 border border-dark-700 rounded-2xl p-8 space-y-6">
      <div>
        <h2 className="text-2xl font-bold text-white mb-2">Performance Metrics</h2>
        <p className="text-gray-400">Core Web Vitals and performance indicators</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {metricsList.map((metric, idx) => {
          const value = metrics[metric.key as keyof typeof metrics];
          const color = getMetricColor(metric.name.split(" ")[0], value);

          return (
            <motion.div
              key={idx}
              className="p-5 bg-dark-700 border border-dark-600 rounded-lg space-y-2"
              initial={{ opacity: 0, scale: 0.95 }}
              animate={{ opacity: 1, scale: 1 }}
              transition={{ delay: idx * 0.05 }}
              whileHover={{ scale: 1.02 }}
            >
              <p className="text-sm text-gray-400">{metric.name}</p>
              <div className={`text-2xl font-bold ${color}`}>
                {metric.key === "cls"
                  ? (value?.toFixed(3) || "N/A")
                  : formatMetric(value, metric.unit)}
              </div>
            </motion.div>
          );
        })}
      </div>
    </div>
  );
}
