// Core React library (enables StrictMode and JSX).
import React from "react";
// React DOM client API used to render the app into the browser DOM.
import ReactDOM from "react-dom/client";

// Root component of the application.
import App from "./App.jsx";
// Global styles for the application.
import "./App.css";

// Finds the "root" element in index.html and creates a React root attached to it.
ReactDOM.createRoot(document.getElementById("root")).render(
  // StrictMode enables additional development-time checks and warnings.
  <React.StrictMode>
    {/* Renders the single-page application. */}
    <App />
  </React.StrictMode>,
);
