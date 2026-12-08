
import { useCallback, useEffect, useState } from "react";

import {
  Brain,
  Database,
  TrendingUp,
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

import { getSkills } from "../services/api";


const numberFormat = (value) =>
  new Intl.NumberFormat("en-US").format(Number(value || 0));


export default function SkillsIntelligence() {

  const [market, setMarket] = useState("pakistan");
  const [skillData, setSkillData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");


  const loadSkills = useCallback(async () => {

    try {

      setLoading(true);
      setError("");

      const result = await getSkills(market, 20);

      setSkillData(result);

    } catch (err) {

      setError(
        err.response?.data?.detail ||
        err.message ||
        "Unable to load skills data."
      );

    } finally {

      setLoading(false);

    }

  }, [market]);


  useEffect(() => {
    loadSkills();
  }, [loadSkills]);


  if (loading) {

    return (
      <div className="flex min-h-[60vh] items-center justify-center">

        <div className="text-center">

          <RefreshCw
            size={32}
            className="mx-auto animate-spin text-blue-400"
          />

          <p className="mt-4 text-slate-400">
            Analyzing job skills...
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

          <h2 className="font-semibold">
            Skills Data Error
          </h2>

        </div>

        <p className="mt-3 text-sm text-red-300">
          {error}
        </p>

        <button
          onClick={loadSkills}
          className="mt-4 rounded-lg bg-blue-600 px-4 py-2 text-white"
        >
          Retry
        </button>

      </div>
    );
  }


  const skills = skillData?.top_skills || [];

  const chartData = skills.slice(0, 15).map((item) => ({
    name: item.skill,
    jobs: item.job_count,
    percentage: item.demand_percentage
  }));

  const topSkill = skills[0];


  return (

    <div className="space-y-8">

      {/* Heading */}
      <div className="flex flex-wrap items-center justify-between gap-4">

        <div>

          <h1 className="text-3xl font-bold text-white">
            Skills Intelligence
          </h1>

          <p className="mt-2 text-sm text-slate-400">
            Discover skills mentioned in job market records.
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
            onClick={loadSkills}
            className="flex items-center gap-2 rounded-lg border border-slate-700 bg-slate-900 px-4 py-2 text-sm text-white"
          >
            <RefreshCw size={15} />
            Refresh
          </button>

        </div>

      </div>


      {/* Market information */}
      <div className="flex items-center gap-3 rounded-xl border border-blue-500/20 bg-blue-500/5 p-4">

        <Globe2 className="text-blue-400" />

        <div>

          <p className="font-medium text-white">
            {market === "pakistan" ? "Pakistan Market" : "Global Market"}
          </p>

          <p className="text-xs text-slate-400">
            Source: {skillData?.analysis_source}
          </p>

        </div>

      </div>


      {/* KPI cards */}
      <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 xl:grid-cols-3">

        <div className="rounded-xl border border-slate-700 bg-slate-900 p-5">

          <div className="flex justify-between">

            <p className="text-sm text-slate-400">
              Total Job Records
            </p>

            <Database className="text-blue-400" />

          </div>

          <h2 className="mt-4 text-3xl font-bold text-white">
            {numberFormat(skillData?.total_jobs)}
          </h2>

        </div>


        <div className="rounded-xl border border-slate-700 bg-slate-900 p-5">

          <div className="flex justify-between">

            <p className="text-sm text-slate-400">
              Skills Identified
            </p>

            <Brain className="text-purple-400" />

          </div>

          <h2 className="mt-4 text-3xl font-bold text-white">
            {numberFormat(skillData?.total_skills_found)}
          </h2>

        </div>


        <div className="rounded-xl border border-slate-700 bg-slate-900 p-5">

          <div className="flex justify-between">

            <p className="text-sm text-slate-400">
              Top Mentioned Skill
            </p>

            <TrendingUp className="text-emerald-400" />

          </div>

          <h2 className="mt-4 text-2xl font-bold text-white">
            {topSkill?.skill || "No data"}
          </h2>

          <p className="mt-2 text-xs text-slate-500">
            {numberFormat(topSkill?.job_count)} job records
          </p>

        </div>

      </div>


      {/* Skills chart */}
      <div className="rounded-xl border border-slate-700 bg-slate-900 p-5">

        <h2 className="text-lg font-semibold text-white">
          Top Skills Demand
        </h2>

        <p className="mb-5 mt-1 text-sm text-slate-400">
          Number of job records mentioning each skill.
        </p>

        {chartData.length > 0 ? (

          <div style={{ height: Math.max(350, chartData.length * 42) }}>

            <ResponsiveContainer width="100%" height="100%">

              <BarChart
                data={chartData}
                layout="vertical"
                margin={{
                  top: 5,
                  right: 30,
                  left: 15,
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
                />

                <YAxis
                  type="category"
                  dataKey="name"
                  width={135}
                  stroke="#94a3b8"
                  tick={{ fontSize: 12 }}
                />

                <Tooltip
                  contentStyle={{
                    backgroundColor: "#0f172a",
                    border: "1px solid #334155",
                    borderRadius: "8px",
                    color: "#ffffff"
                  }}
                  formatter={(value, name, props) => [
                    `${numberFormat(value)} records`,
                    "Skill mentions"
                  ]}
                />

                <Bar
                  dataKey="jobs"
                  fill="#8b5cf6"
                  radius={[0, 6, 6, 0]}
                />

              </BarChart>

            </ResponsiveContainer>

          </div>

        ) : (

          <p className="py-12 text-center text-slate-500">
            No matching skills found in this dataset.
          </p>

        )}

      </div>


      {/* Skills table */}
      <div className="overflow-x-auto rounded-xl border border-slate-700 bg-slate-900 p-5">

        <h2 className="mb-5 text-lg font-semibold text-white">
          Skills Demand Details
        </h2>

        <table className="w-full min-w-[550px] text-left text-sm">

          <thead>

            <tr className="border-b border-slate-700 text-slate-400">

              <th className="p-3">Rank</th>
              <th className="p-3">Skill</th>
              <th className="p-3">Job Records</th>
              <th className="p-3">Demand %</th>

            </tr>

          </thead>

          <tbody>

            {skills.map((item, index) => (

              <tr
                key={item.skill}
                className="border-b border-slate-800 text-slate-200"
              >

                <td className="p-3">{index + 1}</td>

                <td className="p-3 font-medium">
                  {item.skill}
                </td>

                <td className="p-3">
                  {numberFormat(item.job_count)}
                </td>

                <td className="p-3">
                  {item.demand_percentage}%
                </td>

              </tr>

            ))}

          </tbody>

        </table>

      </div>


      <div className="rounded-xl border border-slate-700 bg-slate-900 p-5">

        <h2 className="font-semibold text-white">
          How to interpret this analysis
        </h2>

        <p className="mt-3 text-sm leading-6 text-slate-400">
          {skillData?.note}
          {" "}
          Demand percentage is the percentage of analyzed job records
          that mention a skill. A job can mention multiple skills.
          Global results are based on job titles only, while Pakistan
          results use job titles and descriptions. These are not
          directly equivalent measurements.
        </p>

      </div>

    </div>

  );
}
