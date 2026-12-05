export default function Home() {
  return (
    <div className="flex flex-col items-center">
      <section className="w-full bg-white dark:bg-slate-900 flex justify-center py-20 px-6 sm:px-12 transition-colors duration-300">
        <div className="max-w-4xl text-center">
          <h1 className="text-4xl sm:text-5xl font-extrabold text-slate-900 dark:text-white tracking-tight leading-tight mb-6">
            Transformă culegerile de grile <br /> în{" "}
            <span className="text-blue-600 dark:text-blue-400">simulări interactive</span>
          </h1>
          <p className="text-lg text-slate-500 dark:text-slate-400 max-w-2xl mx-auto leading-relaxed">
            Platformă de digitalizare și automatizare a procesului de pregătire
            pentru admiterea la Facultatea de Automatică și Calculatoare (UTCN).
          </p>
        </div>
      </section>
    </div>
  );
}
