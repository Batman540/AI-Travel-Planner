"use client";

import { useState } from "react";

export default function Home() {

  const [destination, setDestination] = useState("");
  const [days, setDays] = useState(1);
  const [budget, setBudget] = useState("");
  const [interests, setInterests] = useState("");

  const [tripPlan, setTripPlan] = useState("");

  const [loading, setLoading] = useState(false);

  const generateTrip = async () => {

  setLoading(true);

  try {

    const response = await fetch(
      `http://127.0.0.1:8000/generate-trip?destination=${destination}&days=${days}&budget=${budget}&interests=${interests}`,
      {
        method: "POST",
      }
    );

    const data = await response.json();

    console.log("BACKEND RESPONSE:", data);

    if (typeof data.trip_plan === "string") {

      setTripPlan(data.trip_plan);

    } else if (data.trip_plan?.response) {

      setTripPlan(data.trip_plan.response);

    } else {

      setTripPlan(JSON.stringify(data, null, 2));

    }

  } catch (error) {

    console.log(error);

  }

  setLoading(false);
};

  return (

    <div className="min-h-screen bg-black text-white p-10">

      <h1 className="text-5xl font-bold mb-10">
        AI Travel Planner
      </h1>

      <div className="flex flex-col gap-5 max-w-xl">

        <input
          type="text"
          placeholder="Destination"
          className="p-4 rounded bg-zinc-900 border border-zinc-700"
          value={destination}
          onChange={(e) => setDestination(e.target.value)}
        />

        <input
          type="number"
          placeholder="Days"
          className="p-4 rounded bg-zinc-900 border border-zinc-700"
          value={days}
          onChange={(e) => setDays(Number(e.target.value))}
        />

        <input
          type="text"
          placeholder="Budget"
          className="p-4 rounded bg-zinc-900 border border-zinc-700"
          value={budget}
          onChange={(e) => setBudget(e.target.value)}
        />

        <input
          type="text"
          placeholder="Interests"
          className="p-4 rounded bg-zinc-900 border border-zinc-700"
          value={interests}
          onChange={(e) => setInterests(e.target.value)}
        />

        <button
          onClick={generateTrip}
          className="bg-white text-black p-4 rounded font-bold"
        >
          {
            loading
            ? "Generating..."
            : "Generate Trip"
          }
        </button>

      </div>

      {
        tripPlan && (

          <div className="mt-10 bg-zinc-900 p-6 rounded-xl whitespace-pre-wrap">

            <h2 className="text-3xl font-bold mb-5">
              Your AI Trip Plan
            </h2>

            <p>
              {tripPlan}
            </p>

          </div>

        )
      }

    </div>

  );
}