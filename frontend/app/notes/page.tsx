"use client";

import { useEffect, useState } from "react";

type Note = {
  id: number;
  title: string;
  content: string;
};

export default function NotesPage() {
  const [notes, setNotes] = useState<Note[]>([]);
  const [title, setTitle] = useState("");
  const [content, setContent] = useState("");

  async function loadNotes() {
    const res = await fetch("http://127.0.0.1:8000/notes");
    const data = await res.json();
    setNotes(Array.isArray(data) ? data : []);
  }

  async function createNote() {
    await fetch("http://127.0.0.1:8000/notes", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ title, content }),
    });

    setTitle("");
    setContent("");
    loadNotes();
  }

  async function deleteNote(id: number) {
    await fetch(`http://127.0.0.1:8000/notes/${id}`, {
      method: "DELETE",
    });

    loadNotes();
  }

  useEffect(() => {
    loadNotes();
  }, []);

  return (
    <main style={{ padding: "40px" }}>
      <h1>Notes Page</h1>

      <h2>Create Note</h2>

      <input
        placeholder="Note title"
        value={title}
        onChange={(e) => setTitle(e.target.value)}
        style={{ display: "block", marginBottom: "10px", padding: "8px" }}
      />

      <textarea
        placeholder="Note content"
        value={content}
        onChange={(e) => setContent(e.target.value)}
        style={{ display: "block", marginBottom: "10px", padding: "8px" }}
      />

      <button onClick={createNote}>Create Note</button>

      <h2 style={{ marginTop: "30px" }}>All Notes</h2>

      {notes.map((note) => (
        <div key={note.id} style={{ border: "1px solid #ccc", padding: "10px", marginBottom: "10px" }}>
          <h3>{note.title}</h3>
          <p>{note.content}</p>
          <button onClick={() => deleteNote(note.id)}>Delete</button>
        </div>
      ))}
    </main>
  );
}