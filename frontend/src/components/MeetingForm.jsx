import { useState } from "react";
import { createMeeting, extractItems } from "../api";

export default function MeetingForm({ onExtracted, onError }) {
  const today = new Date().toISOString().split("T")[0];
  const [title, setTitle] = useState("");
  const [date, setDate] = useState(today);
  const [notes, setNotes] = useState("");
  const [loading, setLoading] = useState(false);
  const [errors, setErrors] = useState({});

  const validate = () => {
    const e = {};
    if (!title.trim()) e.title = "Title is required";
    if (!notes.trim()) e.notes = "Notes are required";
    return e;
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    const errs = validate();
    if (Object.keys(errs).length) { setErrors(errs); return; }
    setErrors({});
    setLoading(true);
    try {
      const { data: meeting } = await createMeeting({ title, date: date || null, notes });
      const { data } = await extractItems(meeting.id);
      onExtracted(meeting.id, data.items, { title, date, notes });
    } catch (err) {
      onError(err, { title, date, notes });
    } finally {
      setLoading(false);
    }
  };

  return (
    <form onSubmit={handleSubmit} className="meeting-form">
      <h2>New Meeting Notes</h2>

      <div className="field">
        <label>Meeting Title *</label>
        <input
          type="text"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          placeholder="e.g. Sprint Planning"
          maxLength={255}
        />
        {errors.title && <span className="error">{errors.title}</span>}
      </div>

      <div className="field">
        <label>Date</label>
        <input type="date" value={date} onChange={(e) => setDate(e.target.value)} />
      </div>

      <div className="field">
        <label>Meeting Notes *</label>
        <textarea
          value={notes}
          onChange={(e) => setNotes(e.target.value)}
          placeholder="Paste your meeting notes here..."
          rows={10}
          maxLength={50000}
        />
        {errors.notes && <span className="error">{errors.notes}</span>}
      </div>

      <button type="submit" disabled={loading}>
        {loading ? "Extracting action items…" : "Extract Action Items"}
      </button>
    </form>
  );
}
