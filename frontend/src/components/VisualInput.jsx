import React, { useState } from 'react';
import { Image as ImageIcon, X, Zap } from 'lucide-react';

const VisualInput = ({ onImageSelect, selectedImage }) => {
  const [preview, setPreview] = useState(null);

  const handleFileChange = (e) => {
    const file = e.target.files[0];
    if (file && file.type.startsWith('image/')) {
      const reader = new FileReader();
      reader.onloadend = () => {
        setPreview(reader.result);
        onImageSelect(file);
      };
      reader.readAsDataURL(file);
    }
  };

  const clearImage = () => {
    setPreview(null);
    onImageSelect(null);
  };

  return (
    <div className="visual-input-container" style={{ marginBottom: '1rem' }}>
      {!preview ? (
        <label className="visual-upload-label glass-panel" style={{ 
          display: 'flex', 
          flexDirection: 'column',
          alignItems: 'center',
          gap: '0.5rem',
          padding: '1.5rem',
          cursor: 'pointer',
          border: '1px dashed rgba(255,255,255,0.2)',
          transition: 'all 0.3s ease'
        }}>
          <ImageIcon size={24} style={{ color: 'var(--accent-cyan)' }} />
          <span style={{ fontSize: '0.8rem', opacity: 0.7 }}>ADD VISUAL EVIDENCE (WHITEBOARD/CHART)</span>
          <input type="file" accept="image/*" onChange={handleFileChange} hidden />
        </label>
      ) : (
        <div className="visual-preview glass-panel" style={{ 
          position: 'relative',
          padding: '0.5rem',
          border: '1px solid var(--accent-cyan)'
        }}>
          <img src={preview} alt="Evidence" style={{ 
            width: '100%', 
            maxHeight: '150px', 
            objectFit: 'contain',
            borderRadius: '4px'
          }} />
          <button 
            onClick={clearImage}
            style={{
              position: 'absolute',
              top: '-10px',
              right: '-10px',
              background: 'var(--error)',
              border: 'none',
              borderRadius: '50%',
              width: '24px',
              height: '24px',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              cursor: 'pointer',
              color: 'white',
              boxShadow: '0 0 10px rgba(0,0,0,0.5)'
            }}
          >
            <X size={14} />
          </button>
          <div style={{ 
            marginTop: '0.5rem', 
            fontSize: '0.7rem', 
            display: 'flex', 
            alignItems: 'center', 
            gap: '0.3rem',
            color: 'var(--accent-cyan)'
          }}>
            <Zap size={10} />
            <span>IMAGE LOADED FOR MULTIMODAL ANALYSIS</span>
          </div>
        </div>
      )}
    </div>
  );
};

export default VisualInput;
