import { useCallback } from 'react';
import { useDropzone } from 'react-dropzone';

interface FileUploadProps {
  onFileSelect: (file: File) => void;
  isUploading?: boolean;
  accept?: string;
  maxSize?: number;
}

export function FileUpload({ 
  onFileSelect, 
  isUploading = false,
  accept = '.csv,.txt',
  maxSize = 10 * 1024 * 1024 // 10MB
}: FileUploadProps) {
  const onDrop = useCallback((acceptedFiles: File[]) => {
    if (acceptedFiles && acceptedFiles.length > 0) {
      onFileSelect(acceptedFiles[0]);
    }
  }, [onFileSelect]);

  const { getRootProps, getInputProps, isDragActive, fileRejections } = useDropzone({
    onDrop,
    accept: {
      'text/csv': ['.csv'],
      'text/plain': ['.txt']
    },
    maxSize,
    multiple: false,
    disabled: isUploading
  });

  return (
    <div className="space-y-4">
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
                שחרר את הקובץ כאן...
              </p>
            </>
          ) : (
            <>
              <div className="text-6xl">📄</div>
              <p className="text-lg mb-2 font-medium text-text-dark">
                גרור קובץ CSV לכאן או לחץ לבחירה
              </p>
              <p className="text-sm text-text-medium">
                (Drag CSV file here or click to select)
              </p>
              <p className="text-sm text-text-light mt-2">
                פורמטים נתמכים: .csv, .txt
              </p>
              <p className="text-sm text-text-light">
                גודל מקסימלי: 10MB
              </p>
            </>
          )}
        </div>
      </div>

      {fileRejections.length > 0 && (
        <div className="alert alert-error">
          <p className="font-medium">שגיאה בבחירת קובץ:</p>
          {fileRejections[0].errors.map((error) => (
            <p key={error.code} className="text-sm">
              {error.code === 'file-too-large' && 'הקובץ גדול מדי (מקסימום 10MB)'}
              {error.code === 'file-invalid-type' && 'סוג קובץ לא נתמך (רק CSV)'}
              {!['file-too-large', 'file-invalid-type'].includes(error.code) && error.message}
            </p>
          ))}
        </div>
      )}
    </div>
  );
}


