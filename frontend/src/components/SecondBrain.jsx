import React, { useEffect, useRef, useState } from 'react';
import * as d3 from 'd3';
import axios from 'axios';

const SecondBrain = ({ onClose }) => {
  const svgRef = useRef();
  const [sessions, setSessions] = useState([]);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const resp = await axios.get('http://localhost:8000/sessions');
        setSessions(resp.data);
      } catch (err) {
        console.error("Failed to fetch sessions", err);
      }
    };
    fetchData();
  }, []);

  useEffect(() => {
    if (sessions.length === 0) return;

    const width = window.innerWidth;
    const height = window.innerHeight;

    const nodes = [];
    const links = [];

    // Create session nodes
    sessions.forEach(s => {
      nodes.push({ id: s.session_id, label: s.query, type: 'session' });
      
      // Create assumption nodes and link them
      s.assumptions.forEach(a => {
        const assumptionId = `assumption-${a.text.slice(0, 20)}`;
        if (!nodes.find(n => n.id === assumptionId)) {
          nodes.push({ id: assumptionId, label: a.text.slice(0, 40) + "...", type: 'assumption' });
        }
        links.push({ source: s.session_id, target: assumptionId });
      });
    });

    const svg = d3.select(svgRef.current)
      .attr('width', width)
      .attr('height', height);
    
    svg.selectAll("*").remove();

    const simulation = d3.forceSimulation(nodes)
      .force('link', d3.forceLink(links).id(d => d.id).distance(100))
      .force('charge', d3.forceManyBody().strength(-200))
      .force('center', d3.forceCenter(width / 2, height / 2));

    const link = svg.append('g')
      .selectAll('line')
      .data(links)
      .enter().append('line')
      .attr('stroke', 'rgba(255,255,255,0.1)')
      .attr('stroke-width', 1);

    const node = svg.append('g')
      .selectAll('g')
      .data(nodes)
      .enter().append('g')
      .call(d3.drag()
        .on('start', dragstarted)
        .on('drag', dragged)
        .on('end', dragended));

    node.append('circle')
      .attr('r', d => d.type === 'session' ? 8 : 4)
      .attr('fill', d => d.type === 'session' ? 'var(--accent-cyan)' : 'var(--accent-blue)')
      .attr('filter', 'drop-shadow(0 0 5px var(--accent-cyan))');

    node.append('text')
      .text(d => d.label)
      .attr('fill', 'white')
      .attr('font-size', '10px')
      .attr('dx', 12)
      .attr('dy', 4)
      .style('pointer-events', 'none')
      .style('opacity', 0.6);

    simulation.on('tick', () => {
      link
        .attr('x1', d => d.source.x)
        .attr('y1', d => d.source.y)
        .attr('x2', d => d.target.x)
        .attr('y2', d => d.target.y);

      node
        .attr('transform', d => `translate(${d.x},${d.y})`);
    });

    function dragstarted(event) {
      if (!event.active) simulation.alphaTarget(0.3).restart();
      event.subject.fx = event.subject.x;
      event.subject.fy = event.subject.y;
    }

    function dragged(event) {
      event.subject.fx = event.x;
      event.subject.fy = event.y;
    }

    function dragended(event) {
      if (!event.active) simulation.alphaTarget(0);
      event.subject.fx = null;
      event.subject.fy = null;
    }

  }, [sessions]);

  return (
    <div className="second-brain-overlay">
      <button className="close-btn" onClick={onClose}>CLOSE GRAPH [ESC]</button>
      <div className="legend">
        <div><span className="dot cyan"></span> Analysis Session</div>
        <div><span className="dot blue"></span> Shared Assumption</div>
      </div>
      <svg ref={svgRef}></svg>
    </div>
  );
};

export default SecondBrain;
