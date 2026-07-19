import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import { projectApi } from "../../api/projectApi";
import Badge from "../../components/common/Badge";
import { ErrorState, LoadingState } from "../../components/common/DataState";

export default function ProjectDetails() {
  const { id } = useParams();
  const [project, setProject] = useState(null);
  const [tasks, setTasks] = useState(null);
  const [error, setError] = useState("");
  useEffect(() => {
    projectApi.getProject(id).then(setProject).catch((err) => setError(err.response?.data?.message || "Project not found"));
    projectApi.getProjectTasks(id).then(setTasks).catch(() => setTasks({ items: [] }));
  }, [id]);
  if (error) return <ErrorState message={error} />;
  if (!project) return <LoadingState />;
  return (
    <section>
      <div className="rounded-md border border-slate-200 bg-white p-6"><h1 className="text-2xl font-semibold text-ink">{project.name}</h1><p className="mt-3 text-sm text-slate-600">{project.description || "No description"}</p><div className="mt-4 flex gap-2"><Badge value={project.status} /><Badge value={project.priority} /></div></div>
      <h2 className="mt-6 text-lg font-semibold text-ink">Project Tasks</h2>
      <div className="mt-3 rounded-md border border-slate-200 bg-white p-4">{tasks?.items?.length ? tasks.items.map((task) => <div className="flex justify-between border-b border-slate-100 py-2 text-sm" key={task.id}><span>{task.title}</span><Badge value={task.status} /></div>) : <span className="text-sm text-slate-500">No tasks yet</span>}</div>
    </section>
  );
}

