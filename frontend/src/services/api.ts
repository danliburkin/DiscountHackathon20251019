import type { Session, TransactionUploadResponse, TransactionsListResponse } from '../types';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

// Session Management
export const createSession = async (): Promise<Session> => {
  const response = await fetch(`${API_BASE_URL}/api/v1/sessions`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({ detail: 'Failed to create session' }));
    throw new Error(error.detail || 'Failed to create session');
  }

  return response.json();
};

export const deleteSession = async (sessionId: string): Promise<void> => {
  const response = await fetch(`${API_BASE_URL}/api/v1/sessions/${sessionId}`, {
    method: 'DELETE',
  });

  if (!response.ok && response.status !== 204) {
    const error = await response.json().catch(() => ({ detail: 'Failed to delete session' }));
    throw new Error(error.detail || 'Failed to delete session');
  }
};

// Transaction Operations
export const uploadTransactions = async (
  sessionId: string,
  file: File
): Promise<TransactionUploadResponse> => {
  const formData = new FormData();
  formData.append('file', file);

  const response = await fetch(
    `${API_BASE_URL}/api/v1/sessions/${sessionId}/transactions/upload`,
    {
      method: 'POST',
      body: formData,
    }
  );

  if (!response.ok) {
    const error = await response.json().catch(() => ({ detail: 'Failed to upload transactions' }));
    throw new Error(error.detail || 'Failed to upload transactions');
  }

  return response.json();
};

export const getTransactions = async (sessionId: string): Promise<TransactionsListResponse> => {
  const response = await fetch(`${API_BASE_URL}/api/v1/sessions/${sessionId}/transactions`);

  if (!response.ok) {
    const error = await response.json().catch(() => ({ detail: 'Failed to fetch transactions' }));
    throw new Error(error.detail || 'Failed to fetch transactions');
  }

  return response.json();
};

// Health Check
export const healthCheck = async (): Promise<{ status: string; message: string }> => {
  const response = await fetch(`${API_BASE_URL}/health`);
  
  if (!response.ok) {
    throw new Error('Backend is not responding');
  }

  return response.json();
};

// Document Operations
export interface Document {
  document_id: string;
  filename: string;
  file_type: string;
  file_url?: string;
  file_size: number;
  status: string;
  ocr_text?: string;
  vendor?: string;
  amount?: number;
  currency?: string;
  date?: string;
  description?: string;
  document_type?: string;
  confidence?: number;
  error_message?: string;
  created_at: string;
  processed_at?: string;
}

export interface DocumentUploadResponse {
  job_id: string;
  files_queued: number;
  message: string;
  documents: Document[];
}

export interface DocumentsListResponse {
  documents: Document[];
}

export const uploadDocuments = async (
  sessionId: string,
  files: File[]
): Promise<DocumentUploadResponse> => {
  const formData = new FormData();
  files.forEach(file => formData.append('files', file));

  const response = await fetch(
    `${API_BASE_URL}/api/v1/sessions/${sessionId}/documents/upload`,
    {
      method: 'POST',
      body: formData,
    }
  );

  if (!response.ok) {
    const error = await response.json().catch(() => ({ detail: 'Failed to upload documents' }));
    throw new Error(error.detail || 'Failed to upload documents');
  }

  return response.json();
};

export const getDocuments = async (sessionId: string): Promise<DocumentsListResponse> => {
  const response = await fetch(`${API_BASE_URL}/api/v1/sessions/${sessionId}/documents`);

  if (!response.ok) {
    const error = await response.json().catch(() => ({ detail: 'Failed to fetch documents' }));
    throw new Error(error.detail || 'Failed to fetch documents');
  }

  return response.json();
};

// Matching Operations
export interface Match {
  id: string;
  session_id: string;
  transaction_id: string;
  document_id: string;
  confidence: number;
  match_type: string;
  created_by: string;
  created_at: string;
  transaction?: any;
  document?: Document;
}

export interface MatchingSummary {
  total_transactions: number;
  matched: number;
  unmatched: number;
  orphaned_documents: number;
  match_percentage: number;
  exact_matches: number;
  high_confidence_matches: number;
  medium_confidence_matches: number;
}

export interface MatchingResponse {
  summary: MatchingSummary;
  matches: Match[];
  unmatched_transactions: any[];
  orphaned_documents: Document[];
}

export interface MatchingOptions {
  tolerance_days?: number;
  amount_tolerance?: number;
  use_fuzzy_matching?: boolean;
}

export const runMatching = async (
  sessionId: string,
  options?: MatchingOptions
): Promise<MatchingResponse> => {
  const response = await fetch(
    `${API_BASE_URL}/api/v1/sessions/${sessionId}/matching/run`,
    {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(options || {}),
    }
  );

  if (!response.ok) {
    const error = await response.json().catch(() => ({ detail: 'Failed to run matching' }));
    throw new Error(error.detail || 'Failed to run matching');
  }

  return response.json();
};

export const createManualMatch = async (
  sessionId: string,
  transactionId: string,
  documentId: string
): Promise<{ match_id: string; message: string }> => {
  const response = await fetch(
    `${API_BASE_URL}/api/v1/sessions/${sessionId}/matching/manual`,
    {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        transaction_id: transactionId,
        document_id: documentId,
      }),
    }
  );

  if (!response.ok) {
    const error = await response.json().catch(() => ({ detail: 'Failed to create manual match' }));
    throw new Error(error.detail || 'Failed to create manual match');
  }

  return response.json();
};

export const unmatch = async (
  sessionId: string,
  matchId: string
): Promise<{ message: string }> => {
  const response = await fetch(
    `${API_BASE_URL}/api/v1/sessions/${sessionId}/matching/${matchId}`,
    {
      method: 'DELETE',
    }
  );

  if (!response.ok) {
    const error = await response.json().catch(() => ({ detail: 'Failed to unmatch' }));
    throw new Error(error.detail || 'Failed to unmatch');
  }

  return response.json();
};

export const getMatches = async (sessionId: string): Promise<{ matches: Match[] }> => {
  const response = await fetch(`${API_BASE_URL}/api/v1/sessions/${sessionId}/matching`);

  if (!response.ok) {
    const error = await response.json().catch(() => ({ detail: 'Failed to fetch matches' }));
    throw new Error(error.detail || 'Failed to fetch matches');
  }

  return response.json();
};

