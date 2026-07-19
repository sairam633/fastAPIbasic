import { Link } from "react-router-dom";

export default function Unauthorized() {
  return <section className="rounded-md border border-slate-200 bg-white p-8"><h1 className="text-2xl font-semibold text-ink">403 Forbidden</h1><p className="mt-2 text-sm text-slate-600">Your account is authenticated, but your role cannot access this page.</p><Link className="btn-primary mt-5" to="/">Back to dashboard</Link></section>;
}

