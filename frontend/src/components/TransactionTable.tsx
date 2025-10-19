import type { Transaction } from '../types';

interface TransactionTableProps {
  transactions: Transaction[];
}

export function TransactionTable({ transactions }: TransactionTableProps) {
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

  if (transactions.length === 0) {
    return (
      <div className="text-center py-12 text-text-medium">
        <div className="text-6xl mb-4">🗂</div>
        <p className="text-lg">לא נמצאו תנועות</p>
        <p className="text-sm">(No transactions found)</p>
      </div>
    );
  }

  return (
    <div className="overflow-x-auto">
      <table className="table">
        <thead>
          <tr>
            <th>מס׳</th>
            <th>תאריך</th>
            <th>תיאור</th>
            <th>סכום</th>
            <th>יתרה</th>
          </tr>
        </thead>
        <tbody>
          {transactions.map((transaction, index) => (
            <tr key={transaction.id}>
              <td className="text-text-light text-sm">
                {index + 1}
              </td>
              <td className="font-medium">
                {formatDate(transaction.date)}
              </td>
              <td className="max-w-xs truncate">
                {transaction.description}
              </td>
              <td className={transaction.amount < 0 ? 'amount-debit' : 'amount-credit'}>
                {transaction.amount < 0 ? '-' : ''}₪{formatAmount(transaction.amount)}
              </td>
              <td className="text-text-medium">
                {transaction.balance !== null && transaction.balance !== undefined
                  ? `₪${formatAmount(transaction.balance)}`
                  : '-'}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}


