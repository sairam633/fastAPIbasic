import { Edit, Plus, Trash2 } from "lucide-react";
import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { taskApi } from "../../api/taskApi";
import Badge from "../../components/common/Badge";
import { EmptyState, ErrorState, LoadingState } from "../../components/common/DataState";
import { useAuth } from "../../hooks/useAuth";

export default function Tasks() {
  const { user } = useAuth();
  const [params, setParams] = useState({ page: 1, page_size: 10, status: "", priority: "" });
  const [data, setData] = useState(null);
  const [error, setError] = useState("");
  const canManage = ["admin", "manager"].includes(user?.role);
  function load() { taskApi.getTasks(params).then(setData).catch((err) => setError(err.response?.data?.message || "Could not load tasks")); }
  useEffect(load, [params.status, params.priority]);
  async function remove(id) { if (confirm("Delete this task?")) { await taskApi.deleteTask(id); load(); } }
  return (
    <section>
      <div className="flex items-center justify-between gap-3"><h1 className="text-2xl font-semibold text-ink">Tasks</h1>{canManage && <Link className="btn-primary" to="/tasks/new"><Plus size={16} /> New task</Link>}</div>
      <div className="mt-5 flex gap-3"><select className="input max-w-44" value={params.status} onChange={(e) => setParams({ ...params, status: e.target.value })}><option value="">All statuses</option><option value="todo">todo</option><option value="in_progress">in progress</option><option value="completed">completed</option><option value="blocked">blocked</option></select><select className="input max-w-44" value={params.priority} onChange={(e) => setParams({ ...params, priority: e.target.value })}><option value="">All priorities</option><option value="low">low</option><option value="medium">medium</option><option value="high">high</option><option value="critical">critical</option></select></div>
      {error && <ErrorState message={error} />}{!data && !error && <div className="mt-5"><LoadingState /></div>}{data?.items?.length === 0 && <div className="mt-5"><EmptyState message="No tasks found" /></div>}
      {data?.items?.length > 0 && <div className="mt-5 overflow-hidden rounded-md border border-slate-200 bg-white"><table className="w-full text-left text-sm"><thead className="bg-slate-50 text-slate-500"><tr><th className="p-3">Task</th><th>Status</th><th>Priority</th><th>Due</th><th className="p-3 text-right">Actions</th></tr></thead><tbody>{data.items.map((task) => <tr className="border-t border-slate-100" key={task.id}><td className="p-3">{task.title}</td><td><Badge value={task.status} /></td><td><Badge value={task.priority} /></td><td>{task.due_date || "-"}</td><td className="p-3 text-right">{canManage && <><Link className="btn-secondary mr-2" to={`/tasks/${task.id}/edit`}><Edit size={14} /></Link><button className="btn-secondary" onClick={() => remove(task.id)}><Trash2 size={14} /></button></>}</td></tr>)}</tbody></table></div>}
    </section>
  );
}

