import TeamCard from "@/components/TeamCard";

export default function TeamPage() {
  return (
    <div className="max-w-4xl mx-auto p-6">
      <h2 className="text-3xl font-bold">Teams</h2>
      <div className="grid md:grid-cols-2 gap-6 mt-6">
        <TeamCard teamName="Alpha" members={["Aarav", "Riya", "Kabir", "Isha"]} score={0.82} />
        <TeamCard teamName="Beta" members={["Meera", "Vikram", "Dev"]} score={0.76} />
      </div>
    </div>
  );
}
