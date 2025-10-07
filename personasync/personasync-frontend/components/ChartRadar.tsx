"use client";
import { Radar, RadarChart, PolarGrid, PolarAngleAxis, ResponsiveContainer } from "recharts";

type Props = {
  data: { trait: string; value: number }[];
};

export default function ChartRadar({ data }: Props) {
  return (
    <div style={{ width: "100%", height: 300 }}>
      <ResponsiveContainer>
        <RadarChart data={data}>
          <PolarGrid />
          <PolarAngleAxis dataKey="trait" />
          <Radar name="Trait" dataKey="value" />
        </RadarChart>
      </ResponsiveContainer>
    </div>
  );
}
