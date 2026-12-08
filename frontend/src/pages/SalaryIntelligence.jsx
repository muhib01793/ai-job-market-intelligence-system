
import { useCallback, useEffect, useState } from "react";

import {
  DollarSign,
  Database,
  TrendingUp,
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
  Tooltip
} from "recharts";

import { getSalaryIntelligence } from "../services/api";


const numberFormat = (value) =>
  new Intl.NumberFormat("en-US", {
    maximumFractionDigits: 2
  }).format(Number(value || 0));


export default function SalaryIntelligence() {

  const [salary, setSalary] = useState(null);
  const [selectedGroup, setSelectedGroup] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");


  const loadSalary = useCallback(async () => {
    try {
      setLoading(true);
      setError("");

      const result = await getSalaryIntelligence();

      setSalary(result);

      const groups = result.salary_groups || [];

      if (groups.length > 0) {
        setSelectedGroup(
          `${groups[0].currency}|${groups[0].period}`
        );
      }

    } catch (err) {
      setError(
        err.response?.data?.detail ||
        err.message ||
        "Unable to load salary data."
      );
    } finally {
      setLoading(false);
    }
  }, []);


  useEffect(() => {
    loadSalary();
  }, [loadSalary]);


  if (loading) {
    return (
      <div className="flex min-h-[60vh] items-center justify-center">
        <RefreshCw className="animate-spin text-blue-400" size={32} />
      </div>
    );
  }


  if (error) {
    return (
      <div className="rounded-xl border border-red-500/30 bg-red-500/10 p-6">
        <div className="flex items-center gap-2 text-white">
          <AlertCircle />
          <h2 className="font-semibold">Salary Data Error</h2>
        </div>

        <p className="mt-3 text-sm text-red-300">{error}</p>

        <button
          onClick={loadSalary}
          className="mt-4 rounded-lg bg-blue-600 px-4 py-2 text-white"
        >
          Retry
        </button>
      </div>
    );
  }


  const groups = salary?.salary_groups || [];
  const allJobs = salary?.top_paying_jobs || [];

  const activeGroup = groups.find(
    (item) =>
      `${item.currency}|${item.period}` === selectedGroup
  );

  const filteredJobs = allJobs
    .filter(
      (job) =>
        !activeGroup ||
        (
          job.currency === activeGroup.currency &&
          job.period === activeGroup.period
        )
    )
    .slice(0, 10);

  const chartData = filteredJobs.map((job) => ({
    name: job.job_title,
    salary: job.average_salary
  }));


  const Card = ({ title, value, subtitle, icon: Icon }) => (
    <div className="rounded-xl border border-slate-700 bg-slate-900 p-5">
      <div className="flex items-center justify-between">
        <p className="text-sm text-slate-400">{title}</p>
        <Icon size={20} className="text-blue-400" />
      </div>

      <h2 className="mt-4 text-3xl font-bold text-white">
        {numberFormat(value)}
      </h2>

      <p className="mt-2 text-xs text-slate-500">{subtitle}</p>
    </div>
  );


  return (
    <div className="space-y-8">

      <div className="flex flex-wrap items-center justify-between gap-4">
        <div>
          <h1 className="text-3xl font-bold text-white">
            Salary Intelligence
          </h1>

          <p className="mt-2 text-sm text-slate-400">
            Explore salary ranges across currencies and payment periods.
          </p>
        </div>

        <button
          onClick={loadSalary}
          className="flex items-center gap-2 rounded-lg border border-slate-700 bg-slate-900 px-4 py-2 text-sm text-white"
        >
          <RefreshCw size={16} />
          Refresh
        </button>
      </div>


      {/* KPI cards */}
      <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 xl:grid-cols-3">

        <Card
          title="Salary Records"
          value={salary?.total_salary_records}
          subtitle="Records with complete salary information"
          icon={Database}
        />

        <Card
          title="Currency and Period Groups"
          value={salary?.currency_period_groups}
          subtitle="Separate currency and payment-period combinations"
          icon={DollarSign}
        />

        <Card
          title="Top Paying Job Records"
          value={allJobs.length}
          subtitle="Titles with at least three salary records"
          icon={TrendingUp}
        />

      </div>


      {/* Currency and period selector */}
      <div className="rounded-xl border border-slate-700 bg-slate-900 p-5">

        <h2 className="text-lg font-semibold text-white">
          Salary Group Analysis
        </h2>

        <p className="mt-1 text-sm text-slate-400">
          Select a currency and payment period to inspect its salary data.
        </p>

        <select
          value={selectedGroup}
          onChange={(event) => setSelectedGroup(event.target.value)}
          className="mt-5 w-full max-w-md rounded-lg border border-slate-700 bg-slate-800 px-4 py-3 text-white"
        >
          {groups.map((group) => {
            const key = `${group.currency}|${group.period}`;

            return (
              <option key={key} value={key}>
                {group.currency} / {group.period}
              </option>
            );
          })}
        </select>

        {activeGroup && (
          <div className="mt-6 grid grid-cols-1 gap-4 sm:grid-cols-2 xl:grid-cols-4">

            <div className="rounded-lg bg-slate-800 p-4">
              <p className="text-xs text-slate-400">Salary Records</p>
              <p className="mt-2 text-xl font-bold text-white">
                {numberFormat(activeGroup.records)}
              </p>
            </div>

            <div className="rounded-lg bg-slate-800 p-4">
              <p className="text-xs text-slate-400">Average Salary Midpoint</p>
              <p className="mt-2 text-xl font-bold text-white">
                {numberFormat(activeGroup.average_salary)}
              </p>
            </div>

            <div className="rounded-lg bg-slate-800 p-4">
              <p className="text-xs text-slate-400">Minimum Salary</p>
              <p className="mt-2 text-xl font-bold text-white">
                {numberFormat(activeGroup.minimum_salary)}
              </p>
            </div>

            <div className="rounded-lg bg-slate-800 p-4">
              <p className="text-xs text-slate-400">Maximum Salary</p>
              <p className="mt-2 text-xl font-bold text-white">
                {numberFormat(activeGroup.maximum_salary)}
              </p>
            </div>

          </div>
        )}

      </div>


      {/* Top paying jobs chart */}
      <div className="rounded-xl border border-slate-700 bg-slate-900 p-5">

        <h2 className="text-lg font-semibold text-white">
          Top Paying Job Titles
        </h2>

        <p className="mb-5 mt-1 text-sm text-slate-400">
          Average salary midpoint for the selected currency and period.
        </p>

        {chartData.length > 0 ? (
          <div style={{ height: Math.max(300, chartData.length * 45) }}>
            <ResponsiveContainer width="100%" height="100%">
              <BarChart
                data={chartData}
                layout="vertical"
                margin={{ left: 10, right: 25 }}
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
                  width={180}
                  stroke="#94a3b8"
                  tick={{ fontSize: 11 }}
                />

                <Tooltip
                  contentStyle={{
                    backgroundColor: "#0f172a",
                    border: "1px solid #334155",
                    borderRadius: "8px",
                    color: "#ffffff"
                  }}
                  formatter={(value) => [
                    numberFormat(value),
                    "Average Salary"
                  ]}
                />

                <Bar
                  dataKey="salary"
                  fill="#10b981"
                  radius={[0, 6, 6, 0]}
                />

              </BarChart>
            </ResponsiveContainer>
          </div>
        ) : (
          <p className="py-12 text-center text-slate-500">
            No job titles with sufficient records in this group.
          </p>
        )}

      </div>


      {/* Salary groups table */}
      <div className="overflow-x-auto rounded-xl border border-slate-700 bg-slate-900 p-5">

        <h2 className="mb-5 text-lg font-semibold text-white">
          Currency and Period Summary
        </h2>

        <table className="w-full min-w-[650px] text-left text-sm">
          <thead>
            <tr className="border-b border-slate-700 text-slate-400">
              <th className="p-3">Currency</th>
              <th className="p-3">Period</th>
              <th className="p-3">Records</th>
              <th className="p-3">Average</th>
              <th className="p-3">Minimum</th>
              <th className="p-3">Maximum</th>
            </tr>
          </thead>

          <tbody>
            {groups.map((group, index) => (
              <tr
                key={`${group.currency}-${group.period}-${index}`}
                className="border-b border-slate-800 text-slate-200"
              >
                <td className="p-3 font-medium">{group.currency}</td>
                <td className="p-3">{group.period}</td>
                <td className="p-3">{group.records}</td>
                <td className="p-3">{numberFormat(group.average_salary)}</td>
                <td className="p-3">{numberFormat(group.minimum_salary)}</td>
                <td className="p-3">{numberFormat(group.maximum_salary)}</td>
              </tr>
            ))}
          </tbody>
        </table>

      </div>


      <p className="text-xs leading-5 text-slate-500">
        Salary values are kept separate by currency and payment period.
        Different currencies and periods are not directly comparable.
        The average shown is the midpoint of each reported salary range.
        Pakistan salary data is not available in the current dataset.
      </p>

    </div>
  );
}
