type Props = {
  title: string;
  value: string | number;
};

export default function DashboardCard({ title, value }: Props) {
  return (
    <div className="card shadow-sm p-4 text-center h-100">
      <h6 className="text-muted">{title}</h6>
      <h2 className="fw-bold text-primary">{value}</h2>
    </div>
  );
}