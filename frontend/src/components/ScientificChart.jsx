import React from 'react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Legend } from 'recharts';

const ScientificChart = ({ data, title }) => {
  if (!data || data.length === 0) return null;

  return (
    <div className="glass-panel" style={{ padding: '1.5rem', marginTop: '1.5rem', background: 'rgba(0,0,0,0.2)' }}>
      <h4 style={{ fontSize: '0.75rem', opacity: 0.5, letterSpacing: '1.5px', marginBottom: '1.5rem', textAlign: 'center' }}>
        {title || 'NUMERICAL TREND ANALYSIS'}
      </h4>
      <div style={{ width: '100%', height: 300 }}>
        <ResponsiveContainer>
          <LineChart data={data}>
            <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.05)" />
            <XAxis 
              dataKey="x" 
              stroke="rgba(255,255,255,0.4)" 
              fontSize={10} 
              tickFormatter={(val) => typeof val === 'number' ? val.toFixed(2) : val}
            />
            <YAxis 
              stroke="rgba(255,255,255,0.4)" 
              fontSize={10}
              tickFormatter={(val) => typeof val === 'number' ? val.toExponential(1) : val}
            />
            <Tooltip 
              contentStyle={{ background: '#111', border: '1px solid var(--accent-cyan)', color: '#fff', fontSize: '11px' }}
              itemStyle={{ color: 'var(--accent-cyan)' }}
            />
            <Legend wrapperStyle={{ fontSize: '10px', paddingTop: '10px' }} />
            <Line 
              type="monotone" 
              dataKey="y" 
              stroke="var(--accent-cyan)" 
              strokeWidth={2} 
              dot={{ fill: 'var(--accent-cyan)', r: 3 }}
              activeDot={{ r: 5, stroke: '#fff', strokeWidth: 1 }}
              animationDuration={1500}
            />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
};

export default ScientificChart;
