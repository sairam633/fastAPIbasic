import { Edit, Plus, Search, Trash2 } from "lucide-react";
import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { employeeApi } from "../../api/employeeApi";
import Badge from "../../components/common/Badge";
import { EmptyState, ErrorState, LoadingState } from "../../components/common/DataState";
import { useAuth } from "../../hooks/useAuth";

export default function Employees() {
  const { user } = useAuth();
  const [params, setParams] = useState({ page: 1, page_size: 10, search: "", status: "" });
  const [data, setData] = useState(null);
  const [error, setError] = useState("");
  const canManage = ["admin", "manager"].includes(user?.role);

  function load() {
    setError("");
    employeeApi.getEmployees(params).then(setData).catch((err) => setError(err.response?.data?.message || "Could not load employees"));
  }
  useEffect(load, [params.page, params.status]);

  async function remove(id) {
    if (!confirm("Delete this employee?")) return;
    await employeeApi.deleteEmployee(id);
    load();
  }

  return (
    <section>
      <div className="flex flex-wrap items-center justify-between gap-3">
        <h1 className="text-2xl font-semibold text-ink">Employees</h1>
        {canManage && <Link className="btn-primary" to="/employees/new"><Plus size={16} /> New employee</Link>}
      </div>
      <div className="mt-5 flex gap-3">
        <div className="relative flex-1"><Search className="absolute left-3 top-2.5 text-slate-400" size={16} /><input className="input pl-9" placeholder="Search employees" value={params.search} onChange={(e) => setParams({ ...params, search: e.target.value })} onKeyDown={(e) => e.key === "Enter" && load()} /></div>
        <select className="input max-w-44" value={params.status} onChange={(e) => setParams({ ...params, status: e.target.value, page: 1 })}><option value="">All statuses</option><option value="active">active</option><option value="inactive">inactive</option><option value="on_leave">on leave</option></select>
      </div>
      {error && <ErrorState message={error} />}
      {!data && !error && <div className="mt-5"><LoadingState /></div>}
      {data?.items?.length === 0 && <div className="mt-5"><EmptyState message="No employees found" /></div>}
      {data?.items?.length > 0 && (
        <div className="mt-5 overflow-hidden rounded-md border border-slate-200 bg-white">
          <table className="w-full text-left text-sm">
            <thead className="bg-slate-50 text-slate-500"><tr><th className="p-3">Code</th><th>Name</th><th>Department</th><th>Status</th><th className="text-right p-3">Actions</th></tr></thead>
            <tbody>{data.items.map((employee) => (
              <tr className="border-t border-slate-100" key={employee.id}>
                <td className="p-3"><Link className="font-medium text-blue-700" to={`/employees/${employee.id}`}>{employee.employee_code}</Link></td>
                <td>{employee.first_name} {employee.last_name}<div className="text-xs text-slate-500">{employee.email}</div></td>
                <td>{employee.department}</td><td><Badge value={employee.status} /></td>
                <td className="p-3 text-right">{canManage && <><Link className="btn-secondary mr-2" to={`/employees/${employee.id}/edit`}><Edit size={14} /></Link>{user.role === "admin" && <button className="btn-secondary" onClick={() => remove(employee.id)}><Trash2 size={14} /></button>}</>}</td>
              </tr>
            ))}</tbody>
          </table>
        </div>
      )}
    </section>
  );
}

