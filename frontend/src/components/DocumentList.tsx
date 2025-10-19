import { useState, useEffect } from 'react';
import type { Document } from '../services/api';
import { DocumentCard } from './DocumentCard';

interface DocumentListProps {
  documents: Document[];
  isLoading?: boolean;
  onEdit?: (documentId: string) => void;
  onDelete?: (documentId: string) => void;
  onRefresh?: () => void;
}

export function DocumentList({ 
  documents, 
  isLoading = false,
  onEdit,
  onDelete,
  onRefresh
}: DocumentListProps) {
  const [filter, setFilter] = useState<string>('all');

  const getFilteredDocuments = (): Document[] => {
    switch (filter) {
      case 'completed':
        return documents.filter(doc => doc.status === 'completed');
      case 'processing':
        return documents.filter(doc => doc.status === 'processing');
      case 'failed':
        return documents.filter(doc => doc.status === 'failed');
      default:
        return documents;
    }
  };

  const filteredDocuments = getFilteredDocuments();

  const getCounts = () => {
    return {
      all: documents.length,
      completed: documents.filter(d => d.status === 'completed').length,
      processing: documents.filter(d => d.status === 'processing').length,
      failed: documents.filter(d => d.status === 'failed').length,
    };
  };

  const counts = getCounts();

  // Auto-refresh if there are processing documents
  useEffect(() => {
    if (counts.processing > 0 && onRefresh) {
      const interval = setInterval(() => {
        onRefresh();
      }, 3000); // Refresh every 3 seconds

      return () => clearInterval(interval);
    }
  }, [counts.processing, onRefresh]);

  if (isLoading) {
    return (
      <div className="text-center py-12">
        <div className="spinner mx-auto mb-4"></div>
        <p className="text-text-medium">טוען מסמכים...</p>
        <p className="text-sm text-text-light">(Loading documents...)</p>
      </div>
    );
  }

  if (documents.length === 0) {
    return (
      <div className="text-center py-12">
        <div className="text-6xl mb-4">📁</div>
        <p className="text-lg text-text-dark">לא הועלו מסמכים</p>
        <p className="text-sm text-text-medium">(No documents uploaded yet)</p>
      </div>
    );
  }

  return (
    <div>
      {/* Filter Tabs */}
      <div className="flex gap-2 mb-6 overflow-x-auto">
        <button
          onClick={() => setFilter('all')}
          className={`px-4 py-2 rounded-full whitespace-nowrap transition-colors ${
            filter === 'all'
              ? 'bg-primary text-white'
              : 'bg-bg-light text-text-dark hover:bg-border-gray'
          }`}
        >
          הכל ({counts.all})
        </button>
        <button
          onClick={() => setFilter('completed')}
          className={`px-4 py-2 rounded-full whitespace-nowrap transition-colors ${
            filter === 'completed'
              ? 'bg-success text-white'
              : 'bg-bg-light text-text-dark hover:bg-border-gray'
          }`}
        >
          הושלמו ({counts.completed})
        </button>
        <button
          onClick={() => setFilter('processing')}
          className={`px-4 py-2 rounded-full whitespace-nowrap transition-colors ${
            filter === 'processing'
              ? 'bg-info text-white'
              : 'bg-bg-light text-text-dark hover:bg-border-gray'
          }`}
        >
          מעבד ({counts.processing})
        </button>
        <button
          onClick={() => setFilter('failed')}
          className={`px-4 py-2 rounded-full whitespace-nowrap transition-colors ${
            filter === 'failed'
              ? 'bg-error text-white'
              : 'bg-bg-light text-text-dark hover:bg-border-gray'
          }`}
        >
          שגיאות ({counts.failed})
        </button>
      </div>

      {/* Document Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        {filteredDocuments.map((document) => (
          <DocumentCard
            key={document.document_id}
            document={document}
            onEdit={onEdit}
            onDelete={onDelete}
          />
        ))}
      </div>

      {filteredDocuments.length === 0 && (
        <div className="text-center py-8 text-text-medium">
          <p>אין מסמכים בקטגוריה זו</p>
          <p className="text-sm">(No documents in this category)</p>
        </div>
      )}

      {/* Auto-refresh indicator */}
      {counts.processing > 0 && (
        <div className="text-center mt-6 text-sm text-text-light">
          <span className="inline-block animate-pulse">🔄</span>
          {' '}מתעדכן אוטומטית... ({counts.processing} מסמכים בעיבוד)
        </div>
      )}
    </div>
  );
}





