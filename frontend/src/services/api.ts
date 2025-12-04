/**
 * API service for backend communication.
 * Handles all HTTP requests with authentication.
 */
import axios, { AxiosInstance, AxiosError } from 'axios';
import { ContentData, ApiResponse } from '@/types';

class ApiService {
  private client: AxiosInstance;
  private baseURL: string;

  constructor() {
    this.baseURL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:5000';
    this.client = axios.create({
      baseURL: this.baseURL,
      timeout: 10000,
      headers: {
        'Content-Type': 'application/json',
      },
    });

    // Response interceptor for error handling
    this.client.interceptors.response.use(
      (response) => response,
      (error: AxiosError) => {
        console.error('API Error:', error.message);
        return Promise.reject(error);
      }
    );
  }

  /**
   * Set authorization token for requests.
   */
  setAuthToken(token: string) {
    this.client.defaults.headers.common['Authorization'] = `Bearer ${token}`;
  }

  /**
   * Remove authorization token.
   */
  clearAuthToken() {
    delete this.client.defaults.headers.common['Authorization'];
  }

  /**
   * Health check endpoint.
   */
  async healthCheck(): Promise<{ status: string; service: string; version: string }> {
    const response = await this.client.get('/health');
    return response.data;
  }

  /**
   * Get curated content (fact, quote, image).
   */
  async getContent(): Promise<ApiResponse<ContentData>> {
    const response = await this.client.get<ApiResponse<ContentData>>('/api/v1/content');
    return response.data;
  }

  /**
   * Get daily fact only.
   */
  async getFact() {
    const response = await this.client.get('/api/v1/content/fact');
    return response.data;
  }

  /**
   * Get comedy quote only.
   */
  async getQuote() {
    const response = await this.client.get('/api/v1/content/quote');
    return response.data;
  }

  /**
   * Get random image only.
   */
  async getImage() {
    const response = await this.client.get('/api/v1/content/image');
    return response.data;
  }
}

export const apiService = new ApiService();
