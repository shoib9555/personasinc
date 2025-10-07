"use client";
import ChartRadar from "@/components/ChartRadar";
import TeamCard from "@/components/TeamCard";

export default function Dashboard() {
  return (
    <div className="max-w-5xl mx-auto p-6">
      <h2 className="text-3xl font-bold">Dashboard</h2>
      <p className="text-gray-600">Preview of compatibility and team insights.</p>

      <div className="grid md:grid-cols-2 gap-6 mt-6">
        <div className="p-4 rounded-2xl bg-white shadow">
          <h3 className="font-semibold mb-2">Personality Radar (Sample)</h3>
          <ChartRadar
            data={[
              { trait: "O", value: 0.7 },
              { trait: "C", value: 0.6 },
              { trait: "E", value: 0.55 },
              { trait: "A", value: 0.8 },
              { trait: "N", value: 0.3 },
            ]}
          />
        </div>
        <div className="p-4 rounded-2xl bg-white shadow">
          <h3 className="font-semibold mb-2">Suggested Team</h3>
          <TeamCard teamName="Alpha" members={["Aarav", "Riya", "Kabir", "Isha"]} score={0.82} />
        </div>
      </div>
    </div>
  );
}
