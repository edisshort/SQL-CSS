import React, { useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [result, setResult] = useState("");
  const [status, setStatus] = useState("");

  const handleLogin = async () => {
    try {
      const res = await axios.post("http://127.0.0.1:5000/login", {
        username,
        password,
      });

      setResult(res.data.message);
      setStatus(res.data.status);
    } catch (err) {
      setResult("Server error");
      setStatus("error");
    }
  };

  return (
    <div className="app">
      <div className="card">
        <h1>Secure Login</h1>

        <input
          type="text"
          placeholder="Username"
          onChange={(e) => setUsername(e.target.value)}
        />

        <input
          type="password"
          placeholder="Password"
          onChange={(e) => setPassword(e.target.value)}
        />

        <button onClick={handleLogin}>Login</button>

        {result && <div className={`result ${status}`}>{result}</div>}
      </div>
    </div>
  );
}

export default App;