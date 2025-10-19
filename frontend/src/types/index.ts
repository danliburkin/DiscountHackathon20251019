// API Types
export interface Session {
  session_id: string;
  created_at: string;
  expires_at: string;
}

export interface Transaction {
  id: string;
  session_id: string;
  date: string;
  description: string;
  amount: number;
  balance?: number;
  currency: string;
  original_row: number;
  created_at: string;
}

export interface TransactionUploadResponse {
  transaction_count: number;
  total_debits: number;
  total_credits: number;
  date_range: {
    start: string;
    end: string;
  };
  transactions: Transaction[];
}

export interface TransactionsListResponse {
  transactions: Transaction[];
}

// UI State Types
export interface UploadState {
  isUploading: boolean;
  isSuccess: boolean;
  error: string | null;
}


