export interface BusinessImpact {
  estimated_conversion_loss?: number;
  monthly_loss?: number;          // Primary financial metric in USD
  potential_uplift?: number;
  monthly_gain?: number;          // Primary financial metric in USD
  impact_explanation: string;
}

export interface AuditResult {
  score: number;
  summary: string;
  critical_fixes: CriticalFix[];
  recommendations: Recommendation[];
  metrics: {
    fcp?: number;
    lcp?: number;
    cls?: number;
    fid?: number;
    ttfb?: number;
    load_time?: number;
  };
  screenshot_base64?: string;
  page_info?: {
    title: string;
    meta_description: string;
    h1_headers: string[];
    h2_headers: string[];
    h3_headers: string[];
  };
  audit_timestamp?: string;
  total_estimated_monthly_loss?: number;
  total_potential_monthly_gain?: number;
  net_monthly_opportunity?: number;
  annualized_impact?: number;
  url?: string;  // Track the audited URL for report downloads
}

export interface CriticalFix {
  issue: string;
  priority: "High" | "Medium" | "Low";
  suggestion: string;
  business_impact?: BusinessImpact;
}

export interface Recommendation {
  category: string;
  advice: string;
  code_snippet?: string;
  business_impact?: BusinessImpact;
}
