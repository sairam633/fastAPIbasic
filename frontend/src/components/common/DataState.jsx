export function LoadingState() {
  return <div className="rounded-md border border-slate-200 bg-white p-6 text-sm text-slate-600">Loading data...</div>;
}

export function ErrorState({ message }) {
  return <div className="rounded-md border border-red-200 bg-red-50 p-6 text-sm text-red-700">{message || "Something went wrong"}</div>;
}

export function EmptyState({ message }) {
  return <div className="rounded-md border border-slate-200 bg-white p-6 text-sm text-slate-500">{message}</div>;
}

