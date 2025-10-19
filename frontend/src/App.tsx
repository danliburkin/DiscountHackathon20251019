import { useState, useEffect } from 'react';
import { ProgressIndicator } from './components/ProgressIndicator';
import { Step1_TransactionUpload } from './components/Step1_TransactionUpload';
import { Step2_DocumentUpload } from './components/Step2_DocumentUpload';
import { Step3_Matching } from './components/Step3_Matching';
import { Step4_Insights } from './components/Step4_Insights';
import { createSession, healthCheck } from './services/api';

function App() {
  const [currentStep, setCurrentStep] = useState(1);
  const [sessionId, setSessionId] = useState<string | null>(null);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [backendStatus, setBackendStatus] = useState<'checking' | 'online' | 'offline'>('checking');

  useEffect(() => {
    const initializeApp = async () => {
      try {
        // Check backend health
        await healthCheck();
        setBackendStatus('online');

        // Create session
        const session = await createSession();
        setSessionId(session.session_id);
        setIsLoading(false);
      } catch (error) {
        console.error('Initialization error:', error);
        setBackendStatus('offline');
        setError(
          error instanceof Error 
            ? error.message 
            : 'לא ניתן להתחבר לשרת. אנא ודא שהשרת פועל על http://localhost:8000'
        );
        setIsLoading(false);
      }
    };

    initializeApp();
  }, []);

  const handleNextStep = () => {
    setCurrentStep((prev) => Math.min(prev + 1, 4));
  };

  const handlePrevStep = () => {
    setCurrentStep((prev) => Math.max(prev - 1, 1));
  };

  if (isLoading) {
    return (
      <div className="min-h-screen bg-bg-light flex items-center justify-center">
        <div className="text-center">
          <div className="spinner mx-auto mb-4"></div>
          <p className="text-lg text-text-dark font-medium">טוען את המערכת...</p>
          <p className="text-sm text-text-medium">(Loading system...)</p>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="min-h-screen bg-bg-light flex items-center justify-center">
        <div className="max-w-md mx-auto px-4">
          <div className="card text-center">
            <div className="text-6xl mb-4">⚠️</div>
            <h2 className="text-2xl font-bold text-error mb-4">שגיאת חיבור</h2>
            <p className="text-text-dark mb-4">{error}</p>
            
            {backendStatus === 'offline' && (
              <div className="bg-bg-light rounded-lg p-4 text-right mb-4">
                <p className="font-medium text-text-dark mb-2">כיצד לתקן:</p>
                <ol className="text-sm text-text-medium space-y-1 list-decimal list-inside">
                  <li>פתח טרמינל בתיקיית backend/</li>
                  <li>הרץ: <code className="bg-white px-2 py-1 rounded">uvicorn main:app --reload</code></li>
                  <li>וודא שהשרת רץ על http://localhost:8000</li>
                  <li>רענן את הדף</li>
                </ol>
              </div>
            )}
            
            <button
              onClick={() => window.location.reload()}
              className="btn-primary w-full"
            >
              נסה שוב
            </button>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-bg-light">
      {/* Header */}
      <header className="bg-white border-b border-border-gray">
        <div className="max-w-7xl mx-auto px-4 py-4 flex items-center justify-between">
          <div className="flex items-center space-x-reverse space-x-4">
            <div className="w-10 h-10 bg-primary rounded-lg flex items-center justify-center">
              <span className="text-white text-xl font-bold">ד</span>
            </div>
            <div>
              <h1 className="text-xl font-bold text-text-dark">התאמת דיסקונט לעסקים קטנים</h1>
              <p className="text-xs text-text-medium">התאמת תנועות בנק</p>
            </div>
          </div>
          
          <div className="flex items-center space-x-reverse space-x-3">
            <div className={`w-3 h-3 rounded-full ${
              backendStatus === 'online' ? 'bg-success' : 'bg-error'
            }`} title={backendStatus === 'online' ? 'מחובר לשרת' : 'לא מחובר'}></div>
          </div>
        </div>
      </header>

      {/* Progress Indicator */}
      <ProgressIndicator currentStep={currentStep} />

      {/* Main Content */}
      <main>
        {currentStep === 1 && sessionId && (
          <Step1_TransactionUpload sessionId={sessionId} onNext={handleNextStep} />
        )}
        
        {currentStep === 2 && sessionId && (
          <Step2_DocumentUpload 
            sessionId={sessionId} 
            onNext={handleNextStep}
            onBack={handlePrevStep}
          />
        )}

        {currentStep === 3 && sessionId && (
          <Step3_Matching 
            sessionId={sessionId} 
            onBack={handlePrevStep}
            onNext={handleNextStep}
            onExport={() => {
              alert('ייצוא לדוח PDF יבוא בקרוב!\nExport to PDF coming soon!');
            }}
          />
        )}

        {currentStep === 4 && sessionId && (
          <Step4_Insights 
            sessionId={sessionId} 
            onBack={handlePrevStep}
          />
        )}
      </main>

      {/* Footer */}
      <footer className="bg-white border-t border-border-gray mt-12">
        <div className="max-w-7xl mx-auto px-4 py-6">
          <div className="flex flex-col md:flex-row justify-between items-center gap-4">
            <p className="text-sm text-text-medium">
              © 19/10/2025 התאמת דיסקונט לעסקים קטנים | Hackathon Project
            </p>
            <div className="flex gap-4 text-sm text-text-medium">
              <a href="#" className="hover:text-primary">מדיניות פרטיות</a>
              <a href="#" className="hover:text-primary">תנאי שימוש</a>
              <a href="#" className="hover:text-primary">עזרה</a>
            </div>
          </div>
        </div>
      </footer>
    </div>
  );
}

export default App;

