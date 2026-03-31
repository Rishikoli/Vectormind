import React, { useState, useEffect } from 'react';
import { Search, Shield, Brain, CheckCircle, RefreshCcw, BookOpen, Activity, Zap } from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';
import axios from 'axios';
import LogicMap from './components/LogicMap';
import LatexRenderer from './components/LatexRenderer';
import DocumentUpload from './components/DocumentUpload';
import SecondBrain from './components/SecondBrain';

const App = () => {
  const [query, setQuery] = useState('');
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [results, setResults] = useState(null);
  const [activeStep, setActiveStep] = useState(0);
  const [overrides, setOverrides] = useState({});
  const [showBrain, setShowBrain] = useState(false);

  const handleAnalyze = async (customOverrides = null) => {
    if (!query) return;
    setIsAnalyzing(true);
    setResults(null);
    setActiveStep(0);
    const useOverrides = customOverrides || overrides;

    try {
      // Simulate pipeline delay
      const steps = [1, 2, 3, 4];
      for (const step of steps) {
        setActiveStep(step);
        await new Promise(r => setTimeout(r, 800));
      }

      const response = await axios.post('http://localhost:8000/analyze', { 
        prompt: query,
        assumptions_override: useOverrides 
      });
      setResults(response.data);
    } catch (error) {
      console.error("Analysis failed", error);
    } finally {
      setIsAnalyzing(false);
    }
  };

  const steps = [
    { id: 1, name: "Assumption Extractor", icon: <Shield size={20} />, desc: "Identifying hidden conditions" },
    { id: 2, name: "Reasoning Engine", icon: <Brain size={20} />, desc: "Building logical chain" },
    { id: 3, name: "Verification Engine", icon: <Activity size={20} />, desc: "Auditing logic integrity" },
    { id: 4, name: "Refinement Engine", icon: <Zap size={20} />, desc: "Optimizing final output" }
  ];

  return (
    <div className="hud-container">
      <header className="header">
        <div className="logo">
          <Brain className="lucide-icon" /> VectorMind
        </div>
        <div style={{ display: 'flex', gap: '1rem', alignItems: 'center' }}>
          <button 
            className="glass-panel" 
            style={{ color: 'var(--accent-cyan)', border: '1px solid var(--accent-cyan)', padding: '0.4rem 0.8rem', cursor: 'pointer' }}
            onClick={() => setShowBrain(true)}
          >
            OPEN SECOND BRAIN
          </button>
          <div className="status-badge glass-panel" style={{ padding: '0.5rem 1rem', fontSize: '0.8rem' }}>
            SYSTEM READY // v1.2.0
          </div>
        </div>
      </header>

      <section className="input-section">
        <DocumentUpload />
        <div style={{ position: 'relative' }}>
          <input 
            type="text" 
            placeholder="Enter scientific query (e.g., 'Orbital stability of binary stars')" 
            className="search-bar"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            onKeyDown={(e) => e.key === 'Enter' && handleAnalyze()}
          />
          <button 
            className="button-primary" 
            style={{ position: 'absolute', right: '10px', top: '10px', bottom: '10px' }}
            onClick={() => handleAnalyze()}
            disabled={isAnalyzing}
          >
            {isAnalyzing ? "ANALYZING..." : "ANALYZE"}
          </button>
        </div>
      </section>

      <AnimatePresence>
        {isAnalyzing && (
          <motion.div 
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0 }}
            className="pipeline-grid"
          >
            {steps.map((step) => (
              <div key={step.id} className={`agent-card glass-panel ${activeStep >= step.id ? 'active' : ''}`}>
                <div style={{ display: 'flex', gap: '1rem', alignItems: 'center' }}>
                  <div style={{ color: activeStep >= step.id ? 'var(--accent-cyan)' : 'var(--text-secondary)' }}>
                    {step.icon}
                  </div>
                  <div>
                    <h3 style={{ fontSize: '1rem', color: activeStep >= step.id ? 'white' : 'var(--text-secondary)' }}>{step.name}</h3>
                    <p style={{ fontSize: '0.8rem', color: 'var(--text-secondary)' }}>{step.desc}</p>
                  </div>
                </div>
                {activeStep === step.id && (
                  <motion.div 
                    layoutId="loader"
                    className="loader-bar"
                    style={{ position: 'absolute', bottom: 0, left: 0, height: '2px', background: 'var(--accent-cyan)', width: '100%' }}
                    animate={{ x: ["-100%", "100%"] }}
                    transition={{ repeat: Infinity, duration: 1 }}
                  />
                )}
              </div>
            ))}
          </motion.div>
        )}
      </AnimatePresence>

      {results && (
        <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="results-view">
          <div className="pipeline-grid">
            <div className="glass-panel" style={{ padding: '2rem', gridColumn: 'span 2' }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '1.5rem' }}>
                <h2 style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                  <CheckCircle color="var(--success)" /> Final Intelligence Report
                </h2>
                <div className={`trust-index trust-${results.verification.trust_index.toLowerCase()}`}>
                  TRUST INDEX: {results.verification.trust_index} ({Math.round(results.verification.confidence_score * 100)}%)
                </div>
              </div>
              
              <div style={{ marginBottom: '2rem' }}>
                <h3 style={{ color: 'var(--accent-cyan)', marginBottom: '0.5rem', fontSize: '0.9rem' }}>SCIENTIFIC REASONING</h3>
                <div style={{ fontSize: '1.1rem', lineHeight: '1.6' }}>
                  <LatexRenderer text={results.final_answer} />
                </div>
              </div>

              <div className="citations-grid" style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '1rem' }}>
                {results.citations.map((cite, i) => (
                  <div key={i} className="glass-panel" style={{ padding: '1rem', background: 'rgba(255,255,255,0.02)' }}>
                    <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', color: 'var(--accent-blue)', fontSize: '0.8rem', marginBottom: '0.5rem' }}>
                      <BookOpen size={14} /> SOURCE GROUNDING
                    </div>
                    <div style={{ fontWeight: 'bold', fontSize: '0.9rem' }}>{cite.title}</div>
                    <div style={{ fontSize: '0.75rem', color: 'var(--text-secondary)' }}>{cite.snippet}</div>
                  </div>
                ))}
              </div>

              <div style={{ marginTop: '2rem' }}>
                <h3 style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', color: 'var(--accent-cyan)', fontSize: '0.9rem', marginBottom: '1rem' }}>
                  <Activity size={16} /> INTERACTIVE LOGIC MAP
                </h3>
                <LogicMap assumptions={results.assumptions} steps={results.reasoning_chain} />
              </div>
            </div>

            <div className="glass-panel" style={{ padding: '1.5rem' }}>
              <h3 style={{ fontSize: '1rem', marginBottom: '1rem' }}>LOGIC VERIFICATION</h3>
              <div style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
                {results.assumptions.map((a) => (
                  <div key={a.id} style={{ padding: '0.5rem', borderLeft: '2px solid var(--accent-blue)', background: 'rgba(255,255,255,0.03)', marginBottom: '0.5rem' }}>
                    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                      <div style={{ fontSize: '0.7rem', color: 'var(--text-secondary)', textTransform: 'uppercase' }}>{a.category} Assumption</div>
                      <button 
                        onClick={() => {
                          const newText = prompt("Override assumption:", a.text);
                          if (newText) {
                            const newOverrides = { ...overrides, [a.id]: newText };
                            setOverrides(newOverrides);
                            handleAnalyze(newOverrides);
                          }
                        }}
                        style={{ background: 'none', border: '1px solid rgba(255,255,255,0.2)', color: 'var(--accent-cyan)', fontSize: '0.6rem', padding: '2px 4px', cursor: 'pointer' }}
                      >
                        WHAT IF?
                      </button>
                    </div>
                    <div style={{ fontSize: '0.85rem' }}>{a.text}</div>
                    {overrides[a.id] && <div style={{ fontSize: '0.7rem', color: 'var(--warning)' }}>Modified</div>}
                  </div>
                ))}
              </div>
            </div>
          </div>

          <div className="glass-panel" style={{ padding: '2rem', marginTop: '2rem' }}>
            <h3 style={{ marginBottom: '1rem', display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
              <RefreshCcw size={18} /> Semantic Comparison: VectorMind vs Raw LLM
            </h3>
            <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '2rem' }}>
              <div style={{ opacity: 0.6 }}>
                <h4 style={{ fontSize: '0.8rem', color: 'var(--error)', marginBottom: '0.5rem' }}>RAW GEMINI OUTPUT (UNCALIBRATED)</h4>
                <p style={{ fontSize: '0.9rem' }}>{results.raw_llm_comparison}</p>
              </div>
              <div style={{ borderLeft: '1px solid rgba(255,255,255,0.1)', paddingLeft: '2rem' }}>
                <h4 style={{ fontSize: '0.8rem', color: 'var(--success)', marginBottom: '0.5rem' }}>VECTORMIND REFINED OUTPUT</h4>
                <div style={{ fontSize: '0.9rem' }}>
                  <LatexRenderer text={results.final_answer} />
                </div>
              </div>
            </div>
          </div>
        </motion.div>
      )}
      <AnimatePresence>
        {showBrain && <SecondBrain onClose={() => setShowBrain(false)} />}
      </AnimatePresence>
    </div>
  );
};

export default App;
