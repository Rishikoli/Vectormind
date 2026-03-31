import React, { useEffect, useRef } from 'react';
import * as d3 from 'd3';

const LogicMap = ({ assumptions, steps }) => {
  const svgRef = useRef();

  useEffect(() => {
    if (!assumptions || !steps) return;

    const width = 800;
    const height = 400;
    const svg = d3.select(svgRef.current);
    svg.selectAll("*").remove();

    const nodes = [
      ...assumptions.map(a => ({ id: a.id, label: a.text, type: 'assumption' })),
      ...steps.map(s => ({ id: `S${s.step_number}`, label: s.content, type: 'step' }))
    ];

    const links = [];
    steps.forEach(s => {
      s.based_on_assumptions.forEach(aid => {
        links.push({ source: aid, target: `S${s.step_number}` });
      });
    });

    const simulation = d3.forceSimulation(nodes)
      .force("link", d3.forceLink(links).id(d => d.id).distance(100))
      .force("charge", d3.forceManyBody().strength(-200))
      .force("center", d3.forceCenter(width / 2, height / 2));

    const link = svg.append("g")
      .selectAll("line")
      .data(links)
      .enter().append("line")
      .attr("stroke", "rgba(255,255,255,0.2)")
      .attr("stroke-width", 1);

    const node = svg.append("g")
      .selectAll("circle")
      .data(nodes)
      .enter().append("g");

    node.append("circle")
      .attr("r", 8)
      .attr("fill", d => d.type === 'assumption' ? "#00f2ff" : "#007aff");

    node.append("text")
      .text(d => d.label.substring(0, 20) + "...")
      .attr("x", 12)
      .attr("y", 4)
      .attr("fill", "white")
      .attr("font-size", "10px");

    simulation.on("tick", () => {
      link
        .attr("x1", d => d.source.x)
        .attr("y1", d => d.source.y)
        .attr("x2", d => d.target.x)
        .attr("y2", d => d.target.y);

      node
        .attr("transform", d => `translate(${d.x},${d.y})`);
    });

  }, [assumptions, steps]);

  return (
    <div className="logic-map-container">
      <svg ref={svgRef} width="100%" height="100%" preserveAspectRatio="xMidYMid meet"></svg>
    </div>
  );
};

export default LogicMap;
