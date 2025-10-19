import { useState } from 'react';
import { MatchCard } from './MatchCard';
import { runMatching, unmatch, type MatchingResponse, type Match } from '../services/api';

interface Step3Props {
  sessionId: string;
  onBack: () => void;
  onExport?: () => void;
}

export function Step3_Matching({ sessionId, onBack, onExport }: Step3Props) {
  const [matchingResult, setMatchingResult] = useState<MatchingResponse | null>(null);
  const [isMatching, setIsMatching] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [filter, setFilter] = useState<string>('all');

  const handleRunMatching = async () => {
    setIsMatching(true);
    setError(null);

    try {
      const result = await runMatching(sessionId, {
        tolerance_days: 14,
        amount_tolerance: 0.01,
        use_fuzzy_matching: true
      });
      
      setMatchingResult(result);
    } catch (err) {
      const errorMessage = err instanceof Error ? err.message : 'שגיאה בהרצת ההתאמה';
      setError(errorMessage);
    } finally {
      setIsMatching(false);
    }
  };

  const handleUnmatch = async (matchId: string) => {
    try {
      await unmatch(sessionId, matchId);
      
      // Refresh matching results
      if (matchingResult) {
        const updatedMatches = matchingResult.matches.filter(m => m.id !== matchId);
        setMatchingResult({
          ...matchingResult,
          matches: updatedMatches,
          summary: {
            ...matchingResult.summary,
            matched: updatedMatches.length
          }
        });
      }
    } catch (err) {
      const errorMessage = err instanceof Error ? err.message : 'שגיאה בביטול ההתאמה';
      setError(errorMessage);
    }
  };

  const getFilteredMatches = (): Match[] => {
    if (!matchingResult) return [];
    
    switch (filter) {
      case 'exact':
        return matchingResult.matches.filter(m => m.confidence === 100);
      case 'high':
        return matchingResult.matches.filter(m => m.confidence >= 90 && m.confidence < 100);
      case 'medium':
        return matchingResult.matches.filter(m => m.confidence >= 70 && m.confidence < 90);
      default:
        return matchingResult.matches;
    }
  };

  const filteredMatches = getFilteredMatches();

  return (
    <div className="max-w-6xl mx-auto px-4 py-8">
      {/* Header */}
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-text-dark mb-2">
          התאמות אוטומטיות
        </h1>
        <p className="text-text-medium">
          Automatic Matching - AI-Powered Transaction-Document Matching
        </p>
      </div>

      {/* Run Matching Button */}
      {!matchingResult && (
        <div className="card mb-6 text-center">
          <div className="text-6xl mb-4">🤖</div>
          <h2 className="text-2xl font-bold text-text-dark mb-2">
            התאמה אוטומטית עם AI
          </h2>
          <p className="text-text-medium mb-6">
            המערכת תתאים אוטומטית בין תנועות בנק למסמכים לפי סכום, תאריך ותיאור
          </p>
          <button
            onClick={handleRunMatching}
            disabled={isMatching}
            className="btn-primary"
          >
            {isMatching ? (
              <>
                <span className="spinner inline-block mr-2"></span>
                מריץ התאמה...
              </>
            ) : (
              <>
                🔍 הרץ התאמה אוטומטית
                <span className="text-sm mr-2">(Run Automatic Matching)</span>
              </>
            )}
          </button>
        </div>
      )}

      {/* Error Message */}
      {error && (
        <div className="alert alert-error mb-6">
          <p className="font-medium">❌ שגיאה</p>
          <p className="text-sm">{error}</p>
        </div>
      )}

      {/* Matching Results */}
      {matchingResult && (
        <>
          {/* Summary Cards */}
          <div className="card mb-6">
            <h2 className="text-xl font-bold text-text-dark mb-4">
              סיכום התאמות (Matching Summary)
            </h2>
            <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
              <div className="bg-bg-light rounded-lg p-4 text-center">
                <p className="text-sm text-text-medium mb-1">סך תנועות</p>
                <p className="text-2xl font-bold text-text-dark">
                  {matchingResult.summary.total_transactions}
                </p>
                <p className="text-xs text-text-light">Total</p>
              </div>
              <div className="bg-green-50 rounded-lg p-4 text-center">
                <p className="text-sm text-text-medium mb-1">הותאמו</p>
                <p className="text-2xl font-bold text-success">
                  {matchingResult.summary.matched}
                </p>
                <p className="text-xs text-text-light">
                  {matchingResult.summary.match_percentage}% matched
                </p>
              </div>
              <div className="bg-orange-50 rounded-lg p-4 text-center">
                <p className="text-sm text-text-medium mb-1">לא הותאמו</p>
                <p className="text-2xl font-bold text-warning">
                  {matchingResult.summary.unmatched}
                </p>
                <p className="text-xs text-text-light">Unmatched</p>
              </div>
              <div className="bg-red-50 rounded-lg p-4 text-center">
                <p className="text-sm text-text-medium mb-1">מסמכים ללא התאמה</p>
                <p className="text-2xl font-bold text-error">
                  {matchingResult.summary.orphaned_documents}
                </p>
                <p className="text-xs text-text-light">Orphaned</p>
              </div>
            </div>

            {/* Confidence Breakdown */}
            <div className="mt-4 pt-4 border-t border-border-gray">
              <p className="text-sm text-text-medium mb-2">פירוט לפי רמת ביטחון:</p>
              <div className="flex gap-4 text-sm">
                <span className="text-success">
                  ✓✓ מלאה: {matchingResult.summary.exact_matches}
                </span>
                <span className="text-success">
                  ✓ גבוהה: {matchingResult.summary.high_confidence_matches}
                </span>
                <span className="text-warning">
                  ≈ בינונית: {matchingResult.summary.medium_confidence_matches}
                </span>
              </div>
            </div>

            {/* Re-run Button */}
            <div className="mt-4">
              <button
                onClick={handleRunMatching}
                disabled={isMatching}
                className="btn-secondary text-sm"
              >
                🔄 הרץ שוב
              </button>
            </div>
          </div>

          {/* Filter Tabs */}
          {matchingResult.matches.length > 0 && (
            <>
              <div className="flex gap-2 mb-6 overflow-x-auto">
                <button
                  onClick={() => setFilter('all')}
                  className={`px-4 py-2 rounded-full whitespace-nowrap transition-colors ${
                    filter === 'all'
                      ? 'bg-primary text-white'
                      : 'bg-bg-light text-text-dark hover:bg-border-gray'
                  }`}
                >
                  הכל ({matchingResult.matches.length})
                </button>
                <button
                  onClick={() => setFilter('exact')}
                  className={`px-4 py-2 rounded-full whitespace-nowrap transition-colors ${
                    filter === 'exact'
                      ? 'bg-success text-white'
                      : 'bg-bg-light text-text-dark hover:bg-border-gray'
                  }`}
                >
                  מלאה ({matchingResult.summary.exact_matches})
                </button>
                <button
                  onClick={() => setFilter('high')}
                  className={`px-4 py-2 rounded-full whitespace-nowrap transition-colors ${
                    filter === 'high'
                      ? 'bg-success text-white'
                      : 'bg-bg-light text-text-dark hover:bg-border-gray'
                  }`}
                >
                  גבוהה ({matchingResult.summary.high_confidence_matches})
                </button>
                <button
                  onClick={() => setFilter('medium')}
                  className={`px-4 py-2 rounded-full whitespace-nowrap transition-colors ${
                    filter === 'medium'
                      ? 'bg-warning text-white'
                      : 'bg-bg-light text-text-dark hover:bg-border-gray'
                  }`}
                >
                  בינונית ({matchingResult.summary.medium_confidence_matches})
                </button>
              </div>

              {/* Matches List */}
              <div className="space-y-4 mb-6">
                {filteredMatches.map((match) => (
                  <MatchCard
                    key={match.id}
                    match={match}
                    onUnmatch={handleUnmatch}
                  />
                ))}
              </div>
            </>
          )}

          {/* Empty State */}
          {matchingResult.matches.length === 0 && (
            <div className="card text-center py-12">
              <div className="text-6xl mb-4">🔍</div>
              <p className="text-lg text-text-dark mb-2">לא נמצאו התאמות</p>
              <p className="text-sm text-text-medium">
                המערכת לא מצאה התאמות אוטומטיות בין התנועות למסמכים
              </p>
            </div>
          )}

          {/* Unmatched Items */}
          {(matchingResult.unmatched_transactions.length > 0 || matchingResult.orphaned_documents.length > 0) && (
            <div className="card mb-6">
              <h3 className="text-lg font-bold text-text-dark mb-4">
                פריטים לא מותאמים (Unmatched Items)
              </h3>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                {/* Unmatched Transactions */}
                {matchingResult.unmatched_transactions.length > 0 && (
                  <div>
                    <p className="text-sm font-medium text-warning mb-2">
                      תנועות ללא התאמה ({matchingResult.unmatched_transactions.length})
                    </p>
                    <div className="bg-orange-50 rounded p-3 max-h-60 overflow-y-auto">
                      {matchingResult.unmatched_transactions.map((trans: any) => (
                        <div key={trans.id} className="text-sm mb-2 pb-2 border-b border-orange-200 last:border-0">
                          <p className="font-medium">{trans.description}</p>
                          <p className="text-xs text-text-medium">
                            {new Date(trans.date).toLocaleDateString('he-IL')} - ₪{Math.abs(trans.amount).toFixed(2)}
                          </p>
                        </div>
                      ))}
                    </div>
                  </div>
                )}

                {/* Orphaned Documents */}
                {matchingResult.orphaned_documents.length > 0 && (
                  <div>
                    <p className="text-sm font-medium text-error mb-2">
                      מסמכים ללא התאמה ({matchingResult.orphaned_documents.length})
                    </p>
                    <div className="bg-red-50 rounded p-3 max-h-60 overflow-y-auto">
                      {matchingResult.orphaned_documents.map((doc) => (
                        <div key={doc.document_id} className="text-sm mb-2 pb-2 border-b border-red-200 last:border-0">
                          <p className="font-medium">{doc.vendor || doc.filename}</p>
                          <p className="text-xs text-text-medium">
                            {doc.date} - ₪{doc.amount?.toFixed(2)}
                          </p>
                        </div>
                      ))}
                    </div>
                  </div>
                )}
              </div>
            </div>
          )}
        </>
      )}

      {/* Navigation */}
      <div className="flex flex-col-reverse md:flex-row gap-4 justify-between">
        <button
          onClick={onBack}
          className="btn-secondary"
        >
          ← חזור למסמכים
          <span className="text-sm mr-2">(Back to Documents)</span>
        </button>
        {matchingResult && matchingResult.matches.length > 0 && (
          <button
            onClick={onExport}
            className="btn-primary"
          >
            📊 ייצא דוח →
            <span className="text-sm mr-2">(Export Report)</span>
          </button>
        )}
      </div>
    </div>
  );
}





