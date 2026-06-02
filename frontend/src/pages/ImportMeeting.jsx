import { useState } from "react";
import MeetingForm from "../components/MeetingForm";
import ExtractionReview from "../components/ExtractionReview";

export default function ImportMeeting({ onDone }) {
  const [step, setStep] = useState("form"); // "form" | "review"
  const [meetingId, setMeetingId] = useState(null);
  const [extractedItems, setExtractedItems] = useState([]);
  const [extractError, setExtractError] = useState(null);
  const [savedForm, setSavedForm] = useState(null);

  const handleExtracted = (id, items, formData) => {
    setMeetingId(id);
    setExtractedItems(items);
    setSavedForm(formData);
    setExtractError(null);
    setStep("review");
  };

  const handleError = (err, formData) => {
    setSavedForm(formData);
    const detail = err?.response?.data?.detail;
    let message;
    if (!detail) {
      message = "Failed to extract action items. Please try again.";
    } else if (typeof detail === "string") {
      message = detail;
    } else if (Array.isArray(detail)) {
      message = detail.map((e) => e.msg || JSON.stringify(e)).join("; ");
    } else {
      message = JSON.stringify(detail);
    }
    setExtractError(message);
  };

  return (
    <div className="import-meeting">
      {extractError && (
        <div className="error-banner">
          <strong>Extraction failed:</strong> {extractError}
          <button onClick={() => setExtractError(null)}>✕</button>
        </div>
      )}

      {step === "form" && (
        <MeetingForm
          onExtracted={handleExtracted}
          onError={handleError}
          initialValues={savedForm}
        />
      )}

      {step === "review" && (
        <ExtractionReview
          meetingId={meetingId}
          items={extractedItems}
          onSaved={onDone}
          onBack={() => setStep("form")}
        />
      )}
    </div>
  );
}
