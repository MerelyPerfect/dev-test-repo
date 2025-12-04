/**
 * Content card component with elegant design.
 */
'use client';

import { ReactNode } from 'react';

interface ContentCardProps {
  title: string;
  icon: ReactNode;
  children: ReactNode;
  className?: string;
}

export default function ContentCard({ title, icon, children, className = '' }: ContentCardProps) {
  return (
    <div className={`glass rounded-2xl p-6 shadow-xl hover:shadow-2xl transition-all duration-300 transform hover:-translate-y-1 ${className}`}>
      <div className="flex items-center gap-3 mb-4">
        <div className="text-primary-600 dark:text-primary-400">
          {icon}
        </div>
        <h3 className="text-xl font-bold text-gray-800 dark:text-white">
          {title}
        </h3>
      </div>
      <div className="text-gray-700 dark:text-gray-300">
        {children}
      </div>
    </div>
  );
}
