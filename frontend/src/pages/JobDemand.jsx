
import { useCallback, useEffect, useState } from "react";

import {
  BriefcaseBusiness,
  Building2,
  MapPin,
  Layers3,
  RefreshCw,
  AlertCircle,
  Globe2
} from "lucide-react";

import {
  ResponsiveContainer,
  BarChart,
  Bar,
  CartesianGrid,
  XAxis,
  YAxis,
  Tooltip
} from "recharts";

import { getJobDemand } from "../services/api";


const formatNumber = (value) =>
  new Intl.NumberFormat("en-US").format(Number(value || 0));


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
        {formatNumber(value)}
      </h2>

      <p className="mt-2 text-xs text-slate-500">
        {subtitle}
      </p>
    </div>
  );
}


function ChartCard({ title, subtitle, data, color }) {

  const chartHeight = Math.max(280, data.length * 38);

  return (
    <div className="rounded-xl border border-slate-700 bg-slate-900 p-5">

      <h2 className="text-lg font-semibold text-white">
        {title}
      </h2>

      <p className="mb-5 mt-1 text-sm text-slate-400">
        {subtitle}
      </p>

      {data.length === 0 ? (

        <div className="flex h-64 items-center justify-center text-sm text-slate-500">
          No data available for this category.
        </div>

      ) : (

        <div style={{ height: chartHeight }}>

          <ResponsiveContainer width="100%" height="100%">

            <BarChart
              data={data}
              layout="vertical"
              margin={{
                top: 5,
                right: 25,
                left: 5,
                bottom: 5
              }}
            >

              <CartesianGrid
                strokeDasharray="3 3"
                stroke="#334155"
                horizontal={false}
              />

              <XAxis
                type="number"
                stroke="#94a3b8"
                tick={{ fontSize: 11 }}
              />

              <YAxis
                type="category"
                dataKey="name"
                width={145}
                stroke="#94a3b8"
                tick={{ fontSize: 11 }}
                tickFormatter={(value) =>
                  value.length > 23
                    ? `${value.substring(0, 21)}...`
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
                name="Job Records"
                fill={color}
                radius={[0, 6, 6, 0]}
                barSize={19}
              />

            </BarChart>

          </ResponsiveContainer>

        </div>
      )}

    </div>
  );
}


export default function JobDemand() {

  const [market, setMarket] = useState("pakistan");

  const [jobData, setJobData] = useState(null);

  const [loading, setLoading] = useState(true);

  const [error, setError] = useState("");


  const loadJobDemand = useCallback(async () => {

    try {

      setLoading(true);
      setError("");

      const result = await getJobDemand(market, 10);

      setJobData(result);

    } catch (err) {

      setError(
        err.response?.data?.detail ||
        err.message ||
        "Unable to load job demand data."
      );

    } finally {

      setLoading(false);

    }

  }, [market]);


  useEffect(() => {
    loadJobDemand();
  }, [loadJobDemand]);


  const jobTitles = jobData?.top_job_titles || [];

  const cities = jobData?.top_cities || [];

  const departments = jobData?.top_departments || [];

  const employmentTypes = jobData?.employment_types || [];


  if (loading) {

    return (
      <div className="flex min-h-[60vh] items-center justify-center">

        <div className="text-center">

          <RefreshCw
            size={32}
            className="mx-auto animate-spin text-blue-400"
          />

          <p className="mt-4 text-slate-400">
            Loading job demand analytics...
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
            Job Demand Data Error
          </h2>

        </div>

        <p className="mt-3 text-sm text-red-300">
          {error}
        </p>

        <button
          onClick={loadJobDemand}
          className="mt-5 rounded-lg bg-blue-600 px-4 py-2 text-sm text-white hover:bg-blue-500"
        >
          Retry
        </button>

      </div>
    );
  }


  return (

    <div className="space-y-8">

      {/* Page Heading */}
      <div className="flex flex-wrap items-center justify-between gap-4">

        <div>

          <h1 className="text-3xl font-bold text-white">
            Job Demand Intelligence
          </h1>

          <p className="mt-2 text-sm text-slate-400">
            Analyze popular job titles, cities, departments and employment types.
          </p>

        </div>


        <div className="flex flex-wrap gap-2">

          <button
            onClick={() => setMarket("pakistan")}
            className={`rounded-lg px-4 py-2 text-sm font-medium ${
              market === "pakistan"
                ? "bg-blue-600 text-white"
                : "border border-slate-700 bg-slate-900 text-slate-400 hover:bg-slate-800"
            }`}
          >
            Pakistan
          </button>

          <button
            onClick={() => setMarket("global")}
            className={`rounded-lg px-4 py-2 text-sm font-medium ${
              market === "global"
                ? "bg-blue-600 text-white"
                : "border border-slate-700 bg-slate-900 text-slate-400 hover:bg-slate-800"
            }`}
          >
            Global
          </button>

          <button
            onClick={loadJobDemand}
            className="flex items-center gap-2 rounded-lg border border-slate-700 bg-slate-900 px-4 py-2 text-sm text-white hover:bg-slate-800"
          >
            <RefreshCw size={15} />
            Refresh
          </button>

        </div>

      </div>


      {/* Selected Market */}
      <div className="flex items-center gap-3 rounded-xl border border-blue-500/20 bg-blue-500/5 p-4">

        <Globe2 className="text-blue-400" />

        <div>

          <p className="font-medium text-white">
            {market === "pakistan" ? "Pakistan Job Market" : "Global Job Market"}
          </p>

          <p className="text-xs text-slate-400">
            Analyzing {formatNumber(jobData?.total_records)} job records
          </p>

        </div>

      </div>


      {/* KPI Cards */}
      <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 xl:grid-cols-4">

        <StatCard
          title="Total Job Records"
          value={jobData?.total_records}
          subtitle="Records in selected dataset"
          icon={BriefcaseBusiness}
        />

        <StatCard
          title="Job Titles Shown"
          value={jobTitles.length}
          subtitle="Top job titles in this report"
          icon={BriefcaseBusiness}
        />

        <StatCard
          title="Departments Shown"
          value={departments.length}
          subtitle="Top departments in this report"
          icon={Building2}
        />

        <StatCard
          title="Cities Shown"
          value={cities.length}
          subtitle="Top cities in this report"
          icon={MapPin}
        />

      </div>


      {/* Job Demand Charts */}
      <div className="grid grid-cols-1 gap-6 xl:grid-cols-2">

        <ChartCard
          title="Top Job Titles"
          subtitle="Most frequently posted job titles"
          data={jobTitles}
          color="#3b82f6"
        />

        <ChartCard
          title="Top Cities"
          subtitle="Cities with the highest number of job records"
          data={cities}
          color="#10b981"
        />

        <ChartCard
          title="Department Distribution"
          subtitle="Job demand across different departments"
          data={departments}
          color="#a78bfa"
        />

        <ChartCard
          title="Employment Type Distribution"
          subtitle="Job records by employment category"
          data={employmentTypes}
          color="#f59e0b"
        />

      </div>


      {/* Data Note */}
      <div className="rounded-xl border border-slate-700 bg-slate-900 p-5">

        <div className="flex items-center gap-2">

          <Layers3 size={19} className="text-blue-400" />

          <h2 className="font-semibold text-white">
            Data Interpretation
          </h2>

        </div>

        <p className="mt-3 text-sm leading-6 text-slate-400">
          These charts show frequencies in the selected CSV dataset.
          They represent job records, not necessarily unique job vacancies.
          Pakistan and Global datasets have different coverage periods
          and should not be treated as directly comparable time series.
        </p>

      </div>

    </div>
  );
}
