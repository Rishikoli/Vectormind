import React from 'react';
import 'katex/dist/katex.min.css';
import { InlineMath, BlockMath } from 'react-katex';

const LatexRenderer = ({ text }) => {
  if (!text) return null;

  // Split text by LaTeX delimiters $ ... $ or $$ ... $$
  const parts = text.split(/(\$\$[\s\S]+?\$\$|\$[\s\S]+?\$)/g);

  return (
    <span>
      {parts.map((part, index) => {
        if (part.startsWith('$$') && part.endsWith('$$')) {
          return <BlockMath key={index}>{part.slice(2, -2)}</BlockMath>;
        }
        if (part.startsWith('$') && part.endsWith('$')) {
          return <InlineMath key={index}>{part.slice(1, -1)}</InlineMath>;
        }
        return <span key={index}>{part}</span>;
      })}
    </span>
  );
};

export default LatexRenderer;
