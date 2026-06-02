import { useEffect, useState, useCallback } from "react";
import { listActionItems, updateActionItem, deleteActionItem } from "../api";
import NewActionItemModal from "../components/NewActionItemModal";

const STATUSES = ["All", "Open", "In Progress", "Done"];

function isOverdue(item) {
  if (!item.due_date) return false;
  if (item.status === "Done") return false;
  return new Date(item.due_date) < new Date(new Date().toDateString());
}

export default function Dashboard({ onNewMeeting }) {
  const [items, setItems] = useState([]);
  const [statusFilter, setStatusFilter] = useState("All");
  const [ownerFilter, setOwnerFilter] = useState("");
  const [search, setSearch] = useState("");
  const [loading, setLoading] = useState(true);
  const [fetchError, setFetchError] = useState(null);
  const [showModal, setShowModal] = useState(false);

  const fetchItems = useCallback(async () => {
    setLoading(true);
    setFetchError(null);
    const params = {};
    if (statusFilter !== "All") params.status = statusFilter;
    if (ownerFilter) params.owner = ownerFilter;
    if (search) params.search = search;
    try {
      const { data } = await listActionItems(params);
      setItems(data);
    } catch {
      setFetchError("Cannot reach the backend. Make sure the server is running on port 8000.");
    } finally {
      setLoading(false);
    }
  }, [statusFilter, ownerFilter, search]);

  useEffect(() => { fetchItems(); }, [fetchItems]);

  const handleStatusChange = async (id, newStatus) => {
    await updateActionItem(id, { status: newStatus });
    fetchItems();
  };

  const handleDelete = async (id) => {
    if (!window.confirm("Delete this action item?")) return;
    await deleteActionItem(id);
    fetchItems();
  };

  const owners = [...new Set(items.map((i) => i.owner).filter(Boolean))].sort();

  return (
    <div className="dashboard">
      <div className="dashboard-header">
        <h2>Action Items</h2>
        <div className="header-actions">
          <button onClick={onNewMeeting}>+ Import Meeting Notes</button>
          <button className="btn-primary" onClick={() => setShowModal(true)}>+ New Action Item</button>
        </div>
      </div>

      <div className="filters">
        <div className="status-tabs">
          {STATUSES.map((s) => (
            <button
              key={s}
              className={`tab ${statusFilter === s ? "active" : ""}`}
              onClick={() => setStatusFilter(s)}
            >
              {s}
            </button>
          ))}
        </div>

        <div className="filter-row">
          <select value={ownerFilter} onChange={(e) => setOwnerFilter(e.target.value)}>
            <option value="">All owners</option>
            {owners.map((o) => <option key={o} value={o}>{o}</option>)}
          </select>
          <input
            type="search"
            placeholder="Search descriptions…"
            value={search}
            onChange={(e) => setSearch(e.target.value)}
          />
        </div>
      </div>

      {fetchError && (
        <div className="error-banner">
          <strong>Connection error:</strong> {fetchError}
          <button onClick={fetchItems}>Retry</button>
        </div>
      )}

      {loading ? (
        <p>Loading…</p>
      ) : items.length === 0 ? (
        <div className="empty-state">
          <p>No action items found.</p>
          <p>Import meeting notes to get started.</p>
        </div>
      ) : (
        <table className="items-table">
          <thead>
            <tr>
              <th>Description</th>
              <th>Owner</th>
              <th>Due Date</th>
              <th>Status</th>
              <th></th>
            </tr>
          </thead>
          <tbody>
            {items.map((item) => (
              <tr key={item.id} className={isOverdue(item) ? "overdue" : ""}>
                <td>
                  {isOverdue(item) && <span className="overdue-badge" title="Overdue">⚠</span>}
                  {item.description}
                </td>
                <td>{item.owner ?? <span className="muted">—</span>}</td>
                <td>
                  {item.due_date ? (
                    <span className={isOverdue(item) ? "overdue-date" : ""}>{item.due_date}</span>
                  ) : (
                    <span className="muted">—</span>
                  )}
                </td>
                <td>
                  <select
                    value={item.status}
                    onChange={(e) => handleStatusChange(item.id, e.target.value)}
                  >
                    <option>Open</option>
                    <option>In Progress</option>
                    <option>Done</option>
                  </select>
                </td>
                <td>
                  <button className="btn-danger-sm" onClick={() => handleDelete(item.id)}>✕</button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      )}

      {showModal && (
        <NewActionItemModal
          onSaved={() => { setShowModal(false); fetchItems(); }}
          onClose={() => setShowModal(false)}
        />
      )}
    </div>
  );
}
