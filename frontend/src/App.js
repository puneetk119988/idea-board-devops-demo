import { useEffect, useState } from "react";

function App() {
  const [ideas, setIdeas] = useState([]);
  const [text, setText] = useState("");

  useEffect(() => {
    fetch("http://127.0.0.1:8000/api/ideas")
      .then(res => res.json())
      .then(data => setIdeas(data));
  }, []);

  const submit = async () => {
    if (!text.trim()) return;

    await fetch("http://127.0.0.1:8000/api/ideas", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ content: text })
    });

    setText("");
    const res = await fetch("http://127.0.0.1:8000/api/ideas");
    setIdeas(await res.json());
  };

  return (
    <div style={{ padding: 30 }}>
      <h1>💡 Idea Board</h1>

      <input
        value={text}
        onChange={e => setText(e.target.value)}
        placeholder="Enter a new idea"
      />
      <button onClick={submit}>Add</button>

      <ul>
        {ideas.map(i => (
          <li key={i.id}>{i.content}</li>
        ))}
      </ul>
    </div>
  );
}

export default App;


