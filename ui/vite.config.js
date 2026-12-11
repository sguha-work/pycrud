// Helper that gives editors type hints and validation for the Vite configuration object.
import { defineConfig } from "vite";
// Official Vite plugin that adds React support (JSX transform and Fast Refresh).
import react from "@vitejs/plugin-react";

// Exports the Vite configuration used by "npm run dev", "npm run build" and "npm run preview".
export default defineConfig({
  // Enables the React plugin.
  plugins: [react()],
  // Settings for the development server ("npm run dev").
  server: {
    // Port the UI is served on; must match the origin allowed by the API's CORS settings.
    port: 3000,
    // Fail instead of silently choosing another port if 3000 is busy (another port would be blocked by CORS).
    strictPort: true,
  },
  // Settings for the production preview server ("npm run preview").
  preview: {
    // Serves the production build on the same port as the development server.
    port: 3000,
    // Fail instead of silently choosing another port if 3000 is busy.
    strictPort: true,
  },
});
