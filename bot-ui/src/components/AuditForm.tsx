"use client";

import { useState } from "react";
import { useMutation } from "@tanstack/react-query";
import { auditApi } from "@/lib/api";
import { AuditResult } from "@/lib/types";
import { motion } from "framer-motion";
import LoadingSpinner from "./LoadingSpinner";

interface AuditFormProps {
  onAuditComplete: (result: AuditResult) => void;
}

export default function AuditForm({ onAuditComplete }: AuditFormProps) {
  const [url, setUrl] = useState("");
  const [error, setError] = useState("");

  const mutation = useMutation({
    mutationFn: (auditUrl: string) => auditApi.auditPage(auditUrl),
    onSuccess: (data) => {
      // Add the URL to the result for later use (report downloads)
      const resultWithUrl = { ...data, url };
      onAuditComplete(resultWithUrl);
    },
    onError: (error: any) => {
      const errorMsg =
        error.response?.data?.detail ||
        error.message ||
        "Failed to audit page. Please try again.";
      setError(errorMsg);
    },
  });

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError("");

    if (!url.trim()) {
      setError("Please enter a valid URL");
      return;
    }

    // Validate URL format
    try {
      new URL(url);
    } catch {
      setError("Please enter a valid URL (e.g., https://example.com)");
      return;
    }

    mutation.mutate(url);
  };

  return (
    <div className="min-h-screen flex items-center justify-center px-4 py-8">
      <motion.div
        className="w-full max-w-2xl"
        initial={{ opacity: 0, scale: 0.95 }}
        animate={{ opacity: 1, scale: 1 }}
        transition={{ duration: 0.5 }}
      >
        <div className="space-y-8">
          {/* Header */}
          <div className="text-center space-y-4">
            <motion.h1
              className="text-5xl md:text-6xl font-bold bg-gradient-to-r from-accent-blue via-accent-cyan to-accent-purple bg-clip-text text-transparent"
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.1, duration: 0.6 }}
            >
              Landing Page Audit
            </motion.h1>
            <motion.p
              className="text-lg text-gray-400 max-w-xl mx-auto"
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.2, duration: 0.6 }}
            >
              Get AI-powered insights on design, SEO, and performance. Powered
              by GPT-4 Vision & Lighthouse metrics.
            </motion.p>
          </div>

          {/* Form Card */}
          <motion.div
            className="bg-dark-800 border border-dark-700 rounded-2xl p-8 shadow-2xl backdrop-blur-sm"
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.3, duration: 0.6 }}
          >
            <form onSubmit={handleSubmit} className="space-y-6">
              <div className="space-y-2">
                <label
                  htmlFor="url"
                  className="block text-sm font-medium text-gray-200"
                >
                  Website URL
                </label>
                <div className="relative">
                  <input
                    id="url"
                    type="url"
                    placeholder="https://example.com"
                    value={url}
                    onChange={(e) => {
                      setUrl(e.target.value);
                      setError("");
                    }}
                    disabled={mutation.isPending}
                    className="w-full px-4 py-3 bg-dark-700 border border-dark-600 rounded-lg focus:outline-none focus:ring-2 focus:ring-accent-blue focus:border-transparent transition-all disabled:opacity-50 disabled:cursor-not-allowed text-white placeholder-gray-500"
                  />
                  {url && (
                    <motion.div
                      className="absolute right-4 top-3.5 text-accent-cyan"
                      initial={{ scale: 0 }}
                      animate={{ scale: 1 }}
                    >
                      ✓
                    </motion.div>
                  )}
                </div>
              </div>

              {error && (
                <motion.div
                  className="p-4 bg-red-500 bg-opacity-10 border border-red-500 border-opacity-50 rounded-lg text-red-400 text-sm"
                  initial={{ opacity: 0, y: -10 }}
                  animate={{ opacity: 1, y: 0 }}
                >
                  {error}
                </motion.div>
              )}

              <motion.button
                type="submit"
                disabled={mutation.isPending || !url.trim()}
                className="w-full py-3 px-6 bg-gradient-to-r from-accent-blue to-accent-cyan rounded-lg font-semibold text-white shadow-lg hover:shadow-xl disabled:opacity-50 disabled:cursor-not-allowed transition-all flex items-center justify-center gap-2"
                whileHover={{ scale: 1.02 }}
                whileTap={{ scale: 0.98 }}
              >
                {mutation.isPending ? (
                  <>
                    <LoadingSpinner />
                    Auditing...
                  </>
                ) : (
                  <>
                    <span>🚀</span> Run Audit
                  </>
                )}
              </motion.button>

              {/* Test Button - for development without API tokens
              <motion.button
                type="button"
                onClick={async () => {
                  try {
                    const response = await fetch("http://localhost:8000/audit/test", {
                      method: "POST",
                    });
                    const data = await response.json();
                    const resultWithUrl = { ...data, url: "https://test.example.com" };
                    onAuditComplete(resultWithUrl);
                  } catch (error) {
                    setError("Failed to load test data. Make sure backend is running.");
                  }
                }}
                disabled={mutation.isPending}
                className="w-full py-2 px-6 bg-gray-700 hover:bg-gray-600 text-gray-200 rounded-lg font-semibold shadow-md transition-all flex items-center justify-center gap-2 disabled:opacity-50"
                whileHover={{ scale: 1.02 }}
                whileTap={{ scale: 0.98 }}
              >
                <span>🧪</span> Test with Demo Data (No API Tokens)
              </motion.button>
              */}

              <p className="text-center text-xs text-gray-500">
                Analysis typically takes 30-60 seconds
              </p>
            </form>
          </motion.div>

          {/* Features */}
          <motion.div
            className="grid grid-cols-1 md:grid-cols-3 gap-4"
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.4, duration: 0.6 }}
          >
            {[
              {
                icon: "🎨",
                title: "Design Analysis",
                desc: "Visual hierarchy & CTA optimization",
              },
              {
                icon: "🔍",
                title: "SEO Audit",
                desc: "Meta tags & semantic HTML review",
              },
              {
                icon: "⚡",
                title: "Performance",
                desc: "Core Web Vitals & load metrics",
              },
            ].map((feature, idx) => (
              <div
                key={idx}
                className="p-4 bg-dark-800 border border-dark-700 rounded-lg text-center"
              >
                <div className="text-2xl mb-2">{feature.icon}</div>
                <h3 className="font-semibold text-gray-200">{feature.title}</h3>
                <p className="text-xs text-gray-400 mt-1">{feature.desc}</p>
              </div>
            ))}
          </motion.div>
        </div>
      </motion.div>
    </div>
  );
}
