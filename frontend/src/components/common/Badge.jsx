const colors = {
  admin: "bg-indigo-100 text-indigo-700",
  manager: "bg-sky-100 text-sky-700",
  employee: "bg-emerald-100 text-emerald-700",
  active: "bg-emerald-100 text-emerald-700",
  completed: "bg-emerald-100 text-emerald-700",
  high: "bg-orange-100 text-orange-700",
  critical: "bg-red-100 text-red-700",
  blocked: "bg-red-100 text-red-700",
  default: "bg-slate-100 text-slate-700"
};

export default function Badge({ value }) {
  return <span className={`badge ${colors[value] || colors.default}`}>{String(value).replaceAll("_", " ")}</span>;
}

