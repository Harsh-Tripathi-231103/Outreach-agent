type Props = {
  label: string;
  value: string | number;
};

export default function KPI({ label, value }: Props) {
  return (
    <div className="card">
      <div style={{ fontSize: 12, opacity: 0.7 }}>{label}</div>
      <div style={{ fontSize: 28, fontWeight: 700 }}>{value}</div>
    </div>
  );
}
