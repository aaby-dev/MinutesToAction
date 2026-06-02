import { useState } from "react";
import { createActionItem } from "../api";

export default function NewActionItemModal({ onSaved, onClose }) {
  const [description, setDescription] = useState("");
  const [owner, setOwner] = useState("");
  const [dueDate, setDueDate] = useState("");
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!description.trim()) { setError("Description is required"); return; }
    setSaving(true);
    try {
      await createActionItem({
        description,
        owner: owner || null,
        due_date: dueDate || null,
      });
      onSaved();
    } catch {
      setError("Failed to save. Please try again.");
    } finally {
      setSaving(false);
    }
  };

  return (
    <div className="modal-backdrop" onClick={onClose}>
      <div className="modal" onClick={(e) => e.stopPropagation()}>
        <h3>New Action Item</h3>
        <form onSubmit={handleSubmit}>
          <div className="field">
            <label>Description *</label>
            <input
              type="text"
              value={description}
              onChange={(e) => setDescription(e.target.value)}
              maxLength={2000}
              autoFocus
            />
            {error && <span className="error">{error}</span>}
          </div>
          <div className="field">
            <label>Owner</label>
            <input type="text" value={owner} onChange={(e) => setOwner(e.target.value)} />
          </div>
          <div className="field">
            <label>Due Date</label>
            <input type="date" value={dueDate} onChange={(e) => setDueDate(e.target.value)} />
          </div>
          <div className="actions">
            <button type="button" onClick={onClose} disabled={saving}>Cancel</button>
            <button type="submit" className="btn-primary" disabled={saving}>
              {saving ? "Saving…" : "Save"}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}
