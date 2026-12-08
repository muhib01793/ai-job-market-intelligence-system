
import { useCallback, useEffect, useState } from "react";

import {
  BriefcaseBusiness,
  Building2,
  Globe2,
  Database,
  RefreshCw,
  AlertCircle
} from "lucide-react";

import {
  ResponsiveContainer,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend
} from "recharts";

import { getOverview } from "../services/api";


const formatNumber = (value) => {
  return new Intl.NumberFormat("en-US").format(
    Number(value || 0)
  );
};


function StatCard({ title, value, subtitle, icon: Icon }) {
  return (
    <div className="rounded-xl border border-slate-700 bg-slate-900 p-5">
      <div className="flex items-center justify-between">
        <p className="text-sm text-slate-400">{title}</p>

        <div className="rounded-lg bg-blue-500/10 p-2">
          <Icon size={20} className="text-blue-400" />
        </div>
      </div>

      <h2 className="mt-4 text-3xl font-bold text-white">
        {value}
      </h2>

      <p className="mt-2 text-xs text-slate-500">
        {subtitle}
      </p>
    </div>
  );
}


export default function Overview() {
  const [overview, setOverview] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const loadOverview = useCallback(async () => {
    try {
      setLoading(true);
      setError("");

      const result = await getOverview();

      setOverview(result);

    } catch (err) {
      setError(
        err.response?.data?.detail ||
        err.message ||
        "Unable to load dashboard data."
      );
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    loadOverview();
  }, [loadOverview]);


  if (loading) {
    return (
      <div className="flex min-h-[60vh] items-center justify-center">
        <div className="text-center">
          <RefreshCw
            size={32}
            className="mx-auto animate-spin text-blue-400"
          />

          <p className="mt-4 text-slate-400">
            Loading market intelligence data...
          </p>
        </div>
      </div>
    );
  }


  if (error) {
    return (
      <div className="rounded-xl border border-red-500/30 bg-red-500/10 p-6">
        <div className="flex items-center gap-3">
          <AlertCircle className="text-red-400" />

          <h2 className="font-semibold text-white">
            Dashboard Data Error
          </h2>
        </div>

        <p className="mt-3 text-sm text-red-300">
          {error}
        </p>

        <button
          onClick={loadOverview}
          className="mt-5 rounded-lg bg-blue-600 px-4 py-2 text-sm font-medium text-white hover:bg-blue-500"
        >
          Retry
        </button>
      </div>
    );
  }


  const pakistan = overview?.markets?.pakistan || {};
  const global = overview?.markets?.global || {};

  const chartData = [
    {
      market: "Pakistan",
      jobs: Number(pakistan.total_jobs || 0),
      companies: Number(pakistan.unique_companies || 0)
    },
    {
      market: "Global",
      jobs: Number(global.total_jobs || 0),
      companies: Number(global.unique_companies || 0)
    }
  ];


  return (
    <div className="space-y-8">

      {/* Page Heading */}
      <div className="flex flex-wrap items-center justify-between gap-4">

        <div>
          <h1 className="text-3xl font-bold text-white">
            Market Overview
          </h1>

          <p className="mt-2 text-sm text-slate-400">
            AI-powered Pakistan and Global Job Market Intelligence
          </p>
        </div>

        <button
          onClick={loadOverview}
          className="flex items-center gap-2 rounded-lg border border-slate-700 bg-slate-900 px-4 py-2 text-sm text-white hover:bg-slate-800"
        >
          <RefreshCw size={16} />
          Refresh Data
        </button>

      </div>


      {/* KPI Cards */}
      <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 xl:grid-cols-4">

        <StatCard
          title="Total Job Records"
          value={formatNumber(overview?.total_jobs)}
          subtitle="Combined dataset records"
          icon={Database}
        />

        <StatCard
          title="Pakistan Jobs"
          value={formatNumber(pakistan.total_jobs)}
          subtitle="Pakistan dataset"
          icon={BriefcaseBusiness}
        />

        <StatCard
          title="Global Jobs"
          value={formatNumber(global.total_jobs)}
          subtitle="Global dataset"
          icon={Globe2}
        />

        <StatCard
          title="Global Companies"
          value={formatNumber(global.unique_companies)}
          subtitle="Unique company records in global dataset"
          icon={Building2}
        />

      </div>


      {/* Charts */}
      <div className="grid grid-cols-1 gap-6 xl:grid-cols-2">

        {/* Job Comparison */}
        <div className="rounded-xl border border-slate-700 bg-slate-900 p-5">

          <h2 className="text-lg font-semibold text-white">
            Job Market Comparison
          </h2>

          <p className="mb-6 mt-1 text-sm text-slate-400">
            Number of job records in each dataset
          </p>

          <div className="h-80">

            <ResponsiveContainer width="100%" height="100%">
              <BarChart
                data={chartData}
                margin={{
                  top: 10,
                  right: 15,
                  left: 0,
                  bottom: 5
                }}
              >

                <CartesianGrid
                  strokeDasharray="3 3"
                  stroke="#334155"
                />

                <XAxis
                  dataKey="market"
                  stroke="#94a3b8"
                />

                <YAxis
                  stroke="#94a3b8"
                />

                <Tooltip
                  contentStyle={{
                    backgroundColor: "#0f172a",
                    border: "1px solid #334155",
                    borderRadius: "8px",
                    color: "#ffffff"
                  }}
                />

                <Legend />

                <Bar
                  dataKey="jobs"
                  name="Job Records"
                  fill="#3b82f6"
                  radius={[6, 6, 0, 0]}
                />

              </BarChart>
            </ResponsiveContainer>

          </div>
        </div>


        {/* Company Comparison */}
        <div className="rounded-xl border border-slate-700 bg-slate-900 p-5">

          <h2 className="text-lg font-semibold text-white">
            Company Distribution
          </h2>

          <p className="mb-6 mt-1 text-sm text-slate-400">
            Unique companies recorded in each dataset
          </p>

          <div className="h-80">

            <ResponsiveContainer width="100%" height="100%">
              <BarChart
                data={chartData}
                layout="vertical"
                margin={{
                  top: 10,
                  right: 20,
                  left: 20,
                  bottom: 5
                }}
              >

                <CartesianGrid
                  strokeDasharray="3 3"
                  stroke="#334155"
                />

                <XAxis
                  type="number"
                  stroke="#94a3b8"
                />

                <YAxis
                  type="category"
                  dataKey="market"
                  stroke="#94a3b8"
                />

                <Tooltip
                  contentStyle={{
                    backgroundColor: "#0f172a",
                    border: "1px solid #334155",
                    borderRadius: "8px",
                    color: "#ffffff"
                  }}
                />

                <Legend />

                <Bar
                  dataKey="companies"
                  name="Unique Companies"
                  fill="#10b981"
                  radius={[0, 6, 6, 0]}
                />

              </BarChart>
            </ResponsiveContainer>

          </div>
        </div>

      </div>


      {/* Market Details */}
      <div className="grid grid-cols-1 gap-5 lg:grid-cols-2">

        <div className="rounded-xl border border-slate-700 bg-slate-900 p-5">

          <h2 className="text-lg font-semibold text-white">
            Pakistan Market Details
          </h2>

          <div className="mt-5 space-y-4">

            <div className="flex justify-between border-b border-slate-800 pb-3">
              <span className="text-sm text-slate-400">
                Unique Companies
              </span>

              <span className="font-medium text-white">
                {formatNumber(pakistan.unique_companies)}
              </span>
            </div>

            <div className="flex justify-between border-b border-slate-800 pb-3">
              <span className="text-sm text-slate-400">
                Unique Cities
              </span>

              <span className="font-medium text-white">
                {formatNumber(pakistan.unique_cities)}
              </span>
            </div>

            <div className="flex justify-between">
              <span className="text-sm text-slate-400">
                Latest Posting Date
              </span>

              <span className="font-medium text-white">
                {pakistan.latest_posting_date || "Not available"}
              </span>
            </div>

          </div>
        </div>


        <div className="rounded-xl border border-slate-700 bg-slate-900 p-5">

          <h2 className="text-lg font-semibold text-white">
            Global Market Details
          </h2>

          <div className="mt-5 space-y-4">

            <div className="flex justify-between border-b border-slate-800 pb-3">
              <span className="text-sm text-slate-400">
                Unique Companies
              </span>

              <span className="font-medium text-white">
                {formatNumber(global.unique_companies)}
              </span>
            </div>

            <div className="flex justify-between border-b border-slate-800 pb-3">
              <span className="text-sm text-slate-400">
                Unique Cities
              </span>

              <span className="font-medium text-white">
                {formatNumber(global.unique_cities)}
              </span>
            </div>

            <div className="flex justify-between">
              <span className="text-sm text-slate-400">
                Latest Posting Date
              </span>

              <span className="font-medium text-white">
                {global.latest_posting_date || "Not available"}
              </span>
            </div>

          </div>
        </div>

      </div>


      <p className="text-xs text-slate-500">
        Data is calculated from the available Pakistan and Global CSV datasets.
        These datasets cover different periods and are not a common time series.
      </p>

    </div>
  );
}
