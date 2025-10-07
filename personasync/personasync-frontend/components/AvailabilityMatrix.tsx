"use client";
import { useState } from "react";

const days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"];
const slots = ["Morn", "Aft", "Eve"];

export default function AvailabilityMatrix() {
  const [avail, setAvail] = useState<Record<string, boolean>>({});

  const key = (d: string, s: string) => `${d}-${s}`;

  return (
    <div className="p-4 rounded-2xl bg-white shadow">
      <h3 className="font-semibold mb-3">Availability</h3>
      <div className="grid grid-cols-4 gap-2">
        <div></div>
        {slots.map((s) => <div key={s} className="font-semibold text-center">{s}</div>)}
        {days.map((d) => (
          <>
            <div className="font-semibold">{d}</div>
            {slots.map((s) => {
              const k = key(d, s);
              const on = !!avail[k];
              return (
                <button
                  key={k}
                  onClick={() => setAvail(a => ({...a, [k]: !on}))}
                  className={`border rounded-lg py-2 ${on ? "bg-black text-white" : "bg-white"}`}
                >
                  {on ? "Yes" : "No"}
                </button>
              )
            })}
          </>
        ))}
      </div>
    </div>
  );
}
