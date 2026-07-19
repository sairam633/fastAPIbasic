import { Edit, Plus, Trash2 } from "lucide-react";
import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { projectApi } from "../../api/projectApi";
import Badge from "../../components/common/Badge";
import { EmptyState, ErrorState, LoadingState } from "../../components/common/DataState";
import { useAuth } from "../../hooks/useAuth";

export default function Projects() {
  const { user } = useAuth();
  const [params, setParams] = useState({ page: 1, page_size: 10, status: "", priority: "" });
  const [data, setData] = useState(null);
  const [error, setError] = useState("");
  const canManage = ["admin", "manager"].includes(user?.role);
  function load() { projectApi.getProjects(params).then(setData).catch((err) => setError(err.response?.data?.message || "Could not load projects")); }
  useEffect(load, [params.page, params.status, params.priority]);
  async function remove(id) { if (confirm("Delete this project?")) { await projectApi.deleteProject(id); load(); } }
  return (
    <section>
      <div className="flex items-center justify-between gap-3"><h1 className="text-2xl font-semibold text-ink">Projects</h1>{canManage && <Link className="btn-primary" to="/projects/new"><Plus size={16} /> New project</Link>}</div>
      <div className="mt-5 flex gap-3"><select className="input max-w-44" value={params.status} onChange={(e) => setParams({ ...params, status: e.target.value })}><option value="">All statuses</option><option value="planning">planning</option><option value="active">active</option><option value="on_hold">on hold</option><option value="completed">completed</option></select><select className="input max-w-44" value={params.priority} onChange={(e) => setParams({ ...params, priority: e.target.value })}><option value="">All priorities</option><option value="low">low</option><option value="medium">medium</option><option value="high">high</option><option value="critical">critical</option></select></div>
      {error && <ErrorState message={error} />}{!data && !error && <div className="mt-5"><LoadingState /></div>}{data?.items?.length === 0 && <div className="mt-5"><EmptyState message="No projects found" /></div>}
      {data?.items?.length > 0 && <div className="mt-5 overflow-hidden rounded-md border border-slate-200 bg-white"><table className="w-full text-left text-sm"><thead className="bg-slate-50 text-slate-500"><tr><th className="p-3">Project</th><th>Status</th><th>Priority</th><th>Dates</th><th className="p-3 text-right">Actions</th></tr></thead><tbody>{data.items.map((project) => <tr className="border-t border-slate-100" key={project.id}><td className="p-3"><Link className="font-medium text-blue-700" to={`/projects/${project.id}`}>{project.name}</Link></td><td><Badge value={project.status} /></td><td><Badge value={project.priority} /></td><td>{project.start_date} to {project.end_date || "open"}</td><td className="p-3 text-right">{canManage && <><Link className="btn-secondary mr-2" to={`/projects/${project.id}/edit`}><Edit size={14} /></Link>{user.role === "admin" && <button className="btn-secondary" onClick={() => remove(project.id)}><Trash2 size={14} /></button>}</>}</td></tr>)}</tbody></table></div>}
    </section>
  );
}

