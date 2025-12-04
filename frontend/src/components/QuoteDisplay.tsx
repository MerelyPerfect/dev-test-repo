/**
 * Quote display component with elegant typography.
 */
'use client';

import { Quote } from '@/types';

interface QuoteDisplayProps {
  quote: Quote;
}

export default function QuoteDisplay({ quote }: QuoteDisplayProps) {
  return (
    <div className="relative">
      {/* Opening quote mark */}
      <div className="absolute -top-4 -left-2 text-6xl text-primary-300 dark:text-primary-700 opacity-50">
        "
      </div>

      <blockquote className="relative pl-6">
        <p className="text-lg md:text-xl leading-relaxed italic mb-4">
          {quote.text}
        </p>
        <footer className="flex items-center justify-between text-sm">
          <cite className="not-italic font-semibold text-primary-600 dark:text-primary-400">
            — {quote.author}
          </cite>
          <span className="text-xs text-gray-500 dark:text-gray-400">
            {quote.source}
          </span>
        </footer>
      </blockquote>

      {/* Closing quote mark */}
      <div className="absolute -bottom-4 -right-2 text-6xl text-primary-300 dark:text-primary-700 opacity-50">
        "
      </div>
    </div>
  );
}
