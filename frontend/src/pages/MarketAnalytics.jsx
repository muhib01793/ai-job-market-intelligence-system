
import { useCallback, useEffect, useState } from "react";

import {
  TrendingUp,
  Database,
  Globe2,
  RefreshCw,
  AlertCircle,
  MapPin
} from "lucide-react";

import {
  ResponsiveContainer,
  BarChart,
  Bar,
  LineChart,
  Line,
  CartesianGrid,
  XAxis,
  YAxis,
  Tooltip
} from "recharts";

import { getMarketAnalytics } from "../services/api";


const formatNumber = (value) =>
  new Intl.NumberFormat("en-US").format(Number(value || 0));


function DistributionChart({ title, description, data, color }) {
  const chartHeight = Math.max(280, data.length * 38);

  return (
    <div className="rounded-xl border border-slate-700 bg-slate-900 p-5">
      <h2 className="text-lg font-semibold text-white">{title}</h2>

      <p className="mb-5 mt-1 text-sm text-slate-400">
        {description}
      </p>

      {data.length === 0 ? (
        <div className="flex h-64 items-center justify-center text-sm text-slate-500">
          No data available for this market.
        </div>
      ) : (
        <div style={{ height: chartHeight }}>
          <ResponsiveContainer width="100%" height="100%">
            <BarChart
              data={data}
              layout="vertical"
              margin={{ top: 5, right: 25, left: 5, bottom: 5 }}
            >
              <CartesianGrid
                strokeDasharray="3 3"
                stroke="#334155"
                horizontal={false}
              />

              <XAxis type="number" stroke="#94a3b8" />

              <YAxis
                type="category"
                dataKey="name"
                width={125}
                stroke="#94a3b8"
                tick={{ fontSize: 11 }}
                tickFormatter={(value) =>
                  value.length > 20
                    ? `${value.substring(0, 18)}...`
                    : value
                }
              />

              <Tooltip
                contentStyle={{
                  backgroundColor: "#0f172a",
                  border: "1px solid #334155",
                  borderRadius: "8px",
                  color: "#ffffff"
                }}
                formatter={(value) => [
                  formatNumber(value),
                  "Job Records"
                ]}
              />

              <Bar
                dataKey="count"
                fill={color}
                radius={[0, 6, 6, 0]}
              />
            </BarChart>
          </ResponsiveContainer>
        </div>
      )}
    </div>
  );
}


export default function MarketAnalytics() {
  const [market, setMarket] = useState("pakistan");
  const [analytics, setAnalytics] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const loadAnalytics = useCallback(async () => {
    try {
      setLoading(true);
      setError("");

      const result = await getMarketAnalytics(market, 15);

      setAnalytics(result);
    } catch (err) {
      setError(
        err.response?.data?.detail ||
        err.message ||
        "Unable to load market analytics."
      );
    } finally {
      setLoading(false);
    }
  }, [market]);

  useEffect(() => {
    loadAnalytics();
  }, [loadAnalytics]);

  if (loading) {
    return (
      <div className="flex min-h-[60vh] items-center justify-center">
        <div className="text-center">
          <RefreshCw
            size={32}
            className="mx-auto animate-spin text-blue-400"
          />
          <p className="mt-4 text-slate-400">
            Loading market analytics...
          </p>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="rounded-xl border border-red-500/30 bg-red-500/10 p-6">
        <div className="flex items-center gap-2 text-white">
          <AlertCircle />
          <h2 className="font-semibold">Market Analytics Error</h2>
        </div>

        <p className="mt-3 text-sm text-red-300">{error}</p>

        <button
          onClick={loadAnalytics}
          className="mt-4 rounded-lg bg-blue-600 px-4 py-2 text-white"
        >
          Retry
        </button>
      </div>
    );
  }

  const monthly = analytics?.monthly_trends || [];
  const yearly = analytics?.yearly_trends || [];
  const countries = analytics?.country_distribution || [];
  const employment = analytics?.employment_distribution || [];
  const workplace = analytics?.workplace_distribution || [];
  const departments = analytics?.department_distribution || [];
  const cities = analytics?.city_distribution || [];

  const totalMonthlyRecords = monthly.reduce(
    (sum, item) => sum + Number(item.job_count || 0),
    0
  );

  return (
    <div className="space-y-8">

      {/* Header */}
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div>
          <h1 className="text-3xl font-bold text-white">
            Market Analytics
          </h1>

          <p className="mt-2 text-sm text-slate-400">
            Explore posting trends and job market distributions.
          </p>
        </div>

        <div className="flex flex-wrap gap-2">
          <button
            onClick={() => setMarket("pakistan")}
            className={`rounded-lg px-4 py-2 text-sm ${
              market === "pakistan"
                ? "bg-blue-600 text-white"
                : "border border-slate-700 bg-slate-900 text-slate-400"
            }`}
          >
            Pakistan
          </button>

          <button
            onClick={() => setMarket("global")}
            className={`rounded-lg px-4 py-2 text-sm ${
              market === "global"
                ? "bg-blue-600 text-white"
                : "border border-slate-700 bg-slate-900 text-slate-400"
            }`}
          >
            Global
          </button>

          <button
            onClick={loadAnalytics}
            className="flex items-center gap-2 rounded-lg border border-slate-700 bg-slate-900 px-4 py-2 text-sm text-white"
          >
            <RefreshCw size={15} />
            Refresh
          </button>
        </div>
      </div>

      {/* Market Information */}
      <div className="flex items-center gap-3 rounded-xl border border-blue-500/20 bg-blue-500/5 p-4">
        <Globe2 className="text-blue-400" />

        <div>
          <p className="font-medium text-white">
            {market === "pakistan" ? "Pakistan Market" : "Global Market"}
          </p>

          <p className="text-xs text-slate-400">
            {formatNumber(analytics?.total_jobs)} job records
          </p>
        </div>
      </div>

      {/* KPI Cards */}
      <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 xl:grid-cols-3">

        <div className="rounded-xl border border-slate-700 bg-slate-900 p-5">
          <div className="flex justify-between">
            <p className="text-sm text-slate-400">Total Job Records</p>
            <Database size={20} className="text-blue-400" />
          </div>

          <h2 className="mt-4 text-3xl font-bold text-white">
            {formatNumber(analytics?.total_jobs)}
          </h2>
        </div>

        <div className="rounded-xl border border-slate-700 bg-slate-900 p-5">
          <div className="flex justify-between">
            <p className="text-sm text-slate-400">Monthly Data Points</p>
            <TrendingUp size={20} className="text-emerald-400" />
          </div>

          <h2 className="mt-4 text-3xl font-bold text-white">
            {formatNumber(monthly.length)}
          </h2>
        </div>

        <div className="rounded-xl border border-slate-700 bg-slate-900 p-5">
          <div className="flex justify-between">
            <p className="text-sm text-slate-400">
              Records with Valid Posting Dates
            </p>
            <MapPin size={20} className="text-purple-400" />
          </div>

          <h2 className="mt-4 text-3xl font-bold text-white">
            {formatNumber(totalMonthlyRecords)}
          </h2>
        </div>

      </div>

      {/* Monthly Trend */}
      <div className="rounded-xl border border-slate-700 bg-slate-900 p-5">
        <h2 className="text-lg font-semibold text-white">
          Monthly Job Posting Trends
        </h2>

        <p className="mb-5 mt-1 text-sm text-slate-400">
          Number of job records grouped by posting month.
        </p>

        {monthly.length > 0 ? (
          <div className="h-80">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={monthly}>
                <CartesianGrid
                  strokeDasharray="3 3"
                  stroke="#334155"
                />

                <XAxis
                  dataKey="month"
                  stroke="#94a3b8"
                  tick={{ fontSize: 10 }}
                  angle={-35}
                  textAnchor="end"
                  height={65}
                />

                <YAxis stroke="#94a3b8" />

                <Tooltip
                  contentStyle={{
                    backgroundColor: "#0f172a",
                    border: "1px solid #334155",
                    borderRadius: "8px",
                    color: "#ffffff"
                  }}
                />

                <Line
                  type="monotone"
                  dataKey="job_count"
                  name="Job Records"
                  stroke="#3b82f6"
                  strokeWidth={3}
                  dot={{ r: 3 }}
                />
              </LineChart>
            </ResponsiveContainer>
          </div>
        ) : (
          <p className="py-12 text-center text-slate-500">
            No monthly posting dates available.
          </p>
        )}
      </div>

      {/* Yearly Trend */}
      <div className="rounded-xl border border-slate-700 bg-slate-900 p-5">
        <h2 className="text-lg font-semibold text-white">
          Yearly Job Posting Trends
        </h2>

        <p className="mb-5 mt-1 text-sm text-slate-400">
          Annual distribution of available job records.
        </p>

        {yearly.length > 0 ? (
          <div className="h-72">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={yearly}>
                <CartesianGrid
                  strokeDasharray="3 3"
                  stroke="#334155"
                />

                <XAxis
                  dataKey="year"
                  stroke="#94a3b8"
                />

                <YAxis stroke="#94a3b8" />

                <Tooltip
                  contentStyle={{
                    backgroundColor: "#0f172a",
                    border: "1px solid #334155",
                    borderRadius: "8px",
                    color: "#ffffff"
                  }}
                />

                <Bar
                  dataKey="job_count"
                  name="Job Records"
                  fill="#8b5cf6"
                  radius={[6, 6, 0, 0]}
                />
              </BarChart>
            </ResponsiveContainer>
          </div>
        ) : (
          <p className="py-12 text-center text-slate-500">
            No yearly posting data available.
          </p>
        )}
      </div>

      {/* Distribution Charts */}
      <div className="grid grid-cols-1 gap-6 xl:grid-cols-2">

        <DistributionChart
          title="Country Distribution"
          description="Job records by country"
          data={countries}
          color="#3b82f6"
        />

        <DistributionChart
          title="Employment Type Distribution"
          description="Job records by employment category"
          data={employment}
          color="#10b981"
        />

        <DistributionChart
          title="Workplace Type Distribution"
          description="Onsite, remote and hybrid job records"
          data={workplace}
          color="#a78bfa"
        />

        <DistributionChart
          title="Department Distribution"
          description="Job records by department"
          data={departments}
          color="#f59e0b"
        />

        <DistributionChart
          title="City Distribution"
          description="Job records by city"
          data={cities}
          color="#06b6d4"
        />

      </div>

      <div className="rounded-xl border border-slate-700 bg-slate-900 p-5">
        <h2 className="font-semibold text-white">
          Data Interpretation
        </h2>

        <p className="mt-3 text-sm leading-6 text-slate-400">
          These charts represent the available CSV records, not necessarily
          all vacancies in the real-world labor market. The Pakistan data
          covers 2019–2021, while the Global sample covers 2026. Their
          timelines should not be combined into a single market trend.
        </p>
      </div>

    </div>
  );
}
