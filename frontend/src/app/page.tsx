'use client';

/**
 * Main application page with Azure AD authentication and content display.
 */
import { useEffect, useState } from 'react';
import { useMsal } from '@azure/msal-react';
import { InteractionStatus } from '@azure/msal-browser';
import { apiService } from '@/services/api';
import { ContentData, ApiResponse } from '@/types';
import LoadingSpinner from '@/components/LoadingSpinner';
import ErrorMessage from '@/components/ErrorMessage';
import ContentCard from '@/components/ContentCard';
import ImageDisplay from '@/components/ImageDisplay';
import QuoteDisplay from '@/components/QuoteDisplay';
import FactDisplay from '@/components/FactDisplay';
import { loginRequest } from '@/lib/auth';

export default function Home() {
  const { instance, accounts, inProgress } = useMsal();
  const [content, setContent] = useState<ContentData | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [userName, setUserName] = useState<string>('');

  // Handle authentication and data fetching
  useEffect(() => {
    const initializeAuth = async () => {
      if (inProgress === InteractionStatus.None && accounts.length > 0) {
        try {
          // User is signed in, get access token
          const account = accounts[0];
          setUserName(account.name || account.username);

          const response = await instance.acquireTokenSilent({
            ...loginRequest,
            account: account,
          });

          // Set token in API service
          apiService.setAuthToken(response.accessToken);

          // Fetch content
          await fetchContent();
        } catch (err) {
          console.error('Token acquisition error:', err);
          setError('Failed to authenticate. Please try logging in again.');
          setLoading(false);
        }
      } else if (inProgress === InteractionStatus.None) {
        // No user signed in
        setLoading(false);
      }
    };

    initializeAuth();
  }, [instance, accounts, inProgress]);

  const fetchContent = async () => {
    try {
      setLoading(true);
      setError(null);
      const response: ApiResponse<ContentData> = await apiService.getContent();

      if (response.success && response.data) {
        setContent(response.data);
      } else {
        setError(response.message || 'Failed to fetch content');
      }
    } catch (err: any) {
      console.error('Content fetch error:', err);
      setError(err.response?.data?.message || 'Failed to fetch content from server');
    } finally {
      setLoading(false);
    }
  };

  const handleLogin = async () => {
    try {
      await instance.loginPopup(loginRequest);
    } catch (err) {
      console.error('Login error:', err);
      setError('Failed to sign in. Please try again.');
    }
  };

  const handleLogout = () => {
    instance.logoutPopup();
    apiService.clearAuthToken();
    setContent(null);
  };

  const handleRefresh = () => {
    fetchContent();
  };

  // Show loading spinner during authentication
  if (loading || inProgress !== InteractionStatus.None) {
    return <LoadingSpinner />;
  }

  // Show login screen if not authenticated
  if (accounts.length === 0) {
    return (
      <div className="min-h-screen flex items-center justify-center p-4 bg-gradient-to-br from-primary-50 via-white to-primary-100 dark:from-gray-900 dark:via-gray-800 dark:to-gray-900">
        <div className="glass rounded-3xl p-12 max-w-md text-center shadow-2xl">
          <div className="mb-6">
            <div className="w-20 h-20 mx-auto bg-gradient-to-br from-primary-400 to-primary-600 rounded-2xl flex items-center justify-center shadow-lg">
              <svg
                className="w-10 h-10 text-white"
                fill="none"
                stroke="currentColor"
                viewBox="0 0 24 24"
              >
                <path
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  strokeWidth={2}
                  d="M13 10V3L4 14h7v7l9-11h-7z"
                />
              </svg>
            </div>
          </div>
          <h1 className="text-4xl font-bold mb-4 gradient-text">
            Daily Inspiration Hub
          </h1>
          <p className="text-gray-600 dark:text-gray-300 mb-8 text-lg">
            Your personalized source of daily facts, inspiring quotes, and stunning imagery
          </p>
          <button
            onClick={handleLogin}
            className="w-full px-8 py-4 bg-gradient-to-r from-primary-500 to-primary-600 hover:from-primary-600 hover:to-primary-700 text-white font-semibold rounded-xl transition-all duration-200 shadow-lg hover:shadow-xl transform hover:-translate-y-0.5"
          >
            Sign in with Microsoft
          </button>
        </div>
      </div>
    );
  }

  // Show error state
  if (error && !content) {
    return <ErrorMessage message={error} onRetry={handleRefresh} />;
  }

  // Show main content
  return (
    <div className="min-h-screen bg-gradient-to-br from-primary-50 via-white to-primary-100 dark:from-gray-900 dark:via-gray-800 dark:to-gray-900">
      {/* Header */}
      <header className="glass border-b border-gray-200 dark:border-gray-700">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              <div className="w-10 h-10 bg-gradient-to-br from-primary-400 to-primary-600 rounded-lg flex items-center justify-center">
                <svg
                  className="w-6 h-6 text-white"
                  fill="none"
                  stroke="currentColor"
                  viewBox="0 0 24 24"
                >
                  <path
                    strokeLinecap="round"
                    strokeLinejoin="round"
                    strokeWidth={2}
                    d="M13 10V3L4 14h7v7l9-11h-7z"
                  />
                </svg>
              </div>
              <h1 className="text-xl font-bold text-gray-800 dark:text-white">
                Daily Inspiration Hub
              </h1>
            </div>
            <div className="flex items-center gap-4">
              <span className="text-sm text-gray-600 dark:text-gray-300 hidden sm:inline">
                Welcome, {userName}
              </span>
              <button
                onClick={handleRefresh}
                disabled={loading}
                className="p-2 hover:bg-gray-200 dark:hover:bg-gray-700 rounded-lg transition-colors"
                title="Refresh content"
              >
                <svg
                  className={`w-5 h-5 text-gray-600 dark:text-gray-300 ${loading ? 'animate-spin' : ''}`}
                  fill="none"
                  stroke="currentColor"
                  viewBox="0 0 24 24"
                >
                  <path
                    strokeLinecap="round"
                    strokeLinejoin="round"
                    strokeWidth={2}
                    d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15"
                  />
                </svg>
              </button>
              <button
                onClick={handleLogout}
                className="px-4 py-2 bg-red-500 hover:bg-red-600 text-white rounded-lg transition-colors text-sm"
              >
                Sign Out
              </button>
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {content ? (
          <div className="space-y-6">
            {/* Hero Image */}
            <div className="animate-fade-in">
              <ImageDisplay image={content.image} />
            </div>

            {/* Content Grid */}
            <div className="grid md:grid-cols-2 gap-6 animate-slide-up">
              {/* Daily Fact */}
              <ContentCard
                title="Daily Fact"
                icon={
                  <svg
                    className="w-6 h-6"
                    fill="none"
                    stroke="currentColor"
                    viewBox="0 0 24 24"
                  >
                    <path
                      strokeLinecap="round"
                      strokeLinejoin="round"
                      strokeWidth={2}
                      d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"
                    />
                  </svg>
                }
              >
                <FactDisplay fact={content.fact} />
              </ContentCard>

              {/* Comedy Quote */}
              <ContentCard
                title="Quote of the Day"
                icon={
                  <svg
                    className="w-6 h-6"
                    fill="none"
                    stroke="currentColor"
                    viewBox="0 0 24 24"
                  >
                    <path
                      strokeLinecap="round"
                      strokeLinejoin="round"
                      strokeWidth={2}
                      d="M8 12h.01M12 12h.01M16 12h.01M21 12c0 4.418-4.03 8-9 8a9.863 9.863 0 01-4.255-.949L3 20l1.395-3.72C3.512 15.042 3 13.574 3 12c0-4.418 4.03-8 9-8s9 3.582 9 8z"
                    />
                  </svg>
                }
              >
                <QuoteDisplay quote={content.quote} />
              </ContentCard>
            </div>
          </div>
        ) : (
          <div className="text-center py-12">
            <p className="text-gray-600 dark:text-gray-400">
              Click refresh to load content
            </p>
          </div>
        )}
      </main>

      {/* Footer */}
      <footer className="mt-12 py-6 text-center text-sm text-gray-500 dark:text-gray-400">
        <p>Powered by Azure AD, Flask API, and Next.js</p>
      </footer>
    </div>
  );
}
