import axios from "axios";
import { useState } from "react";

const API_BASE = "http://localhost:8000";

const styles = {
  container: {
    width: "400px",
    margin: "50px auto",
    textAlign: "center",
  },
  button: {
    marginTop: "10px",
    padding: "10px 20px",
    cursor: "pointer",
  },
  card: {
    marginTop: "20px",
    padding: "15px",
    border: "1px solid #ddd",
    borderRadius: "10px",
  },
  progressBar: {
    marginTop: "10px",
    width: "100%",
    height: "10px",
    backgroundColor: "#eee",
    borderRadius: "5px",
  },
  progressFill: {
    height: "100%",
    backgroundColor: "green",
    borderRadius: "5px",
  },
};

const App = () => {
  const [file, setFile] = useState(null);
  const [jobId, setJobId] = useState(null);
  const [status, setStatus] = useState(null);


  const uploadFile = async (file) => {
    const formData = new FormData();
formData.append("files", file);

    const response = await axios.post(
      `${API_BASE}/api/admin/bulk-import`,
      formData,
      {

      }
    );

    return response.data.job_id;
  };

  // ✅ Poll job status (axios)
  const pollStatus = (job_id) => {
    const interval = setInterval(async () => {
  const res = await axios.get(`${API_BASE}/api/job/${job_id}`);
      const data = res.data;

      setStatus(data);

      if (data.status === "completed") {
        clearInterval(interval);
      }
    }, 2000);
  };

  // ✅ Handle upload
  const handleUpload = async () => {
    if (!file) {
      alert("Please select a file");
      return;
    }

    const job_id = await uploadFile(file);
    setJobId(job_id);

    pollStatus(job_id);
  };

  return (
    <div style={styles.container}>
      <h2>Bulk CSV Upload</h2>

      <input
        type="file"
        accept=".csv"
        onChange={(e) => setFile(e.target.files[0])}
      />

      <button onClick={handleUpload} style={styles.button}>
        Upload
      </button>

      {jobId && (
        <div style={styles.card}>
          <p><b>Job ID:</b> {jobId}</p>
        </div>
      )}

      {status && (
        <div style={styles.card}>
          <p><b>Status:</b> {status.status}</p>
          <p><b>Processed:</b> {status.processed}</p>
          <p><b>Success:</b> {status.success}</p>
          <p><b>Failed:</b> {status.failed}</p>

          {/* Progress Bar */}
          <div style={styles.progressBar}>
            <div
              style={{
                ...styles.progressFill,
                width:
                  status.processed > 0
                    ? `${(status.success / status.processed) * 100}%`
                    : "0%",
              }}
            />
          </div>
        </div>
      )}
    </div>
  );
};

export default App;