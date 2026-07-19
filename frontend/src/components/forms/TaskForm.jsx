import { Save } from "lucide-react";
import { useState } from "react";

export default function TaskForm({ initial = {}, onSubmit, saving }) {
  const [form, setForm] = useState({
    title: initial.title || "",
    description: initial.description || "",
    status: initial.status || "todo",
    priority: initial.priority || "medium",
    project_id: initial.project_id || "",
    assigned_employee_id: initial.assigned_employee_id || "",
    due_date: initial.due_date || ""
  });
  const update = (event) => setForm({ ...form, [event.target.name]: event.target.value });
  const submit = () => onSubmit({ ...form, project_id: Number(form.project_id), assigned_employee_id: form.assigned_employee_id ? Number(form.assigned_employee_id) : null });
  return (
    <form className="grid gap-4 rounded-md border border-slate-200 bg-white p-5 md:grid-cols-2" onSubmit={(e) => { e.preventDefault(); submit(); }}>
      <label className="text-sm font-medium text-slate-700">title<input className="input mt-1" name="title" value={form.title} onChange={update} required /></label>
      <label className="text-sm font-medium text-slate-700">project id<input className="input mt-1" name="project_id" value={form.project_id} onChange={update} required type="number" /></label>
      <label className="text-sm font-medium text-slate-700">assigned employee id<input className="input mt-1" name="assigned_employee_id" value={form.assigned_employee_id || ""} onChange={update} type="number" /></label>
      <label className="text-sm font-medium text-slate-700">due date<input className="input mt-1" name="due_date" type="date" value={form.due_date || ""} onChange={update} /></label>
      <label className="text-sm font-medium text-slate-700">status<select className="input mt-1" name="status" value={form.status} onChange={update}><option value="todo">todo</option><option value="in_progress">in progress</option><option value="completed">completed</option><option value="blocked">blocked</option></select></label>
      <label className="text-sm font-medium text-slate-700">priority<select className="input mt-1" name="priority" value={form.priority} onChange={update}><option value="low">low</option><option value="medium">medium</option><option value="high">high</option><option value="critical">critical</option></select></label>
      <label className="text-sm font-medium text-slate-700 md:col-span-2">description<textarea className="input mt-1" name="description" value={form.description} onChange={update} /></label>
      <div className="md:col-span-2"><button className="btn-primary" disabled={saving}><Save size={16} /> Save task</button></div>
    </form>
  );
}

