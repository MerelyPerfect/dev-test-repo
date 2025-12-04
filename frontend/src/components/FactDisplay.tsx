/**
 * Fact display component with modern design.
 */
'use client';

import { Fact } from '@/types';

interface FactDisplayProps {
  fact: Fact;
}

export default function FactDisplay({ fact }: FactDisplayProps) {
  return (
    <div>
      <p className="text-base md:text-lg leading-relaxed mb-3">
        {fact.text}
      </p>
      <div className="flex items-center justify-between text-xs text-gray-500 dark:text-gray-400 pt-3 border-t border-gray-200 dark:border-gray-700">
        <span className="px-2 py-1 bg-primary-100 dark:bg-primary-900 text-primary-700 dark:text-primary-300 rounded-full">
          {fact.category}
        </span>
        <span>{fact.source}</span>
      </div>
    </div>
  );
}
