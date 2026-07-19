import { Save } from "lucide-react";
import { useState } from "react";

function buildEmployeePayload(form) {
  const payload = {
    ...form,
    salary: Number(form.salary)
  };

  if (!payload.phone?.trim()) {
    payload.phone = null;
  }

  return payload;
}

export default function EmployeeForm({ initial = {}, onSubmit, saving }) {
  const [form, setForm] = useState({
    employee_code: initial.employee_code || "",
    first_name: initial.first_name || "",
    last_name: initial.last_name || "",
    email: initial.email || "",
    phone: initial.phone || "",
    department: initial.department || "",
    designation: initial.designation || "",
    salary: initial.salary || "",
    joining_date: initial.joining_date || "",
    status: initial.status || "active"
  });
  const update = (event) => setForm({ ...form, [event.target.name]: event.target.value });
  return (
    <form className="grid gap-4 rounded-md border border-slate-200 bg-white p-5 md:grid-cols-2" onSubmit={(e) => { e.preventDefault(); onSubmit(buildEmployeePayload(form)); }}>
      {["employee_code", "first_name", "last_name", "email", "phone", "department", "designation", "salary", "joining_date"].map((name) => (
        <label key={name} className="text-sm font-medium text-slate-700">
          {name.replaceAll("_", " ")}
          <input className="input mt-1" name={name} value={form[name]} onChange={update} required={!["phone"].includes(name)} type={name.includes("date") ? "date" : name === "salary" ? "number" : name === "email" ? "email" : "text"} />
        </label>
      ))}
      <label className="text-sm font-medium text-slate-700">
        status
        <select className="input mt-1" name="status" value={form.status} onChange={update}>
          <option value="active">active</option>
          <option value="inactive">inactive</option>
          <option value="on_leave">on leave</option>
        </select>
      </label>
      <div className="md:col-span-2">
        <button className="btn-primary" disabled={saving}><Save size={16} /> Save employee</button>
      </div>
    </form>
  );
}
