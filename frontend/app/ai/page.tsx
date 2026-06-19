"use client";

import { useState } from "react";

export default function AIPage() {
  const [text, setText] = useState("");
  const [result, setResult] = useState("");

  async function summarize() {
    const res = await fetch("http://127.0.0.1:8000/ai/summarize", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ text }),
    });

    const data = await res.json();
    setResult(JSON.stringify(data));
  }

  async function generateQuiz() {
    const res = await fetch("http://127.0.0.1:8000/ai/generate-quiz", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ text }),
    });

    const data = await res.json();
    setResult(JSON.stringify(data));
  }

  return (
    <main style={{ padding: "40px" }}>
      <h1>AI Tools Page</h1>

      <textarea
        placeholder="Enter text here"
        value={text}
        onChange={(e) => setText(e.target.value)}
        rows={6}
        cols={50}
      />

      <br />
      <br />

      <button onClick={summarize}>
        Summarize
      </button>

      <button
        onClick={generateQuiz}
        style={{ marginLeft: "10px" }}
      >
        Generate Quiz
      </button>

      <h3>Result</h3>
      <p>{result}</p>
    </main>
  );
}