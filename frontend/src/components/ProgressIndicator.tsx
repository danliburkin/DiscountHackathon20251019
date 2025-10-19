interface ProgressIndicatorProps {
  currentStep: number; // 1, 2, or 3
}

export function ProgressIndicator({ currentStep }: ProgressIndicatorProps) {
  const steps = [
    { number: 1, label: 'העלאת תנועות', labelEn: 'Upload Transactions' },
    { number: 2, label: 'העלאת מסמכים', labelEn: 'Upload Documents' },
    { number: 3, label: 'התאמות', labelEn: 'Matching' },
  ];

  const getStepStatus = (stepNumber: number): 'completed' | 'active' | 'pending' => {
    if (stepNumber < currentStep) return 'completed';
    if (stepNumber === currentStep) return 'active';
    return 'pending';
  };

  return (
    <div className="bg-white border-b border-border-gray py-6">
      <div className="max-w-4xl mx-auto px-4">
        {/* Desktop View */}
        <div className="hidden md:flex items-center justify-center">
          {steps.map((step, index) => (
            <div key={step.number} className="flex items-center">
              <div className="progress-step">
                <div className={`progress-circle ${getStepStatus(step.number)}`}>
                  {getStepStatus(step.number) === 'completed' ? '✓' : step.number}
                </div>
                <div className="mr-3 text-right">
                  <div className={`text-sm font-medium ${
                    getStepStatus(step.number) === 'pending' ? 'text-text-light' : 'text-text-dark'
                  }`}>
                    {step.label}
                  </div>
                  <div className="text-xs text-text-light">
                    {step.labelEn}
                  </div>
                </div>
              </div>
              {index < steps.length - 1 && (
                <div className={`progress-line ${
                  getStepStatus(step.number) === 'completed' ? 'completed' : 'pending'
                }`} />
              )}
            </div>
          ))}
        </div>

        {/* Mobile View */}
        <div className="flex md:hidden items-center justify-center space-x-reverse space-x-4">
          {steps.map((step, index) => (
            <div key={step.number} className="flex items-center">
              <div className={`progress-circle ${getStepStatus(step.number)}`}>
                {step.number}
              </div>
              {index < steps.length - 1 && (
                <div className={`progress-line ${
                  getStepStatus(step.number) === 'completed' ? 'completed' : 'pending'
                }`} style={{ width: '2rem' }} />
              )}
            </div>
          ))}
        </div>
        <div className="md:hidden text-center mt-3">
          <div className="text-sm font-medium text-text-dark">
            {steps[currentStep - 1].label}
          </div>
          <div className="text-xs text-text-light">
            {steps[currentStep - 1].labelEn}
          </div>
        </div>
      </div>
    </div>
  );
}


