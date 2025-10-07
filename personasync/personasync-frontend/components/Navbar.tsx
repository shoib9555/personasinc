import Link from "next/link";

export default function Navbar() {
  return (
    <nav className="w-full bg-white border-b">
      <div className="max-w-6xl mx-auto px-4 py-3 flex justify-between items-center">
        <Link className="font-bold" href="/">PersonaSync</Link>
        <div className="flex gap-4">
          <Link href="/dashboard">Dashboard</Link>
          <Link href="/team">Teams</Link>
        </div>
      </div>
    </nav>
  );
}
