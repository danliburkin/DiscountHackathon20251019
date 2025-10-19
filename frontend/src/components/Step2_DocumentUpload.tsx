import { useState, useEffect, useCallback } from 'react';
import { useDropzone } from 'react-dropzone';
import { DocumentList } from './DocumentList';
import { uploadDocuments, getDocuments, type Document } from '../services/api';

interface Step2Props {
  sessionId: string;
  onNext: () => void;
  onBack: () => void;
}

export function Step2_DocumentUpload({ sessionId, onNext, onBack }: Step2Props) {
  const [documents, setDocuments] = useState<Document[]>([]);
  const [isUploading, setIsUploading] = useState(false);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [uploadSuccess, setUploadSuccess] = useState<string | null>(null);

  // Load existing documents
  const loadDocuments = useCallback(async () => {
    try {
      setIsLoading(true);
      const response = await getDocuments(sessionId);
      setDocuments(response.documents);
    } catch (err) {
      console.error('Error loading documents:', err);
    } finally {
      setIsLoading(false);
    }
  }, [sessionId]);

  useEffect(() => {
    loadDocuments();
  }, [loadDocuments]);

  const onDrop = useCallback(async (acceptedFiles: File[]) => {
    if (acceptedFiles.length === 0) return;

    setIsUploading(true);
    setError(null);
    setUploadSuccess(null);

    try {
      const response = await uploadDocuments(sessionId, acceptedFiles);
      
      setUploadSuccess(
        `✓ ${response.files_queued} קבצים הועלו בהצלחה - מתחיל עיבוד...`
      );
      
      // Refresh documents list
      await loadDocuments();
      
    } catch (err) {
      const errorMessage = err instanceof Error ? err.message : 'שגיאה בהעלאת הקבצים';
      setError(errorMessage);
    } finally {
      setIsUploading(false);
    }
  }, [sessionId, loadDocuments]);

  const { getRootProps, getInputProps, isDragActive, fileRejections } = useDropzone({
    onDrop,
    accept: {
      'image/jpeg': ['.jpg', '.jpeg'],
      'image/png': ['.png'],
      'image/gif': ['.gif'],
      'application/pdf': ['.pdf']
    },
    maxSize: 50 * 1024 * 1024, // 50MB
    multiple: true,
    disabled: isUploading
  });

  const completedDocs = documents.filter(d => d.status === 'completed').length;
  const processingDocs = documents.filter(d => d.status === 'processing').length;

  return (
    <div className="max-w-6xl mx-auto px-4 py-8">
      {/* Header */}
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-text-dark mb-2">
          העלאת מסמכים (קבלות, חשבוניות)
        </h1>
        <p className="text-text-medium">
          Upload Documents (Receipts, Invoices)
        </p>
      </div>

      {/* Upload Area */}
      <div className="card mb-6">
        <div
          {...getRootProps()}
          className={`file-upload-area ${isDragActive ? 'drag-active' : ''} ${
            isUploading ? 'opacity-50 cursor-not-allowed' : ''
          }`}
        >
          <input {...getInputProps()} />
          
          <div className="space-y-4">
            {isDragActive ? (
              <>
                <div className="text-6xl">📥</div>
                <p className="text-lg text-primary font-medium">
                  שחרר את הקבצים כאן...
                </p>
              </>
            ) : (
              <>
                <div className="text-6xl">📎</div>
                <p className="text-lg mb-2 font-medium text-text-dark">
                  גרור קבצים לכאן או לחץ לבחירה
                </p>
                <p className="text-sm text-text-medium">
                  (Drag files here or click to select)
                </p>
                <p className="text-sm text-text-light mt-2">
                  אפשר להעלות מספר קבצים בבת אחת
                </p>
                <p className="text-sm text-text-light">
                  פורמטים: PDF, JPG, PNG, GIF
                </p>
                <p className="text-sm text-text-light">
                  גודל מקסימלי לקובץ: 50MB
                </p>
              </>
            )}
          </div>
        </div>

        {isUploading && (
          <div className="mt-6 text-center">
            <div className="spinner mx-auto mb-2"></div>
            <p className="text-text-medium">מעלה קבצים...</p>
            <p className="text-sm text-text-light">(Uploading files...)</p>
          </div>
        )}

        {fileRejections.length > 0 && (
          <div className="alert alert-error mt-4">
            <p className="font-medium">שגיאה בבחירת קבצים:</p>
            {fileRejections[0].errors.map((error) => (
              <p key={error.code} className="text-sm">
                {error.code === 'file-too-large' && 'קובץ גדול מדי (מקסימום 50MB)'}
                {error.code === 'file-invalid-type' && 'סוג קובץ לא נתמך (רק PDF, JPG, PNG, GIF)'}
                {!['file-too-large', 'file-invalid-type'].includes(error.code) && error.message}
              </p>
            ))}
          </div>
        )}
      </div>

      {/* Success Message */}
      {uploadSuccess && (
        <div className="alert alert-success mb-6">
          <p>{uploadSuccess}</p>
        </div>
      )}

      {/* Error Message */}
      {error && (
        <div className="alert alert-error mb-6">
          <p className="font-medium">❌ שגיאה</p>
          <p className="text-sm">{error}</p>
        </div>
      )}

      {/* Summary */}
      {documents.length > 0 && (
        <div className="card mb-6">
          <h2 className="text-xl font-bold text-text-dark mb-4">
            סיכום (Summary)
          </h2>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <div className="bg-bg-light rounded-lg p-4">
              <p className="text-sm text-text-medium mb-1">סך מסמכים</p>
              <p className="text-2xl font-bold text-text-dark">{documents.length}</p>
              <p className="text-xs text-text-light">Total Documents</p>
            </div>
            <div className="bg-bg-light rounded-lg p-4">
              <p className="text-sm text-text-medium mb-1">מעובדים</p>
              <p className="text-2xl font-bold text-success">{completedDocs}</p>
              <p className="text-xs text-text-light">Processed</p>
            </div>
            <div className="bg-bg-light rounded-lg p-4">
              <p className="text-sm text-text-medium mb-1">בעיבוד</p>
              <p className="text-2xl font-bold text-info">{processingDocs}</p>
              <p className="text-xs text-text-light">Processing</p>
            </div>
          </div>
        </div>
      )}

      {/* Documents List */}
      <div className="card mb-6">
        <h2 className="text-xl font-bold text-text-dark mb-4">
          מסמכים ({documents.length})
        </h2>
        <DocumentList
          documents={documents}
          isLoading={isLoading}
          onRefresh={loadDocuments}
        />
      </div>

      {/* Navigation Buttons */}
      <div className="flex flex-col-reverse md:flex-row gap-4 justify-between">
        <button
          onClick={onBack}
          className="btn-secondary"
        >
          ← חזור לתנועות
          <span className="text-sm mr-2">(Back to Transactions)</span>
        </button>
        <button
          onClick={onNext}
          className="btn-primary"
          disabled={documents.length === 0 || processingDocs > 0}
        >
          הבא: התאמות →
          <span className="text-sm mr-2">(Next: Matching)</span>
        </button>
      </div>
    </div>
  );
}





