import { useState } from 'react';
import { generateInsights, downloadInsightsReport, type InsightsResponse } from '../services/api';

interface Step4Props {
  sessionId: string;
  onBack: () => void;
}

export function Step4_Insights({ sessionId, onBack }: Step4Props) {
  const [insights, setInsights] = useState<InsightsResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleGenerateInsights = async () => {
    setLoading(true);
    setError(null);
    
    try {
      const data = await generateInsights(sessionId);
      setInsights(data);
    } catch (err) {
      const errorMessage = err instanceof Error ? err.message : 'שגיאה ביצירת תובנות';
      setError(errorMessage);
      console.error('Error:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleDownloadReport = async () => {
    try {
      await downloadInsightsReport(sessionId);
    } catch (err) {
      const errorMessage = err instanceof Error ? err.message : 'שגיאה בהורדת הדוח';
      alert(errorMessage);
    }
  };

  const getPriorityColor = (priority: string): string => {
    const colors: { [key: string]: string } = {
      high: '#d32f2f',
      medium: '#f57c00',
      low: '#388e3c'
    };
    return colors[priority] || '#666';
  };

  const getRiskColor = (rating: string): string => {
    const colors: { [key: string]: string } = {
      low: '#388e3c',
      medium: '#f57c00',
      high: '#d32f2f'
    };
    return colors[rating] || '#666';
  };

  return (
    <div className="max-w-6xl mx-auto px-4 py-8">
      {/* Header */}
      <div className="mb-8 flex justify-between items-center">
        <div>
          <h1 className="text-3xl font-bold text-text-dark mb-2">
            תובנות בנקאיות והמלצות
          </h1>
          <p className="text-text-medium">
            ניתוח AI למוצרים בנקאיים מותאמים אישית
          </p>
        </div>
        
        {!insights && (
          <button 
            onClick={handleGenerateInsights} 
            disabled={loading}
            className="btn-primary"
          >
            {loading ? (
              <>
                <span className="spinner inline-block ml-2"></span>
                מייצר תובנות...
              </>
            ) : (
              '🔍 צור תובנות AI'
            )}
          </button>
        )}
      </div>

      {/* Error Message */}
      {error && (
        <div className="alert alert-error mb-6">
          <p className="font-medium">❌ שגיאה</p>
          <p className="text-sm">{error}</p>
        </div>
      )}

      {/* Insights Content */}
      {insights && (
        <div className="space-y-6">
          {/* Executive Summary */}
          <div className="card">
            <h2 className="text-xl font-bold text-text-dark mb-4">
              סיכום מנהלים
            </h2>
            <div className="space-y-4 text-text-dark leading-relaxed">
              {insights.executive_summary.split('\n\n').map((para, idx) => (
                <p key={idx}>{para}</p>
              ))}
            </div>
          </div>

          {/* Financial Metrics */}
          <div className="card">
            <h2 className="text-xl font-bold text-text-dark mb-4">
              מדדים פיננסיים מרכזיים
            </h2>
            <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
              <div className="bg-gradient-to-br from-blue-50 to-blue-100 rounded-lg p-4 text-center">
                <p className="text-xs text-text-medium mb-2">הכנסה חודשית ממוצעת</p>
                <p className="text-2xl font-bold text-blue-900">
                  ₪{insights.cash_flow_analysis.average_monthly_revenue.toLocaleString('he-IL')}
                </p>
              </div>
              
              <div className="bg-gradient-to-br from-green-50 to-green-100 rounded-lg p-4 text-center">
                <p className="text-xs text-text-medium mb-2">שיעור צמיחה</p>
                <p className="text-2xl font-bold text-green-900">
                  {insights.financial_ratios.growth_rate.toFixed(1)}%
                </p>
              </div>
              
              <div className="bg-gradient-to-br from-purple-50 to-purple-100 rounded-lg p-4 text-center">
                <p className="text-xs text-text-medium mb-2">יחס הון חוזר</p>
                <p className="text-2xl font-bold text-purple-900">
                  {insights.financial_ratios.working_capital_ratio.toFixed(2)}
                </p>
              </div>
              
              <div className="bg-gradient-to-br from-gray-50 to-gray-100 rounded-lg p-4 text-center">
                <p className="text-xs text-text-medium mb-2">דירוג סיכון</p>
                <p 
                  className="text-2xl font-bold uppercase"
                  style={{ color: getRiskColor(insights.risk_assessment.risk_rating) }}
                >
                  {insights.risk_assessment.risk_rating}
                </p>
              </div>
            </div>
          </div>

          {/* Cash Flow Gaps */}
          {insights.cash_flow_analysis.cash_flow_gaps.length > 0 && (
            <div className="card">
              <h2 className="text-xl font-bold text-text-dark mb-4">
                פערי תזרים מזומנים
              </h2>
              <div className="space-y-3">
                {insights.cash_flow_analysis.cash_flow_gaps.map((gap, idx) => (
                  <div key={idx} className="flex justify-between items-center p-4 bg-orange-50 rounded-lg border-r-4 border-orange-500">
                    <span className="font-semibold text-text-dark">{gap.month}</span>
                    <span className="text-lg font-bold text-error">
                      ₪{gap.gap_amount.toLocaleString('he-IL')}
                    </span>
                    <span className={`px-3 py-1 rounded-full text-xs font-bold uppercase ${
                      gap.severity === 'high' 
                        ? 'bg-red-200 text-red-900' 
                        : 'bg-orange-200 text-orange-900'
                    }`}>
                      {gap.severity}
                    </span>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* Recommendations */}
          <div className="card">
            <h2 className="text-xl font-bold text-text-dark mb-4">
              מוצרים בנקאיים מומלצים
            </h2>
            <div className="space-y-6">
              {insights.recommendations.map((rec, index) => (
                <div key={index} className="border-2 border-border-gray rounded-xl p-6 hover:shadow-lg transition-shadow">
                  <div className="flex justify-between items-start mb-4">
                    <div>
                      <h3 className="text-lg font-bold text-text-dark">
                        {rec.product.name_en}
                      </h3>
                      <p className="text-sm text-text-medium">{rec.product.name_he}</p>
                    </div>
                    <span 
                      className="px-4 py-2 rounded-full text-white text-xs font-bold uppercase"
                      style={{ backgroundColor: getPriorityColor(rec.priority) }}
                    >
                      {rec.priority} PRIORITY
                    </span>
                  </div>
                  
                  <p className="text-text-medium italic mb-4 pb-4 border-b border-border-gray">
                    {rec.product.description_en}
                  </p>
                  
                  <div className="space-y-3">
                    <div>
                      <p className="text-sm font-semibold text-primary mb-1">הנמקה:</p>
                      <p className="text-text-dark">{rec.reasoning}</p>
                    </div>
                    
                    <div>
                      <p className="text-sm font-semibold text-primary mb-1">סכום מומלץ:</p>
                      <p className="text-2xl font-bold text-success">
                        ₪{rec.recommended_amount.toLocaleString('he-IL')}
                      </p>
                    </div>
                    
                    <div>
                      <p className="text-sm font-semibold text-primary mb-1">תועלת צפויה:</p>
                      <p className="text-text-dark">{rec.expected_benefit}</p>
                    </div>
                    
                    <div className="bg-bg-light p-3 rounded-lg">
                      <p className="text-xs font-semibold text-text-medium mb-1">הערות רגולטוריות:</p>
                      <p className="text-xs text-text-dark">{rec.regulatory_notes}</p>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* Risk Assessment */}
          <div className="card">
            <h2 className="text-xl font-bold text-text-dark mb-4">
              הערכת סיכון אשראי
            </h2>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              {/* Strengths */}
              {insights.risk_assessment.key_strengths && (
                <div>
                  <h3 className="text-base font-semibold text-success mb-3">נקודות חוזק:</h3>
                  <ul className="space-y-2">
                    {insights.risk_assessment.key_strengths.map((strength, idx) => (
                      <li key={idx} className="flex items-start">
                        <span className="text-success mr-2">✓</span>
                        <span className="text-text-dark">{strength}</span>
                      </li>
                    ))}
                  </ul>
                </div>
              )}
              
              {/* Concerns */}
              {insights.risk_assessment.key_concerns && (
                <div>
                  <h3 className="text-base font-semibold text-warning mb-3">תחומים הדורשים תשומת לב:</h3>
                  <ul className="space-y-2">
                    {insights.risk_assessment.key_concerns.map((concern, idx) => (
                      <li key={idx} className="flex items-start">
                        <span className="text-warning mr-2">⚠</span>
                        <span className="text-text-dark">{concern}</span>
                      </li>
                    ))}
                  </ul>
                </div>
              )}
            </div>
            
            {/* Credit Details */}
            <div className="mt-6 bg-gradient-to-r from-blue-50 to-purple-50 p-4 rounded-lg">
              <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                <div>
                  <p className="text-xs text-text-medium mb-1">מסגרת אשראי מומלצת</p>
                  <p className="text-lg font-bold text-text-dark">
                    ₪{insights.risk_assessment.recommended_credit_limit?.toLocaleString('he-IL') || 'N/A'}
                  </p>
                </div>
                <div>
                  <p className="text-xs text-text-medium mb-1">דרישת בטחונות</p>
                  <p className="text-lg font-bold text-text-dark capitalize">
                    {insights.risk_assessment.collateral_recommendation || 'N/A'}
                  </p>
                </div>
                <div>
                  <p className="text-xs text-text-medium mb-1">תדירות ניטור</p>
                  <p className="text-lg font-bold text-text-dark capitalize">
                    {insights.risk_assessment.monitoring_frequency || 'N/A'}
                  </p>
                </div>
              </div>
            </div>
          </div>

          {/* Download Report Button */}
          <div className="flex justify-center py-6">
            <button onClick={handleDownloadReport} className="btn-primary text-lg px-8 py-4">
              📄 הורד דוח מלא (PDF)
            </button>
          </div>
        </div>
      )}

      {/* Navigation */}
      <div className="flex justify-between mt-8">
        <button
          onClick={onBack}
          className="btn-secondary"
        >
          ← חזור להתאמות
        </button>
      </div>
    </div>
  );
}

