import { BarChart3, Briefcase, CheckSquare, LogOut, Menu, UserRound, Users } from "lucide-react";
import { NavLink, Outlet } from "react-router-dom";
import { useAuth } from "../../hooks/useAuth";
import Badge from "../common/Badge";

const links = [
  { to: "/", label: "Dashboard", icon: BarChart3 },
  { to: "/employees", label: "Employees", icon: Users },
  { to: "/projects", label: "Projects", icon: Briefcase },
  { to: "/tasks", label: "Tasks", icon: CheckSquare },
  { to: "/profile", label: "Profile", icon: UserRound }
];

export default function AppLayout() {
  const { user, logout } = useAuth();
  return (
    <div className="min-h-screen bg-surface">
      <aside className="fixed inset-y-0 left-0 hidden w-64 border-r border-slate-200 bg-white lg:block">
        <div className="border-b border-slate-200 px-5 py-4">
          <div className="text-lg font-semibold text-ink">EPM System</div>
          <div className="mt-1 text-xs text-slate-500">FastAPI + MySQL learning app</div>
        </div>
        <nav className="p-3">
          {links.map(({ to, label, icon: Icon }) => (
            <NavLink key={to} to={to} className={({ isActive }) => `mb-1 flex items-center gap-3 rounded-md px-3 py-2 text-sm ${isActive ? "bg-blue-50 text-blue-700" : "text-slate-700 hover:bg-slate-50"}`}>
              <Icon size={18} /> {label}
            </NavLink>
          ))}
        </nav>
      </aside>
      <main className="lg:pl-64">
        <header className="sticky top-0 z-20 flex h-16 items-center justify-between border-b border-slate-200 bg-white px-4 lg:px-8">
          <div className="flex items-center gap-3">
            <Menu className="lg:hidden" size={20} />
            <div>
              <div className="text-sm font-semibold text-ink">{user?.email}</div>
              <Badge value={user?.role || "employee"} />
            </div>
          </div>
          <button className="btn-secondary" onClick={logout}><LogOut size={16} /> Logout</button>
        </header>
        <div className="p-4 lg:p-8">
          <Outlet />
        </div>
      </main>
    </div>
  );
}

