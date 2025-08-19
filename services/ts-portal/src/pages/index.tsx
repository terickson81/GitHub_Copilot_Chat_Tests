import { useEffect, useState } from "react";
import OrderDashboard from "../components/OrderDashboard";

type Metrics = {
  window_days: number;
  revenue_last_window: number;
  orders_last_window: number;
  aov: number;
};

export default function Home() {
  const [metrics, setMetrics] = useState<Metrics | null>(null);
  useEffect(() => {
    const url = `${process.env.NEXT_PUBLIC_ANALYTICS_URL}/analytics/metrics?window_days=7`;
    fetch(url).then(r => r.json()).then(setMetrics).catch(console.error);
  }, []);
  return (
    <main style={{ padding: 24 }}>
      <h1>Copilot Testbed Portal</h1>
      <OrderDashboard metrics={metrics}/>
    </main>
  );
}
