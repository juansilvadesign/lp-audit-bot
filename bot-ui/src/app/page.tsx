"use client";

import { useState } from "react";
import AuditForm from "@/components/AuditForm";
import AuditResults from "@/components/AuditResults";
import { AuditResult } from "@/lib/types";
import { motion } from "framer-motion";

export default function Home() {
  const [auditResult, setAuditResult] = useState<AuditResult | null>(null);
  const [showResults, setShowResults] = useState(false);

  const handleAuditComplete = (result: AuditResult) => {
    setAuditResult(result);
    setShowResults(true);
  };

  const handleReset = () => {
    setAuditResult(null);
    setShowResults(false);
  };

  return (
    <main className="min-h-screen bg-gradient-to-br from-dark-900 via-dark-800 to-dark-900">
      {/* Animated background elements */}
      <div className="fixed inset-0 overflow-hidden pointer-events-none">
        <motion.div
          className="absolute top-10 left-20 w-72 h-72 bg-accent-blue opacity-10 rounded-full blur-3xl"
          animate={{
            x: [0, 50, -50, 0],
            y: [0, 30, -30, 0],
          }}
          transition={{ duration: 10, repeat: Infinity }}
        />
        <motion.div
          className="absolute bottom-20 right-20 w-96 h-96 bg-accent-purple opacity-5 rounded-full blur-3xl"
          animate={{
            x: [0, -50, 50, 0],
            y: [0, -30, 30, 0],
          }}
          transition={{ duration: 12, repeat: Infinity }}
        />
      </div>

      {/* Content */}
      <div className="relative z-10">
        {!showResults ? (
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6 }}
          >
            <AuditForm onAuditComplete={handleAuditComplete} />
          </motion.div>
        ) : (
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ duration: 0.6 }}
          >
            {auditResult && (
              <AuditResults result={auditResult} onReset={handleReset} />
            )}
          </motion.div>
        )}
      </div>
    </main>
  );
}
