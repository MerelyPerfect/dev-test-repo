'use client';

/**
 * MSAL Provider wrapper for Azure AD authentication.
 */
import { MsalProvider } from '@azure/msal-react';
import { msalInstance } from '@/lib/auth';
import { ReactNode } from 'react';

interface ProvidersProps {
  children: ReactNode;
}

export function Providers({ children }: ProvidersProps) {
  return <MsalProvider instance={msalInstance}>{children}</MsalProvider>;
}
