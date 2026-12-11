// Base URL of the CRUD API; configurable at build time through VITE_API_BASE_URL.
const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || "http://localhost:3001";

async function request(path, options = {}) {
  const response = await fetch(`${API_BASE_URL}${path}`, options);

  if (!response.ok) {
    let detail = `Request failed with status ${response.status}`;
    try {
      const body = await response.json();
      if (body.detail) detail = body.detail;
    } catch {
      // Keep the HTTP status fallback when the server does not return JSON.
    }
    throw new Error(detail);
  }

  return response.json();
}

export async function fetchUsers() {
  const data = await request("/user");
  return data.data;
}

export async function createUser(payload) {
  const data = await request("/user", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  return data.data;
}

export async function updateUser(id, payload) {
  const data = await request(`/user/id/${id}`, {
    method: "PATCH",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  return data.data;
}

export async function deleteUser(id) {
  const data = await request(`/user/id/${id}`, {
    method: "DELETE",
  });
  return data.data;
}
