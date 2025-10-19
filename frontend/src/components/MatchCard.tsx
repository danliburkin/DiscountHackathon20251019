import type { Match } from '../services/api';

interface MatchCardProps {
  match: Match;
  onUnmatch?: (matchId: string) => void;
}

export function MatchCard({ match, onUnmatch }: MatchCardProps) {
  const formatAmount = (amount: number): string => {
    return new Intl.NumberFormat('he-IL', {
      minimumFractionDigits: 2,
      maximumFractionDigits: 2,
    }).format(Math.abs(amount));
  };

  const formatDate = (dateString: string): string => {
    const date = new Date(dateString);
    return date.toLocaleDateString('he-IL', {
      day: '2-digit',
      month: '2-digit',
      year: 'numeric'
    });
  };

  const getConfidenceColor = (confidence: number): string => {
    if (confidence === 100) return 'text-success';
    if (confidence >= 90) return 'text-success';
    if (confidence >= 70) return 'text-warning';
    return 'text-text-medium';
  };

  const getConfidenceBadge = (confidence: number): string => {
    if (confidence === 100) return 'התאמה מלאה';
    if (confidence >= 90) return 'התאמה גבוהה';
    if (confidence >= 70) return 'התאמה בינונית';
    return 'התאמה נמוכה';
  };

  const getMatchTypeIcon = (matchType: string): string => {
    if (matchType === 'exact') return '✓✓';
    if (matchType === 'manual') return '👤';
    return '✓';
  };

  const transaction = match.transaction;
  const document = match.document;

  if (!transaction || !document) {
    return null;
  }

  return (
    <div className="card">
      {/* Header */}
      <div className="flex items-center justify-between mb-4">
        <div className="flex items-center gap-2">
          <span className="text-2xl">{getMatchTypeIcon(match.match_type)}</span>
          <div>
            <p className={`font-bold ${getConfidenceColor(match.confidence)}`}>
              {getConfidenceBadge(match.confidence)} - {match.confidence}%
            </p>
            <p className="text-xs text-text-light">
              {match.match_type === 'manual' ? 'התאמה ידנית' : 'התאמה אוטומטית'}
            </p>
          </div>
        </div>
        {onUnmatch && (
          <button
            onClick={() => onUnmatch(match.id)}
            className="text-sm px-3 py-1 text-error hover:bg-red-50 rounded transition-colors"
            title="בטל התאמה"
          >
            ✗ בטל
          </button>
        )}
      </div>

      {/* Match Details */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {/* Transaction Side */}
        <div className="bg-blue-50 rounded-lg p-4">
          <p className="text-xs font-medium text-info mb-2">תנועה בנק (Transaction)</p>
          <div className="space-y-2">
            <div>
              <p className="text-xs text-text-light">תאריך</p>
              <p className="font-medium">{formatDate(transaction.date)}</p>
            </div>
            <div>
              <p className="text-xs text-text-light">תיאור</p>
              <p className="font-medium">{transaction.description}</p>
            </div>
            <div>
              <p className="text-xs text-text-light">סכום</p>
              <p className={`text-lg font-bold ${transaction.amount < 0 ? 'text-error' : 'text-success'}`}>
                {transaction.amount < 0 ? '-' : ''}₪{formatAmount(transaction.amount)}
              </p>
            </div>
            {transaction.balance !== null && transaction.balance !== undefined && (
              <div>
                <p className="text-xs text-text-light">יתרה</p>
                <p className="text-sm">₪{formatAmount(transaction.balance)}</p>
              </div>
            )}
          </div>
        </div>

        {/* Document Side */}
        <div className="bg-green-50 rounded-lg p-4">
          <p className="text-xs font-medium text-success mb-2">מסמך (Document)</p>
          <div className="space-y-2">
            <div>
              <p className="text-xs text-text-light">ספק</p>
              <p className="font-medium">{document.vendor || '-'}</p>
            </div>
            <div>
              <p className="text-xs text-text-light">תאריך</p>
              <p className="font-medium">{document.date || '-'}</p>
            </div>
            <div>
              <p className="text-xs text-text-light">סכום</p>
              <p className="text-lg font-bold text-success">
                ₪{formatAmount(document.amount || 0)}
              </p>
            </div>
            <div>
              <p className="text-xs text-text-light">קובץ</p>
              <p className="text-sm truncate">{document.filename}</p>
            </div>
            {document.file_url && (
              <a
                href={document.file_url}
                target="_blank"
                rel="noopener noreferrer"
                className="text-xs text-primary hover:text-primary-hover"
              >
                👁 צפה במסמך
              </a>
            )}
          </div>
        </div>
      </div>

      {/* Confidence Bar */}
      <div className="mt-4">
        <div className="w-full bg-border-gray rounded-full h-2">
          <div
            className={`h-2 rounded-full transition-all ${
              match.confidence === 100 ? 'bg-success' :
              match.confidence >= 90 ? 'bg-success' :
              match.confidence >= 70 ? 'bg-warning' :
              'bg-text-light'
            }`}
            style={{ width: `${match.confidence}%` }}
          ></div>
        </div>
      </div>
    </div>
  );
}





