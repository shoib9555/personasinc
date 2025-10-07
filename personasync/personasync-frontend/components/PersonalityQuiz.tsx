"use client";
import { useState } from "react";

const sampleQuestions = [
  { id: "q1", text: "I see myself as open to new experiences.", trait: "O" },
  { id: "q2", text: "I am always prepared.", trait: "C" },
  { id: "q3", text: "I am outgoing and sociable.", trait: "E" },
  { id: "q4", text: "I am considerate and kind to almost everyone.", trait: "A" },
  { id: "q5", text: "I get stressed out easily.", trait: "N" },
];

export default function PersonalityQuiz() {
  const [answers, setAnswers] = useState<Record<string, number>>({});

  const handleChange = (id: string, value: number) => {
    setAnswers((prev) => ({ ...prev, [id]: value }));
  };

  const handleSubmit = () => {
    // TODO: POST to backend /personality
    alert("Submitted! (Wire to API next)");
  };

  return (
    <div className="p-4 rounded-2xl bg-white shadow">
      <h3 className="font-semibold mb-3">Personality Quiz (Sample)</h3>
      <div className="space-y-4">
        {sampleQuestions.map((q) => (
          <div key={q.id} className="flex items-center justify-between border-b pb-3">
            <span>{q.text}</span>
            <input
              type="range"
              min="1"
              max="5"
              defaultValue={3}
              onChange={(e) => handleChange(q.id, Number(e.target.value))}
            />
          </div>
        ))}
      </div>
      <button onClick={handleSubmit} className="mt-4 px-4 py-2 rounded-xl shadow bg-black text-white">
        Save
      </button>
    </div>
  );
}
