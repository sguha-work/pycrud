// Base URL of the Greeting API; configurable at build time through VITE_API_BASE_URL, defaulting to the local API.
const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || "http://localhost:3001";

/**
 * Calls the POST /greet endpoint and returns the generated greeting.
 *
 * @param {string} name - Name of the person to greet.
 * @returns {Promise<string>} The greeting message returned by the API.
 * @throws {Error} When the network request fails or the API responds with an error status.
 */
export async function fetchGreeting(name) {
  // Sends the HTTP request to the API and waits for the response headers.
  const response = await fetch(`${API_BASE_URL}/greet`, {
    // The endpoint accepts only POST requests.
    method: "POST",
    // Tells the API that the request body is JSON.
    headers: { "Content-Type": "application/json" },
    // Serializes the payload to the JSON format expected by the API, e.g. {"name":"Guha"}.
    body: JSON.stringify({ name }),
  });

  // Treats any non-2xx status (e.g. 422 validation error) as a failure.
  if (!response.ok) {
    // Throws an error that the calling component can catch and display.
    throw new Error(`Request failed with status ${response.status}`);
  }

  // Parses the JSON response body, e.g. {"message":"Hello Guha"}.
  const data = await response.json();
  // Returns only the greeting text to the caller.
  return data.message;
}
