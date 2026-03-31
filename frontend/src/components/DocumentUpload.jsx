import React, { useState } from 'react';
import { Upload, FileText, CheckCircle, XCircle } from 'lucide-react';
import axios from 'axios';

const DocumentUpload = ({ onUploadSuccess }) => {
  const [isUploading, setIsUploading] = useState(false);
  const [status, setStatus] = useState(null);

  const handleFileChange = async (e) => {
    const file = e.target.files[0];
    if (!file) return;

    setIsUploading(true);
    setStatus(null);

    const formData = new FormData();
    formData.append('file', file);

    try {
      await axios.post('http://localhost:8000/upload-doc', formData, {
        headers: { 'Content-Type': 'multipart/form-data' }
      });
      setStatus({ type: 'success', message: `${file.name} uploaded.` });
      if (onUploadSuccess) onUploadSuccess();
    } catch (error) {
      setStatus({ type: 'error', message: "Upload failed." });
    } finally {
      setIsUploading(false);
    }
  };

  return (
    <div className="glass-panel" style={{ padding: '1rem', marginBottom: '1rem' }}>
      <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
          <Upload size={18} className="lucide-icon" style={{ color: 'var(--accent-cyan)' }} />
          <span style={{ fontSize: '0.9rem', fontWeight: 'bold' }}>GROUNDING CORPUS</span>
        </div>
        <label className="upload-btn">
          {isUploading ? "INGESTING..." : "UPLOAD PDF"}
          <input type="file" accept=".pdf" onChange={handleFileChange} hidden disabled={isUploading} />
        </label>
      </div>
      
      {status && (
        <div style={{ 
          marginTop: '0.5rem', 
          fontSize: '0.75rem', 
          display: 'flex', 
          alignItems: 'center', 
          gap: '0.4rem',
          color: status.type === 'success' ? 'var(--success)' : 'var(--error)' 
        }}>
          {status.type === 'success' ? <CheckCircle size={12} /> : <XCircle size={12} />}
          {status.message}
        </div>
      )}
    </div>
  );
};

export default DocumentUpload;
