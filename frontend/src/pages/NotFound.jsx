import { Link } from "react-router-dom";

export default function NotFound() {
  return <section className="rounded-md border border-slate-200 bg-white p-8"><h1 className="text-2xl font-semibold text-ink">404 Not Found</h1><p className="mt-2 text-sm text-slate-600">The page you requested does not exist.</p><Link className="btn-primary mt-5" to="/">Back to dashboard</Link></section>;
}

