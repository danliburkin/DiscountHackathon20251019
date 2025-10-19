import type { Document } from '../services/api';

interface DocumentCardProps {
  document: Document;
  onEdit?: (documentId: string) => void;
  onDelete?: (documentId: string) => void;
}

export function DocumentCard({ document, onEdit, onDelete }: DocumentCardProps) {
  const formatAmount = (amount: number | undefined): string => {
    if (!amount) return '-';
    return new Intl.NumberFormat('he-IL', {
      minimumFractionDigits: 2,
      maximumFractionDigits: 2,
    }).format(amount);
  };

  const getStatusIcon = (status: string): string => {
    switch (status) {
      case 'completed':
        return '✓';
      case 'processing':
        return '⏳';
      case 'failed':
        return '⚠';
      default:
        return '📄';
    }
  };

  const getStatusColor = (status: string): string => {
    switch (status) {
      case 'completed':
        return 'text-success';
      case 'processing':
        return 'text-info';
      case 'failed':
        return 'text-error';
      default:
        return 'text-text-medium';
    }
  };

  const getStatusText = (status: string): string => {
    switch (status) {
      case 'completed':
        return 'הושלם';
      case 'processing':
        return 'מעבד...';
      case 'failed':
        return 'שגיאה';
      case 'pending':
        return 'ממתין';
      default:
        return status;
    }
  };

  const getConfidenceColor = (confidence: number | undefined): string => {
    if (!confidence) return 'bg-border-gray';
    if (confidence >= 80) return 'bg-success';
    if (confidence >= 50) return 'bg-warning';
    return 'bg-error';
  };

  const getConfidenceWidth = (confidence: number | undefined): string => {
    if (!confidence) return '0%';
    return `${confidence}%`;
  };

  return (
    <div className="card">
      {/* Header */}
      <div className="flex items-start justify-between mb-4">
        <div className="flex items-start gap-3 flex-1">
          <div className="text-4xl">{getStatusIcon(document.status)}</div>
          <div className="flex-1">
            <h3 className="font-medium text-text-dark truncate">{document.filename}</h3>
            <p className={`text-sm ${getStatusColor(document.status)}`}>
              סטטוס: {getStatusText(document.status)}
            </p>
          </div>
        </div>
        {document.file_url && (
          <a
            href={document.file_url}
            target="_blank"
            rel="noopener noreferrer"
            className="text-primary hover:text-primary-hover text-sm"
          >
            👁 צפה
          </a>
        )}
      </div>

      {/* Extracted Data */}
      {document.status === 'completed' && (
        <div className="space-y-3">
          {/* Vendor */}
          {document.vendor && (
            <div>
              <p className="text-xs text-text-light mb-1">ספק (Vendor)</p>
              <p className="font-medium text-text-dark">{document.vendor}</p>
            </div>
          )}

          {/* Amount */}
          {document.amount && (
            <div>
              <p className="text-xs text-text-light mb-1">סכום (Amount)</p>
              <p className="text-lg font-bold text-text-dark">
                ₪{formatAmount(document.amount)}
              </p>
            </div>
          )}

          {/* Date */}
          {document.date && (
            <div>
              <p className="text-xs text-text-light mb-1">תאריך (Date)</p>
              <p className="font-medium text-text-dark">{document.date}</p>
            </div>
          )}

          {/* Description */}
          {document.description && (
            <div>
              <p className="text-xs text-text-light mb-1">תיאור (Description)</p>
              <p className="text-sm text-text-medium">{document.description}</p>
            </div>
          )}

          {/* Confidence Score */}
          {document.confidence !== undefined && document.confidence !== null && (
            <div>
              <p className="text-xs text-text-light mb-1">
                ביטחון (Confidence): {document.confidence}%
              </p>
              <div className="w-full bg-border-gray rounded-full h-2">
                <div
                  className={`h-2 rounded-full transition-all ${getConfidenceColor(document.confidence)}`}
                  style={{ width: getConfidenceWidth(document.confidence) }}
                ></div>
              </div>
            </div>
          )}

          {/* OCR Text Preview */}
          {document.ocr_text && (
            <details className="text-sm">
              <summary className="cursor-pointer text-primary hover:text-primary-hover">
                הצג טקסט OCR
              </summary>
              <div className="mt-2 p-3 bg-bg-light rounded text-text-dark max-h-40 overflow-y-auto">
                <pre className="whitespace-pre-wrap text-xs">{document.ocr_text}</pre>
              </div>
            </details>
          )}

          {/* Action Buttons */}
          <div className="flex gap-2 mt-4">
            {onEdit && (
              <button
                onClick={() => onEdit(document.document_id)}
                className="text-sm px-4 py-2 bg-bg-light hover:bg-border-gray rounded transition-colors"
              >
                ערוך (Edit)
              </button>
            )}
            {onDelete && (
              <button
                onClick={() => onDelete(document.document_id)}
                className="text-sm px-4 py-2 text-error hover:bg-red-50 rounded transition-colors"
              >
                מחק (Delete)
              </button>
            )}
          </div>
        </div>
      )}

      {/* Processing State */}
      {document.status === 'processing' && (
        <div className="text-center py-4">
          <div className="spinner mx-auto mb-2"></div>
          <p className="text-sm text-text-medium">מעבד את המסמך...</p>
          <p className="text-xs text-text-light">(Processing document...)</p>
        </div>
      )}

      {/* Error State */}
      {document.status === 'failed' && document.error_message && (
        <div className="alert alert-error">
          <p className="text-sm font-medium">שגיאה בעיבוד המסמך</p>
          <p className="text-xs">{document.error_message}</p>
        </div>
      )}
    </div>
  );
}





