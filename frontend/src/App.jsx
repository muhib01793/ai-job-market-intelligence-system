
import {
  LayoutDashboard,
  BriefcaseBusiness,
  ChartNoAxesCombined,
  BrainCircuit,
  Users,
  Settings,
  Search,
  Bell,
  MapPin,
  DollarSign,
  Building2,
} from "lucide-react";

import { NavLink, Routes, Route, Navigate } from "react-router-dom";

import Overview from "./pages/Overview";
import JobDemand from "./pages/JobDemand";
import SalaryIntelligence from "./pages/SalaryIntelligence";
import SkillsIntelligence from "./pages/SkillsIntelligence";
import MarketAnalytics from "./pages/MarketAnalytics";
import CareerInsights from "./pages/CareerInsights";

const navigation = [
  { name: "Overview", path: "/overview", icon: LayoutDashboard },
  { name: "Job Demand", path: "/job-demand", icon: BriefcaseBusiness },
  { name: "Salary Intelligence", path: "/salary", icon: DollarSign },
  { name: "Skills Intelligence", path: "/skills", icon: BrainCircuit },
  { name: "Market Analytics", path: "/analytics", icon: ChartNoAxesCombined },
  { name: "Career Insights", path: "/career-insights", icon: Users },
];

function App() {
  return (
    <div className="min-h-screen bg-[#0b1120] text-slate-200">
      <div className="flex min-h-screen">

        {/* Sidebar */}
        <aside className="hidden w-64 shrink-0 border-r border-slate-800 bg-[#0f172a] p-5 lg:block">
          <div className="mb-10 flex items-center gap-3">
            <div className="rounded-xl bg-blue-600 p-2">
              <BrainCircuit size={25} className="text-white" />
            </div>

            <div>
              <h1 className="text-sm font-bold text-white">
                JobMarket AI
              </h1>
              <p className="text-xs text-slate-400">
                Intelligence Platform
              </p>
            </div>
          </div>

          <p className="mb-4 text-xs font-semibold uppercase tracking-wider text-slate-500">
            Main Menu
          </p>

          <nav className="space-y-2">
            {navigation.map((item) => {
              const Icon = item.icon;

              return (
                <NavLink
                  key={item.path}
                  to={item.path}
                  className={({ isActive }) =>
                    `flex items-center gap-3 rounded-xl px-4 py-3 text-sm transition ${
                      isActive
                        ? "bg-blue-600 text-white"
                        : "text-slate-400 hover:bg-slate-800 hover:text-white"
                    }`
                  }
                >
                  <Icon size={19} />
                  {item.name}
                </NavLink>
              );
            })}
          </nav>

          <div className="mt-12 border-t border-slate-800 pt-5">
            <button className="flex items-center gap-3 px-4 py-3 text-sm text-slate-400 hover:text-white">
              <Settings size={19} />
              Settings
            </button>
          </div>
        </aside>

        {/* Main Content */}
        <main className="min-w-0 flex-1">

          <header className="flex flex-wrap items-center justify-between gap-4 border-b border-slate-800 bg-[#0f172a] px-5 py-5 lg:px-8">
            <div>
              <h2 className="text-xl font-bold text-white">
                AI Job Market Intelligence
              </h2>
              <p className="text-sm text-slate-400">
                Pakistan and Global Job Market Analysis
              </p>
            </div>

            <div className="flex items-center gap-4">
              <div className="hidden items-center gap-2 rounded-xl border border-slate-700 px-3 py-2 sm:flex">
                <Search size={17} className="text-slate-400" />
                <span className="text-sm text-slate-400">
                  Search insights...
                </span>
              </div>

              <button className="rounded-xl border border-slate-700 p-2">
                <Bell size={19} />
              </button>

              <div className="flex h-9 w-9 items-center justify-center rounded-full bg-blue-600 font-bold text-white">
                AI
              </div>
            </div>
          </header>

          <section className="p-5 lg:p-8">
            <Routes>
              <Route path="/" element={<Navigate to="/overview" replace />} />
              <Route path="/overview" element={<Overview />} />
              <Route path="/job-demand" element={<JobDemand />} />
              <Route path="/salary" element={<SalaryIntelligence />} />
              <Route path="/skills" element={<SkillsIntelligence />} />
              <Route path="/analytics" element={<MarketAnalytics />} />
              <Route path="/career-insights" element={<CareerInsights />} />
              <Route path="*" element={<Navigate to="/overview" replace />} />
            </Routes>
          </section>

        </main>
      </div>
    </div>
  );
}

export default App;
