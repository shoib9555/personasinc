import Link from "next/link";

export default function Home() {
  return (
    <main className="flex flex-col items-center justify-center min-h-screen">
      <h1 className="text-5xl font-extrabold tracking-tight">PersonaSync</h1>
      <p className="mt-4 text-lg text-gray-600">
        AI-Driven personality-based team matcher for hackathons, courses, and startups.
      </p>
      <div className="mt-8 flex gap-4">
        <Link href="/dashboard" className="px-4 py-2 rounded-xl shadow bg-black text-white">Open Dashboard</Link>
        <Link href="/team" className="px-4 py-2 rounded-xl shadow bg-white border">View Teams</Link>
      </div>
    </main>
  );
}
