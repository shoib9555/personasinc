type Props = {
  teamName: string;
  members: string[];
  score: number; // 0..1
};

export default function TeamCard({ teamName, members, score }: Props) {
  return (
    <div className="rounded-2xl border bg-white p-4 shadow">
      <div className="flex items-center justify-between">
        <h4 className="font-bold">{teamName}</h4>
        <span className="text-sm rounded-full px-3 py-1 border">{Math.round(score * 100)}%</span>
      </div>
      <ul className="mt-3 list-disc list-inside text-sm text-gray-700">
        {members.map((m) => <li key={m}>{m}</li>)}
      </ul>
    </div>
  );
}
