export interface Transaction {
  id?: number;
  date: string;
  amount: number;
  category: string;
  description: string;
  type: 'income' | 'expense';
}

export interface Summary {
  total_income: number;
  total_expenses: number;
  balance: number;
  category_expenses: Record<string, number>;
} 