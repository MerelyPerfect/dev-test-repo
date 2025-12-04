/**
 * Image display component with photographer attribution.
 */
'use client';

import { Image as ImageType } from '@/types';

interface ImageDisplayProps {
  image: ImageType;
}

export default function ImageDisplay({ image }: ImageDisplayProps) {
  return (
    <div className="relative group overflow-hidden rounded-2xl shadow-2xl">
      <div className="aspect-video w-full">
        <img
          src={image.url}
          alt={image.description}
          className="w-full h-full object-cover transition-transform duration-500 group-hover:scale-110"
        />
      </div>

      {/* Gradient overlay */}
      <div className="absolute inset-0 bg-gradient-to-t from-black/70 via-black/20 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-300">
        <div className="absolute bottom-0 left-0 right-0 p-6">
          <p className="text-white text-sm mb-2">{image.description}</p>
          <a
            href={image.photographer_url}
            target="_blank"
            rel="noopener noreferrer"
            className="text-white/90 hover:text-white text-xs flex items-center gap-1 transition-colors"
          >
            <svg
              className="w-4 h-4"
              fill="none"
              stroke="currentColor"
              viewBox="0 0 24 24"
            >
              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                strokeWidth={2}
                d="M3 9a2 2 0 012-2h.93a2 2 0 001.664-.89l.812-1.22A2 2 0 0110.07 4h3.86a2 2 0 011.664.89l.812 1.22A2 2 0 0018.07 7H19a2 2 0 012 2v9a2 2 0 01-2 2H5a2 2 0 01-2-2V9z"
              />
              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                strokeWidth={2}
                d="M15 13a3 3 0 11-6 0 3 3 0 016 0z"
              />
            </svg>
            Photo by {image.photographer}
          </a>
        </div>
      </div>
    </div>
  );
}
