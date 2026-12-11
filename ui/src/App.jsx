// useState is the React hook for storing values that change over time.
import { useState } from "react";

// Function that calls the Greeting API.
import { fetchGreeting } from "./api/greetingApi.js";
import UserPage from "./UserPage.jsx";

/**
 * Single-page application: a form to enter a name and a label showing the API's greeting.
 */
export default function App() {
  if (window.location.pathname === "/user") {
    return <UserPage />;
  }

  // Holds the text currently typed into the name input.
  const [name, setName] = useState("");
  // Holds the greeting text (or error text) displayed in the label.
  const [message, setMessage] = useState("");
  // Indicates whether an API call is in progress (used to disable the button).
  const [isLoading, setIsLoading] = useState(false);
  // Indicates whether the text in the label is an error message (used for styling).
  const [isError, setIsError] = useState(false);

  /**
   * Handles the form submission: calls the API and updates the label with the result.
   *
   * @param {React.FormEvent<HTMLFormElement>} event - The submit event raised by the form.
   */
  const handleSubmit = async (event) => {
    // Stops the browser from reloading the page, which is the default form behaviour.
    event.preventDefault();
    // Marks the request as in progress.
    setIsLoading(true);
    // Clears any error state left over from a previous request.
    setIsError(false);

    // try/catch/finally lets us handle failures and always reset the loading state.
    try {
      // Calls POST /greet with the trimmed name and waits for the greeting.
      const greeting = await fetchGreeting(name.trim());
      // Displays the greeting in the label.
      setMessage(greeting);
    } catch (error) {
      // Flags the label content as an error so it is styled accordingly.
      setIsError(true);
      // Shows a user-friendly error message in the label.
      setMessage("Unable to get a greeting. Please check the name and that the API is running.");
    } finally {
      // Re-enables the submit button whether the request succeeded or failed.
      setIsLoading(false);
    }
  };

  // Describes the UI rendered by this component.
  return (
    // Centers the content on the page.
    <main className="container">
      {/* Page heading. */}
      <h1>Greeting</h1>

      {/* Form; submitting it (button click or Enter key) triggers handleSubmit. */}
      <form onSubmit={handleSubmit} className="form">
        {/* Label associated with the input for accessibility. */}
        <label htmlFor="name">Name</label>
        {/* Controlled text input whose value is stored in React state. */}
        <input
          // Links the input to the label above.
          id="name"
          // Standard single-line text input.
          type="text"
          // Hint shown while the input is empty.
          placeholder="Enter your name"
          // Displays the current state value.
          value={name}
          // Updates the state whenever the user types.
          onChange={(event) => setName(event.target.value)}
          // Mirrors the API rule that the name must not exceed 100 characters.
          maxLength={100}
          // Prevents submitting an empty form.
          required
        />
        {/* Submit button; disabled while loading or when the name is blank. */}
        <button type="submit" disabled={isLoading || name.trim() === ""}>
          {/* Button text changes while the request is running. */}
          {isLoading ? "Submitting..." : "Submit"}
        </button>
      </form>

      {/* Label that displays the API response; aria-live announces updates to screen readers. */}
      <p id="result" className={isError ? "result error" : "result"} aria-live="polite">
        {/* Shows the message, or nothing until the first request completes. */}
        {message}
      </p>
    </main>
  );
}
