import Badge from "../../components/common/Badge";
import { useAuth } from "../../hooks/useAuth";

export default function Profile() {
  const { user } = useAuth();
  return <section className="rounded-md border border-slate-200 bg-white p-6"><h1 className="text-2xl font-semibold text-ink">Profile</h1><div className="mt-4 space-y-3 text-sm"><div><span className="text-slate-500">Email:</span> {user.email}</div><div><span className="text-slate-500">Role:</span> <Badge value={user.role} /></div><div><span className="text-slate-500">Status:</span> {user.is_active ? "active" : "inactive"}</div></div></section>;
}

