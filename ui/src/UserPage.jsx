import { useEffect, useState } from "react";
import { createUser, deleteUser, fetchUsers, updateUser } from "./api/userApi.js";

export default function UserPage() {
  const [users, setUsers] = useState([]);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState("");
  const [modalMode, setModalMode] = useState(null);
  const [selectedUser, setSelectedUser] = useState(null);
  const [form, setForm] = useState({ name: "", address: "" });
  const [isSaving, setIsSaving] = useState(false);

  const loadUsers = async () => {
    setIsLoading(true);
    setError("");
    try {
      setUsers(await fetchUsers());
    } catch (requestError) {
      setError(requestError.message || "Unable to load users.");
    } finally {
      setIsLoading(false);
    }
  };

  useEffect(() => {
    loadUsers();
  }, []);

  const openCreateModal = () => {
    setModalMode("create");
    setSelectedUser(null);
    setForm({ name: "", address: "" });
  };

  const openEditModal = (user) => {
    setModalMode("edit");
    setSelectedUser(user);
    setForm({ name: user.name, address: user.address });
  };

  const closeModal = () => {
    if (!isSaving) {
      setModalMode(null);
      setSelectedUser(null);
      setForm({ name: "", address: "" });
    }
  };

  const handleSubmit = async (event) => {
    event.preventDefault();
    setIsSaving(true);
    setError("");

    try {
      if (modalMode === "create") {
        await createUser({
          name: form.name.trim(),
          address: form.address.trim(),
        });
      } else if (modalMode === "edit" && selectedUser) {
        await updateUser(selectedUser.id, {
          name: form.name.trim(),
          address: form.address.trim(),
        });
      }
      setModalMode(null);
      setSelectedUser(null);
      setForm({ name: "", address: "" });
      await loadUsers();
    } catch (requestError) {
      setError(requestError.message || "Unable to save the user.");
    } finally {
      setIsSaving(false);
    }
  };

  const handleDelete = async (user) => {
    if (!window.confirm(`Delete ${user.name}?`)) return;

    setError("");
    try {
      await deleteUser(user.id);
      await loadUsers();
    } catch (requestError) {
      setError(requestError.message || "Unable to delete the user.");
    }
  };

  return (
    <main className="users-container">
      <div className="users-header">
        <h1>Users</h1>
        <button type="button" className="primary-button" onClick={openCreateModal}>
          Create User
        </button>
      </div>

      {error && (
        <p className="users-error" role="alert" aria-live="polite">
          {error}
        </p>
      )}

      {isLoading ? (
        <p className="users-status">Loading users...</p>
      ) : (
        <div className="table-wrapper">
          <table className="users-table">
            <thead>
              <tr>
                <th>ID</th>
                <th>Name</th>
                <th>Address</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              {users.length === 0 ? (
                <tr>
                  <td colSpan="4" className="empty-state">
                    No users found.
                  </td>
                </tr>
              ) : (
                users.map((user) => (
                  <tr key={user.id}>
                    <td>{user.id}</td>
                    <td>{user.name}</td>
                    <td>{user.address}</td>
                    <td>
                      <div className="row-actions">
                        <button type="button" className="edit-button" onClick={() => openEditModal(user)}>
                          Edit
                        </button>
                        <button type="button" className="delete-button" onClick={() => handleDelete(user)}>
                          Delete
                        </button>
                      </div>
                    </td>
                  </tr>
                ))
              )}
            </tbody>
          </table>
        </div>
      )}

      {modalMode && (
        <div className="modal-backdrop" role="presentation" onMouseDown={closeModal}>
          <section
            className="modal"
            role="dialog"
            aria-modal="true"
            aria-labelledby="user-modal-title"
            onMouseDown={(event) => event.stopPropagation()}
          >
            <h2 id="user-modal-title">{modalMode === "create" ? "Create User" : "Edit User"}</h2>
            <form className="user-form" onSubmit={handleSubmit}>
              <label htmlFor="user-name">Name</label>
              <input
                id="user-name"
                type="text"
                value={form.name}
                onChange={(event) => setForm((current) => ({ ...current, name: event.target.value }))}
                minLength={1}
                maxLength={100}
                required
              />

              <label htmlFor="user-address">Address</label>
              <input
                id="user-address"
                type="text"
                value={form.address}
                onChange={(event) => setForm((current) => ({ ...current, address: event.target.value }))}
                minLength={5}
                maxLength={100}
                required
              />

              <div className="modal-actions">
                <button type="button" className="cancel-button" onClick={closeModal} disabled={isSaving}>
                  Cancel
                </button>
                <button type="submit" className="primary-button" disabled={isSaving}>
                  {isSaving ? "Saving..." : "Commit"}
                </button>
              </div>
            </form>
          </section>
        </div>
      )}
    </main>
  );
}
