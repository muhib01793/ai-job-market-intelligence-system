
import { useCallback, useEffect, useState } from "react";

import {
  Brain,
  Target,
  Activity,
  TrendingUp,
  RefreshCw,
  AlertCircle,
  Sparkles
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

import {
  getEvaluation,
  predictJob
} from "../services/api";


const formatPercent = (value) =>
  `${(Number(value || 0) * 100).toFixed(2)}%`;


function getField(record, candidates) {
  if (!record || typeof record !== "object") return undefined;

  const key = Object.keys(record).find((name) =>
    candidates.includes(name.toLowerCase().replace(/[^a-z0-9]/g, ""))
  );

  return key ? record[key] : undefined;
}


function ModelCard({ title, metadata }) {
  if (!metadata) {
    return (
      <div className="rounded-xl border border-slate-700 bg-slate-900 p-5">
        <h2 className="font-semibold text-white">{title}</h2>
        <p className="mt-3 text-sm text-slate-500">
          Model metadata is unavailable.
        </p>
      </div>
    );
  }

  return (
    <div className="rounded-xl border border-slate-700 bg-slate-900 p-5">
      <h2 className="text-lg font-semibold text-white">{title}</h2>

      <p className="mt-3 text-sm text-slate-400">
        Best model
      </p>

      <h3 className="mt-1 text-xl font-bold text-blue-400">
        {metadata.best_model || "Not available"}
      </h3>

      <div className="mt-5 grid grid-cols-2 gap-4">

        <div>
          <p className="text-xs text-slate-500">Accuracy</p>
          <p className="mt-1 font-semibold text-white">
            {formatPercent(metadata.accuracy)}
          </p>
        </div>

        <div>
          <p className="text-xs text-slate-500">Macro Precision</p>
          <p className="mt-1 font-semibold text-white">
            {formatPercent(metadata.precision_macro)}
          </p>
        </div>

        <div>
          <p className="text-xs text-slate-500">Macro Recall</p>
          <p className="mt-1 font-semibold text-white">
            {formatPercent(metadata.recall_macro)}
          </p>
        </div>

        <div>
          <p className="text-xs text-slate-500">Macro F1</p>
          <p className="mt-1 font-semibold text-emerald-400">
            {formatPercent(metadata.f1_macro)}
          </p>
        </div>

      </div>

      <p className="mt-4 text-xs text-slate-500">
        Selection metric: {metadata.selection_metric || "Not specified"}
      </p>
    </div>
  );
}


export default function CareerInsights() {

  const [evaluation, setEvaluation] = useState(null);
  const [evaluationLoading, setEvaluationLoading] = useState(true);
  const [evaluationError, setEvaluationError] = useState("");

  const [market, setMarket] = useState("pakistan");
  const [jobTitle, setJobTitle] = useState("");
  const [jobDescription, setJobDescription] = useState("");

  const [prediction, setPrediction] = useState(null);
  const [predictionLoading, setPredictionLoading] = useState(false);
  const [predictionError, setPredictionError] = useState("");


  const loadEvaluation = useCallback(async () => {
    try {
      setEvaluationLoading(true);
      setEvaluationError("");

      const result = await getEvaluation("all");

      setEvaluation(result);
    } catch (err) {
      setEvaluationError(
        err.response?.data?.detail ||
        err.message ||
        "Unable to load model evaluation."
      );
    } finally {
      setEvaluationLoading(false);
    }
  }, []);


  useEffect(() => {
    loadEvaluation();
  }, [loadEvaluation]);


  const handlePrediction = async (event) => {
    event.preventDefault();

    setPrediction(null);
    setPredictionError("");

    if (!jobTitle.trim()) {
      setPredictionError("Please enter a job title.");
      return;
    }

    if (market === "pakistan" && !jobDescription.trim()) {
      setPredictionError(
        "Job description is required for Pakistan prediction."
      );
      return;
    }

    try {
      setPredictionLoading(true);

      const result = await predictJob({
        market,
        job_title: jobTitle.trim(),
        job_description: jobDescription.trim()
      });

      setPrediction(result);
    } catch (err) {
      setPredictionError(
        err.response?.data?.detail ||
        err.message ||
        "Prediction failed."
      );
    } finally {
      setPredictionLoading(false);
    }
  };


  const pakistan = evaluation?.markets?.pakistan || {};
  const global = evaluation?.markets?.global || {};

  const pakistanMeta = pakistan.best_model_metadata;
  const globalMeta = global.best_model_metadata;

  const comparisonRows = Array.isArray(
    evaluation?.overall_comparison
  )
    ? evaluation.overall_comparison
    : [];

  const comparisonChart = [
    {
      market: "Pakistan",
      f1: Number(pakistanMeta?.f1_macro || 0) * 100
    },
    {
      market: "Global",
      f1: Number(globalMeta?.f1_macro || 0) * 100
    }
  ];


  return (
    <div className="space-y-8">

      {/* Heading */}
      <div>
        <h1 className="text-3xl font-bold text-white">
          Career Insights & ML Intelligence
        </h1>

        <p className="mt-2 text-sm text-slate-400">
          Explore machine learning performance and predict job categories
          or workplace types.
        </p>
      </div>


      {/* Model Evaluation */}
      <div className="flex items-center justify-between gap-3">
        <h2 className="text-xl font-semibold text-white">
          Model Evaluation
        </h2>

        <button
          onClick={loadEvaluation}
          className="flex items-center gap-2 rounded-lg border border-slate-700 bg-slate-900 px-4 py-2 text-sm text-white"
        >
          <RefreshCw size={15} />
          Refresh
        </button>
      </div>


      {evaluationLoading ? (
        <div className="rounded-xl border border-slate-700 bg-slate-900 p-8 text-center">
          <RefreshCw
            className="mx-auto animate-spin text-blue-400"
            size={30}
          />
          <p className="mt-3 text-sm text-slate-400">
            Loading model evaluation...
          </p>
        </div>
      ) : evaluationError ? (
        <div className="rounded-xl border border-red-500/30 bg-red-500/10 p-5">
          <p className="text-sm text-red-300">
            {evaluationError}
          </p>
        </div>
      ) : (
        <>
          <div className="grid grid-cols-1 gap-6 xl:grid-cols-2">

            <ModelCard
              title="Pakistan Classification Model"
              metadata={pakistanMeta}
            />

            <ModelCard
              title="Global Workplace Prediction Model"
              metadata={globalMeta}
            />

          </div>


          {/* F1 comparison */}
          <div className="rounded-xl border border-slate-700 bg-slate-900 p-5">

            <h2 className="text-lg font-semibold text-white">
              Best Model Macro F1 Comparison
            </h2>

            <p className="mb-5 mt-1 text-sm text-slate-400">
              Macro F1 scores from the saved evaluation metadata.
            </p>

            <div className="h-72">
              <ResponsiveContainer width="100%" height="100%">
                <BarChart data={comparisonChart}>
                  <CartesianGrid
                    strokeDasharray="3 3"
                    stroke="#334155"
                  />

                  <XAxis
                    dataKey="market"
                    stroke="#94a3b8"
                  />

                  <YAxis
                    domain={[0, 100]}
                    stroke="#94a3b8"
                  />

                  <Tooltip
                    contentStyle={{
                      backgroundColor: "#0f172a",
                      border: "1px solid #334155",
                      borderRadius: "8px",
                      color: "#ffffff"
                    }}
                    formatter={(value) => [
                      `${Number(value).toFixed(2)}%`,
                      "Macro F1"
                    ]}
                  />

                  <Bar
                    dataKey="f1"
                    name="Macro F1"
                    fill="#3b82f6"
                    radius={[6, 6, 0, 0]}
                  />
                </BarChart>
              </ResponsiveContainer>
            </div>
          </div>


          {/* Overall model comparison table */}
          {comparisonRows.length > 0 && (
            <div className="overflow-x-auto rounded-xl border border-slate-700 bg-slate-900 p-5">

              <h2 className="mb-5 text-lg font-semibold text-white">
                Model Evaluation Comparison
              </h2>

              <table className="w-full min-w-[650px] text-left text-sm">

                <thead>
                  <tr className="border-b border-slate-700 text-slate-400">
                    {Object.keys(comparisonRows[0]).map((key) => (
                      <th key={key} className="p-3">
                        {key.replace(/_/g, " ")}
                      </th>
                    ))}
                  </tr>
                </thead>

                <tbody>
                  {comparisonRows.map((row, index) => (
                    <tr
                      key={index}
                      className="border-b border-slate-800 text-slate-200"
                    >
                      {Object.values(row).map((value, cellIndex) => (
                        <td key={cellIndex} className="p-3">
                          {typeof value === "number"
                            ? Number(value).toFixed(4)
                            : String(value ?? "-")}
                        </td>
                      ))}
                    </tr>
                  ))}
                </tbody>

              </table>
            </div>
          )}
        </>
      )}


      {/* Prediction Interface */}
      <div className="rounded-xl border border-slate-700 bg-slate-900 p-5">

        <div className="flex items-center gap-3">
          <div className="rounded-lg bg-blue-500/10 p-3">
            <Brain className="text-blue-400" size={24} />
          </div>

          <div>
            <h2 className="text-xl font-semibold text-white">
              Machine Learning Prediction
            </h2>

            <p className="text-sm text-slate-400">
              Submit job information to receive a model prediction.
            </p>
          </div>
        </div>


        <form
          onSubmit={handlePrediction}
          className="mt-6 space-y-5"
        >

          {/* Market selector */}
          <div>
            <label className="mb-2 block text-sm text-slate-300">
              Select Market
            </label>

            <select
              value={market}
              onChange={(event) => {
                setMarket(event.target.value);
                setPrediction(null);
                setPredictionError("");
              }}
              className="w-full rounded-lg border border-slate-700 bg-slate-800 px-4 py-3 text-white"
            >
              <option value="pakistan">Pakistan</option>
              <option value="global">Global</option>
            </select>
          </div>


          {/* Job title */}
          <div>
            <label className="mb-2 block text-sm text-slate-300">
              Job Title
            </label>

            <input
              type="text"
              value={jobTitle}
              onChange={(event) => setJobTitle(event.target.value)}
              placeholder="Example: Python Developer"
              maxLength={300}
              required
              className="w-full rounded-lg border border-slate-700 bg-slate-800 px-4 py-3 text-white placeholder:text-slate-500"
            />
          </div>


          {/* Job Description */}
          {market === "pakistan" && (
            <div>
              <label className="mb-2 block text-sm text-slate-300">
                Job Description
              </label>

              <textarea
                value={jobDescription}
                onChange={(event) => setJobDescription(event.target.value)}
                placeholder="Enter job requirements, responsibilities and required skills..."
                rows={5}
                maxLength={10000}
                required
                className="w-full rounded-lg border border-slate-700 bg-slate-800 px-4 py-3 text-white placeholder:text-slate-500"
              />
            </div>
          )}


          {market === "global" && (
            <p className="rounded-lg bg-slate-800 p-3 text-xs leading-5 text-slate-400">
              Global model uses the job title only to predict workplace
              type: Hybrid, Onsite or Remote.
            </p>
          )}


          {predictionError && (
            <div className="flex items-center gap-2 rounded-lg border border-red-500/30 bg-red-500/10 p-3 text-sm text-red-300">
              <AlertCircle size={18} />
              {predictionError}
            </div>
          )}


          <button
            type="submit"
            disabled={predictionLoading}
            className="flex items-center justify-center gap-2 rounded-lg bg-blue-600 px-6 py-3 font-medium text-white hover:bg-blue-500 disabled:cursor-not-allowed disabled:opacity-60"
          >
            {predictionLoading ? (
              <>
                <RefreshCw size={17} className="animate-spin" />
                Processing Prediction...
              </>
            ) : (
              <>
                <Sparkles size={17} />
                Generate Prediction
              </>
            )}
          </button>

        </form>
      </div>


      {/* Prediction Result */}
      {prediction && (
        <div className="rounded-xl border border-emerald-500/30 bg-emerald-500/5 p-5">

          <div className="flex items-center gap-3">
            <div className="rounded-lg bg-emerald-500/10 p-3">
              <Target className="text-emerald-400" size={24} />
            </div>

            <div>
              <h2 className="text-lg font-semibold text-white">
                Prediction Result
              </h2>

              <p className="text-xs text-slate-400">
                {prediction.model}
              </p>
            </div>
          </div>


          <p className="mt-5 text-sm text-slate-400">
            Predicted {prediction.prediction_type.replace(/_/g, " ")}
          </p>

          <h3 className="mt-2 text-3xl font-bold text-emerald-400">
            {prediction.predicted_class}
          </h3>


          {prediction.class_scores?.length > 0 && (
            <div className="mt-6 space-y-3">

              <h3 className="text-sm font-semibold text-white">
                Model Scores
              </h3>

              {prediction.class_scores.map((item) => (
                <div
                  key={item.class}
                  className="flex flex-wrap items-center justify-between gap-2 rounded-lg bg-slate-900 p-3"
                >
                  <span className="text-sm text-slate-300">
                    {item.class}
                  </span>

                  <span className="font-semibold text-white">
                    {prediction.score_type === "probability"
                      ? `${(item.score * 100).toFixed(2)}%`
                      : `Decision score: ${item.score}`}
                  </span>
                </div>
              ))}

            </div>
          )}


          <p className="mt-5 text-xs leading-5 text-slate-400">
            {prediction.message}
          </p>

        </div>
      )}


      {/* Model interpretation */}
      <div className="rounded-xl border border-slate-700 bg-slate-900 p-5">

        <div className="flex items-center gap-2">
          <Activity className="text-blue-400" />

          <h2 className="font-semibold text-white">
            Model Interpretation
          </h2>
        </div>

        <p className="mt-3 text-sm leading-6 text-slate-400">
          The Pakistan model classifies job records into Gallery Job,
          Hot Job and Premium Job using job title and description.
          The Global model predicts Hybrid, Onsite or Remote using
          job title. The reported evaluation metrics describe the
          saved test evaluation; individual predictions are not
          guarantees of actual job classification.
        </p>

      </div>

    </div>
  );
}
