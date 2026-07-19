import { Briefcase, CheckSquare, Users } from "lucide-react";
import { useEffect, useState } from "react";
import { dashboardApi } from "../../api/dashboardApi";
import { ErrorState, LoadingState } from "../../components/common/DataState";

function StatCard({ label, value, icon: Icon }) {
  return (
    <div className="rounded-md border border-slate-200 bg-white p-5">
      <div className="flex items-center justify-between">
        <div className="text-sm text-slate-500">{label}</div>
        <Icon className="text-blue-600" size={20} />
      </div>
      <div className="mt-3 text-3xl font-semibold text-ink">{value}</div>
    </div>
  );
}

export default function Dashboard() {
  const [stats, setStats] = useState(null);
  const [error, setError] = useState("");
  useEffect(() => {
    dashboardApi.getStats().then(setStats).catch((err) => setError(err.response?.data?.message || "Could not load dashboard"));
  }, []);
  if (error) return <ErrorState message={error} />;
  if (!stats) return <LoadingState />;
  return (
    <section>
      <h1 className="text-2xl font-semibold text-ink">Dashboard</h1>
      <div className="mt-6 grid gap-4 md:grid-cols-3">
        <StatCard label="Employees" value={stats.total_employees} icon={Users} />
        <StatCard label="Active Projects" value={stats.active_projects} icon={Briefcase} />
        <StatCard label="Completed Tasks" value={stats.completed_tasks} icon={CheckSquare} />
      </div>
      <div className="mt-6 grid gap-4 lg:grid-cols-3">
        {[
          ["Employees by Department", stats.employees_by_department],
          ["Projects by Status", stats.projects_by_status],
          ["Tasks by Status", stats.tasks_by_status]
        ].map(([title, rows]) => (
          <div key={title} className="rounded-md border border-slate-200 bg-white p-5">
            <h2 className="font-semibold text-ink">{title}</h2>
            <div className="mt-4 space-y-3">
              {rows.map((row) => <div key={row.name} className="flex justify-between text-sm"><span className="capitalize text-slate-600">{row.name}</span><strong>{row.count}</strong></div>)}
            </div>
          </div>
        ))}
      </div>
    </section>
  );
}

