
function PagePlaceholder({ title, description }) {
  return (
    <section className="space-y-4">
      <div>
        <h2 className="text-2xl font-bold text-white">{title}</h2>
        <p className="mt-2 text-sm text-slate-400">{description}</p>
      </div>

      <div className="flex min-h-64 items-center justify-center rounded-2xl border border-dashed border-slate-700 bg-[#111c31] p-8">
        <p className="text-center text-sm text-slate-400">
          This section will display real insights from the CSV datasets.
        </p>
      </div>
    </section>
  );
}

export default PagePlaceholder;
