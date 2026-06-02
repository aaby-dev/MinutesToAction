import { useState } from "react";
import { createActionItem } from "../api";

export default function ExtractionReview({ meetingId, items: initialItems, onSaved, onBack }) {
  const [items, setItems] = useState(
    initialItems.map((item, i) => ({ ...item, _key: i, due_date: item.due_date ?? "" }))
  );
  const [saving, setSaving] = useState(false);

  const update = (key, field, value) => {
    setItems((prev) => prev.map((it) => (it._key === key ? { ...it, [field]: value } : it)));
  };

  const remove = (key) => setItems((prev) => prev.filter((it) => it._key !== key));

  const handleSave = async () => {
    setSaving(true);
    try {
      await Promise.all(
        items.map((it) =>
          createActionItem({
            meeting_id: meetingId,
            description: it.description,
            owner: it.owner || null,
            due_date: it.due_date || null,
          })
        )
      );
      onSaved();
    } finally {
      setSaving(false);
    }
  };

  if (items.length === 0) {
    return (
      <div className="extraction-review">
        <h2>No Action Items Found</h2>
        <p>The AI did not identify any action items in these notes.</p>
        <button onClick={onBack}>Back</button>
        <button onClick={onSaved}>Go to Dashboard</button>
      </div>
    );
  }

  return (
    <div className="extraction-review">
      <h2>Review Extracted Action Items ({items.length})</h2>
      <p>Edit or remove items before saving.</p>

      <div className="items-list">
        {items.map((it) => (
          <div key={it._key} className="item-card">
            <div className="field">
              <label>Description</label>
              <input
                type="text"
                value={it.description}
                onChange={(e) => update(it._key, "description", e.target.value)}
                maxLength={2000}
              />
            </div>
            <div className="field-row">
              <div className="field">
                <label>Owner</label>
                <input
                  type="text"
                  value={it.owner ?? ""}
                  placeholder="Unassigned"
                  onChange={(e) => update(it._key, "owner", e.target.value)}
                />
              </div>
              <div className="field">
                <label>Due Date</label>
                <input
                  type="date"
                  value={it.due_date ?? ""}
                  onChange={(e) => update(it._key, "due_date", e.target.value)}
                />
              </div>
            </div>
            <button className="btn-remove" onClick={() => remove(it._key)}>Remove</button>
          </div>
        ))}
      </div>

      <div className="actions">
        <button onClick={onBack} disabled={saving}>Back</button>
        <button className="btn-primary" onClick={handleSave} disabled={saving}>
          {saving ? "Saving…" : `Save ${items.length} Action Item${items.length !== 1 ? "s" : ""}`}
        </button>
      </div>
    </div>
  );
}
