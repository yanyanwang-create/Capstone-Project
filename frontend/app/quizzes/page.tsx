"use client";

import { useEffect, useState } from "react";

export default function QuizzesPage() {
  const [quizzes, setQuizzes] = useState<any[]>([]);
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");

  async function loadQuizzes() {
    const res = await fetch("http://127.0.0.1:8000/quizzes");
    const data = await res.json();
    setQuizzes(Array.isArray(data) ? data : []);
  }

  async function createQuiz() {
    await fetch("http://127.0.0.1:8000/quizzes", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        question,
        answer,
        note_id: 1,
      }),
    });

    setQuestion("");
    setAnswer("");
    loadQuizzes();
  }

  async function deleteQuiz(id: number) {
    await fetch(`http://127.0.0.1:8000/quizzes/${id}`, {
      method: "DELETE",
    });

    loadQuizzes();
  }

  useEffect(() => {
    loadQuizzes();
  }, []);

  return (
    <main style={{ padding: "40px" }}>
      <h1>Quizzes Page</h1>

      <h2>Create Quiz</h2>

      <input
        placeholder="Question"
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
      />

      <br />
      <br />

      <input
        placeholder="Answer"
        value={answer}
        onChange={(e) => setAnswer(e.target.value)}
      />

      <br />
      <br />

      <button onClick={createQuiz}>Create Quiz</button>

      <h2>All Quizzes</h2>

      {quizzes.map((quiz: any) => (
        <div
          key={quiz.id}
          style={{
            border: "1px solid gray",
            padding: "10px",
            marginBottom: "10px",
          }}
        >
          <h3>{quiz.question}</h3>
          <p>{quiz.answer}</p>

          <button onClick={() => deleteQuiz(quiz.id)}>
            Delete
          </button>
        </div>
      ))}
    </main>
  );
}