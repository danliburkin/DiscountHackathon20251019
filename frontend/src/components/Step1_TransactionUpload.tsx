import { useState } from 'react';
import { FileUpload } from './FileUpload';
import { TransactionTable } from './TransactionTable';
import { uploadTransactions } from '../services/api';
import type { Transaction, UploadState } from '../types';

interface Step1Props {
  sessionId: string;
  onNext: () => void;
}

export function Step1_TransactionUpload({ sessionId, onNext }: Step1Props) {
  const [uploadState, setUploadState] = useState<UploadState>({
    isUploading: false,
    isSuccess: false,
    error: null,
  });
  const [transactions, setTransactions] = useState<Transaction[]>([]);
  const [summary, setSummary] = useState<{
    count: number;
    debits: number;
    credits: number;
    dateRange: { start: string; end: string };
  } | null>(null);

  const handleFileSelect = async (file: File) => {
    setUploadState({ isUploading: true, isSuccess: false, error: null });

    try {
      const response = await uploadTransactions(sessionId, file);
      
      setTransactions(response.transactions);
      setSummary({
        count: response.transaction_count,
        debits: response.total_debits,
        credits: response.total_credits,
        dateRange: response.date_range,
      });
      
      setUploadState({ isUploading: false, isSuccess: true, error: null });
    } catch (error) {
      const errorMessage = error instanceof Error ? error.message : 'שגיאה בהעלאת הקובץ';
      setUploadState({ isUploading: false, isSuccess: false, error: errorMessage });
    }
  };

  const formatAmount = (amount: number): string => {
    return new Intl.NumberFormat('he-IL', {
      minimumFractionDigits: 2,
      maximumFractionDigits: 2,
    }).format(Math.abs(amount));
  };

  const formatDate = (dateString: string): string => {
    const date = new Date(dateString);
    return date.toLocaleDateString('he-IL');
  };

  return (
    <div className="max-w-6xl mx-auto px-4 py-8">
      {/* Header */}
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-text-dark mb-2">
          העלאת קובץ תנועות בנק
        </h1>
        <p className="text-text-medium">
          Upload Bank Transactions CSV File
        </p>
      </div>

      {/* File Upload */}
      {!uploadState.isSuccess && (
        <div className="card mb-6">
          <FileUpload 
            onFileSelect={handleFileSelect} 
            isUploading={uploadState.isUploading}
          />
          
          {uploadState.isUploading && (
            <div className="mt-6 text-center">
              <div className="spinner mx-auto mb-2"></div>
              <p className="text-text-medium">מעלה ומעבד קובץ...</p>
              <p className="text-sm text-text-light">(Uploading and processing file...)</p>
            </div>
          )}
        </div>
      )}

      {/* Error Message */}
      {uploadState.error && (
        <div className="alert alert-error mb-6">
          <p className="font-medium">❌ שגיאה בהעלאת הקובץ</p>
          <p className="text-sm">{uploadState.error}</p>
        </div>
      )}

      {/* Success Message and Summary */}
      {uploadState.isSuccess && summary && (
        <>
          <div className="alert alert-success mb-6">
            <p className="font-medium">
              ✓ הקובץ הועלה בהצלחה - {summary.count} תנועות זוהו
            </p>
            <p className="text-sm">
              (File uploaded successfully - {summary.count} transactions detected)
            </p>
          </div>

          <div className="card mb-6">
            <h2 className="text-xl font-bold text-text-dark mb-4">
              סיכום (Summary)
            </h2>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
              <div className="bg-bg-light rounded-lg p-4">
                <p className="text-sm text-text-medium mb-1">סך הכנסות</p>
                <p className="text-2xl font-bold text-success">
                  ₪{formatAmount(summary.credits)}
                </p>
                <p className="text-xs text-text-light">Total Credits</p>
              </div>
              <div className="bg-bg-light rounded-lg p-4">
                <p className="text-sm text-text-medium mb-1">סך הוצאות</p>
                <p className="text-2xl font-bold text-error">
                  ₪{formatAmount(summary.debits)}
                </p>
                <p className="text-xs text-text-light">Total Debits</p>
              </div>
              <div className="bg-bg-light rounded-lg p-4">
                <p className="text-sm text-text-medium mb-1">תקופה</p>
                <p className="text-lg font-bold text-text-dark">
                  {formatDate(summary.dateRange.start)} - {formatDate(summary.dateRange.end)}
                </p>
                <p className="text-xs text-text-light">Date Range</p>
              </div>
            </div>
          </div>

          {/* Transactions Table */}
          <div className="card mb-6">
            <h2 className="text-xl font-bold text-text-dark mb-4">
              תנועות ({transactions.length})
            </h2>
            <TransactionTable transactions={transactions} />
          </div>

          {/* Action Buttons */}
          <div className="flex flex-col-reverse md:flex-row gap-4 justify-between">
            <button
              onClick={() => {
                setUploadState({ isUploading: false, isSuccess: false, error: null });
                setTransactions([]);
                setSummary(null);
              }}
              className="btn-secondary"
            >
              ← חזור להעלאה מחדש
              <span className="text-sm mr-2">(Upload Another)</span>
            </button>
            <button
              onClick={onNext}
              className="btn-primary"
            >
              הבא: העלאת מסמכים →
              <span className="text-sm mr-2">(Next: Upload Documents)</span>
            </button>
          </div>
        </>
      )}
    </div>
  );
}


