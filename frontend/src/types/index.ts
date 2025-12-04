/**
 * Type definitions for the application.
 */

export interface Fact {
  text: string;
  source: string;
  category: string;
  timestamp: string;
}

export interface Quote {
  text: string;
  author: string;
  source: string;
  category: string;
  timestamp: string;
}

export interface Image {
  url: string;
  thumbnail: string;
  photographer: string;
  photographer_url: string;
  description: string;
  source: string;
  timestamp: string;
}

export interface ContentData {
  fact: Fact;
  quote: Quote;
  image: Image;
}

export interface User {
  name: string;
  username: string;
}

export interface ApiResponse<T> {
  success: boolean;
  data?: T;
  user?: User;
  error?: string;
  message?: string;
}
