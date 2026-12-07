const SUPABASE_URL = (import.meta.env.VITE_SUPABASE_URL || "https://czzjtalokuaysrytqwlg.supabase.co").replace(/\/$/, "");
const SUPABASE_KEY = import.meta.env.VITE_SUPABASE_PUBLISHABLE_KEY || "";
export async function loadPortfolioRecords(projectSlug) {
  if (!SUPABASE_KEY) return [];
  const query = new URLSearchParams({ select: "id,record_type,title,region,payload,source_label,created_at", project_slug: `eq.${projectSlug}`, order: "created_at.desc" });
  const response = await fetch(`${SUPABASE_URL}/rest/v1/portfolio_demo_records?${query}`, { headers: { apikey: SUPABASE_KEY, Authorization: `Bearer ${SUPABASE_KEY}` } });
  if (!response.ok) throw new Error(`Supabase HTTP ${response.status}`);
  return response.json();
}
export async function loadPublicData() {
  if (!SUPABASE_KEY) return [];
  const query = new URLSearchParams({ select: "dataset,indicator,geography,period,value_numeric,unit,source_name,source_url", order: "dataset,indicator" });
  const response = await fetch(`${SUPABASE_URL}/rest/v1/portfolio_public_data?${query}`, { headers: { apikey: SUPABASE_KEY, Authorization: `Bearer ${SUPABASE_KEY}` } });
  if (!response.ok) throw new Error(`Supabase HTTP ${response.status}`);
  return response.json();
}
