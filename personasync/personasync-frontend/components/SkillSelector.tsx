"use client";
import { useState } from "react";

const skills = ["Frontend", "Backend", "ML", "DevOps", "UI/UX", "Mobile"];

export default function SkillSelector() {
  const [selected, setSelected] = useState<string[]>([]);

  const toggle = (s: string) => {
    setSelected((prev) => prev.includes(s) ? prev.filter(i => i !== s) : [...prev, s]);
  };

  return (
    <div className="p-4 rounded-2xl bg-white shadow">
      <h3 className="font-semibold mb-3">Skills</h3>
      <div className="flex flex-wrap gap-2">
        {skills.map((s) => (
          <button
            key={s}
            onClick={() => toggle(s)}
            className={`px-3 py-1 rounded-full border ${selected.includes(s) ? "bg-black text-white" : "bg-white"}`}
          >
            {s}
          </button>
        ))}
      </div>
    </div>
  );
}
