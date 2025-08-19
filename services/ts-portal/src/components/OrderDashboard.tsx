type Metrics = {
  window_days: number;
  revenue_last_window: number;
  orders_last_window: number;
  aov: number;
};

export default function OrderDashboard({ metrics }: { metrics: Metrics | null }) {
  if (!metrics) return <p>Loading metrics…</p>;
  return (
    <section>
      <h2>{metrics.window_days}-day Metrics</h2>
      <ul>
        <li>Revenue: ${metrics.revenue_last_window.toFixed(2)}</li>
        <li>Orders: {metrics.orders_last_window}</li>
        <li>AOV: ${metrics.aov.toFixed(2)}</li>
      </ul>
    </section>
  );
}
