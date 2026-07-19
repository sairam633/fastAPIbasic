import { Save } from "lucide-react";
import { useState } from "react";

export default function ProjectForm({ initial = {}, onSubmit, saving }) {
  const [form, setForm] = useState({
    name: initial.name || "",
    description: initial.description || "",
    status: initial.status || "planning",
    priority: initial.priority || "medium",
    start_date: initial.start_date || "",
    end_date: initial.end_date || "",
    manager_id: initial.manager_id || ""
  });
  const update = (event) => setForm({ ...form, [event.target.name]: event.target.value });
  return (
    <form className="grid gap-4 rounded-md border border-slate-200 bg-white p-5 md:grid-cols-2" onSubmit={(e) => { e.preventDefault(); onSubmit({ ...form, manager_id: Number(form.manager_id), member_ids: [] }); }}>
      <label className="text-sm font-medium text-slate-700">name<input className="input mt-1" name="name" value={form.name} onChange={update} required /></label>
      <label className="text-sm font-medium text-slate-700">manager id<input className="input mt-1" name="manager_id" value={form.manager_id} onChange={update} required type="number" /></label>
      <label className="text-sm font-medium text-slate-700">status<select className="input mt-1" name="status" value={form.status} onChange={update}><option value="planning">planning</option><option value="active">active</option><option value="on_hold">on hold</option><option value="completed">completed</option><option value="cancelled">cancelled</option></select></label>
      <label className="text-sm font-medium text-slate-700">priority<select className="input mt-1" name="priority" value={form.priority} onChange={update}><option value="low">low</option><option value="medium">medium</option><option value="high">high</option><option value="critical">critical</option></select></label>
      <label className="text-sm font-medium text-slate-700">start date<input className="input mt-1" name="start_date" type="date" value={form.start_date} onChange={update} required /></label>
      <label className="text-sm font-medium text-slate-700">end date<input className="input mt-1" name="end_date" type="date" value={form.end_date} onChange={update} /></label>
      <label className="text-sm font-medium text-slate-700 md:col-span-2">description<textarea className="input mt-1" name="description" value={form.description} onChange={update} /></label>
      <div className="md:col-span-2"><button className="btn-primary" disabled={saving}><Save size={16} /> Save project</button></div>
    </form>
  );
}

