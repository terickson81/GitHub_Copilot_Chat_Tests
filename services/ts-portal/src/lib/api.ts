// Simple API base configuration (to be refactored by Copilot prompt #3)
export const ORDERS_BASE = process.env.NEXT_PUBLIC_ORDERS_URL || "http://localhost:8080";
export const ANALYTICS_BASE = process.env.NEXT_PUBLIC_ANALYTICS_URL || "http://localhost:8000";

export async function listOrders(since?: string) {
  const url = new URL(`/api/orders`, ORDERS_BASE);
  if (since) url.searchParams.set("since", since);
  const res = await fetch(url.toString());
  if (!res.ok) throw new Error(`Orders API error: ${res.status}`);
  return res.json();
}
