import {
  LayoutDashboard,
  DoorOpen,
  Camera,
  Users,
  CalendarDays,
  Eye,
  FileText,
  BarChart3,
  Settings,
  LogOut,
} from "lucide-react";
import { Link, useNavigate } from "react-router-dom";
import { useAuth } from "@/contexts/AuthContext";

type ActiveKey =
  | "overview"
  | "rooms"
  | "cameras"
  | "students"
  | "schedule"
  | "supervisors"
  | "reports"
  | "statistics"
  | "settings";

interface AppSidebarProps {
  activeKey?: ActiveKey;
}

const menuItems: { icon: typeof LayoutDashboard; label: string; key: ActiveKey; to: string }[] = [
  { icon: DoorOpen, label: "Phòng thi", key: "rooms", to: "/rooms" },
  { icon: Camera, label: "Camera", key: "cameras", to: "/" },
  { icon: Eye, label: "Giám thị", key: "supervisors", to: "/supervisors" },
  { icon: FileText, label: "Báo cáo", key: "reports", to: "/reports" },
  { icon: BarChart3, label: "Thống kê", key: "statistics", to: "/statistics" },
];

const AppSidebar = ({ activeKey = "cameras" }: AppSidebarProps) => {
  const { user, logout } = useAuth();
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate("/login", { replace: true });
  };

  return (
    <aside className="w-60 flex flex-col border-r border-border bg-card shrink-0">
      <div className="p-5 flex items-center gap-3">
        <div className="w-9 h-9 rounded-lg bg-primary flex items-center justify-center">
          <Camera className="w-5 h-5 text-primary-foreground" />
        </div>
        <div>
          <div className="font-bold text-sm text-foreground leading-tight">
            QUẢN LÝ PHÒNG THI
          </div>
          <div className="text-[11px] text-muted-foreground leading-tight">
            Hệ thống giám sát & quản lý
          </div>
        </div>
      </div>

      <nav className="flex-1 px-3 py-2 space-y-1">
        {menuItems.map((item) => {
          const active = item.key === activeKey;
          return (
            <Link
              key={item.label}
              to={item.to}
              className={`w-full flex items-center gap-3 px-3 py-2.5 rounded-lg text-sm transition-colors ${active
                ? "bg-primary text-primary-foreground font-medium"
                : "text-muted-foreground hover:bg-accent hover:text-foreground"
                }`}
            >
              <item.icon className="w-[18px] h-[18px]" />
              {item.label}
            </Link>
          );
        })}
      </nav>

      <div className="p-4 border-t border-border space-y-2">
        <div className="flex items-center gap-3 px-3 py-2">
          <div className="w-9 h-9 rounded-full bg-muted flex items-center justify-center shrink-0">
            <Users className="w-4 h-4 text-muted-foreground" />
          </div>
          <div className="min-w-0 flex-1">
            <div className="text-sm font-medium text-foreground truncate">{user?.name ?? "Admin"}</div>
            <div className="text-xs text-muted-foreground truncate">{user?.email ?? "user@example.com"}</div>
          </div>
        </div>
        <button
          type="button"
          onClick={handleLogout}
          className="w-full flex items-center gap-2 rounded-lg px-3 py-2.5 text-sm text-muted-foreground hover:text-foreground hover:bg-accent transition-colors"
        >
          <LogOut className="w-4 h-4" />
          Đăng xuất
        </button>
      </div>
    </aside>
  );
};

export default AppSidebar;
