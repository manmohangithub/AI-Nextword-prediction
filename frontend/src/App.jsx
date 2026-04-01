import React, { useState } from "react";
import axios from "axios";

export default function App() {

  const [text, setText] = useState("");
  const [suggestions, setSuggestions] = useState([]);

  const API = "http://127.0.0.1:8000";

  const handleChange = async (e) => {
    const value = e.target.value;
    setText(value);

    if (value.length > 2) {
      try {
        const res = await axios.post(API + "/predict", { text: value });
        setSuggestions(res.data.suggestions || []);
      } catch (err) {
        console.error(err);
      }
    } else {
      setSuggestions([]);
    }
  };

  const handleKeyDown = (e) => {
    if (e.key === "Tab" && suggestions.length > 0) {
      e.preventDefault();
      setText(text + " " + suggestions[0]);
      setSuggestions([]);
    }
  };

  return (
    <div style={{ padding: 30 }}>
      <h1>🔥 BERT AI Autocomplete</h1>

      <input
        type="text"
        value={text}
        onChange={handleChange}
        onKeyDown={handleKeyDown}
        placeholder="Start typing..."
        style={{ width: "500px", padding: "12px", fontSize: "18px" }}
      />

      {suggestions.length > 0 && (
        <div style={{ width: "500px", border: "1px solid #ccc" }}>
          {suggestions.map((s, i) => (
            <div
              key={i}
              onClick={() => {
                setText(text + " " + s);
                setSuggestions([]);
              }}
              style={{ padding: "10px", cursor: "pointer" }}
            >
              {s}
            </div>
          ))}
        </div>
      )}
    </div>
  );
}