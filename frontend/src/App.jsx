import { useState, useEffect, useCallback } from 'react'
import './App.css'

const API = 'http://localhost:8000'
const today = () => {
  const d = new Date()
  return [d.getFullYear(), d.getMonth() + 1, d.getDate()].map(n => String(n).padStart(2, '0')).join('-')
}
const emptyForm = () => ({
  type: 'expense', date: today(),
  amount: '', category: '', description: '',
})
const currency = new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD' })
async function request(path, options) {
  const res = await fetch(API + path, options)
  if (!res.ok) throw new Error(res.status === 422 ? 'Enter a valid amount, date and description.' : 'The local API is unavailable.')
  return res.json()
}

export default function App() {
  const [transactions, setTransactions] = useState([])
  const [summary, setSummary] = useState(null)
  const [form, setForm] = useState(emptyForm)
  const [filter, setFilter] = useState('')
  const [error, setError] = useState('')
  const [saving, setSaving] = useState(false)
  const refresh = useCallback(async () => {
    const [items, totals] = await Promise.all([request('/transactions'), request('/transactions/summary')])
    setTransactions(items)
    setSummary(totals)
  }, [])
  useEffect(() => { refresh().catch(() => setError('Start the local backend and reload this page.')) }, [refresh])
  const change = (event) => setForm(previous => ({ ...previous, [event.target.name]: event.target.value }))
  async function submit(event) {
    event.preventDefault()
    if (saving) return
    setSaving(true)
    setError('')
    try {
      await request('/transactions', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(form) })
      setForm(emptyForm())
      try { await refresh() } catch { setError('Transaction saved, but refresh failed. Reload the page rather than submitting again.') }
    } catch (e) { setError(e.message) } finally { setSaving(false) }
  }
  return <main>
    <header><p className="eyebrow">LOCAL PROTOTYPE</p><h1>Personal Finance Dashboard</h1><p>Explore your budget with synthetic transactions only. Data resets when the backend restarts.</p></header>
    {error && <p role="alert" className="error">{error}</p>}
    <section className="cards" aria-label="Summary">
      {[['Income', 'total_income'], ['Expenses', 'total_expenses'], ['Balance', 'balance']].map(([label, key]) =>
        <article key={key}><h2>{label}</h2><strong>{summary ? currency.format(summary[key]) : '—'}</strong></article>
      )}
    </section>
    <section className="panel"><h2>Expenses by category</h2>
      {Object.entries(summary?.category_expenses || {}).map(([name, value]) =>
        <div className="category" key={name}><span>{name}</span><progress max={summary.total_expenses} value={value} aria-label={name} /><span>{currency.format(value)}</span></div>)}
      {!Object.keys(summary?.category_expenses || {}).length && <p>No expense categories yet.</p>}
    </section>
    <section className="panel"><h2>Add a transaction</h2><form onSubmit={submit}>
      <label>Type<select name="type" value={form.type} onChange={change}><option value="expense">Expense</option><option value="income">Income</option></select></label>
      <label>Date<input name="date" type="date" value={form.date} onChange={change} required /></label>
      <label>Amount (USD)<input name="amount" type="number" min="0.01" max="99999999.99" step="0.01" value={form.amount} onChange={change} required /></label>
      <label>Category<input name="category" maxLength="80" value={form.category} onChange={change} required /></label>
      <label>Description<input name="description" maxLength="240" value={form.description} onChange={change} required /></label>
      <button disabled={saving}>{saving ? 'Saving…' : 'Add transaction'}</button>
    </form></section>
    <section className="panel"><h2>Transactions</h2>
      <label>Category filter<select value={filter} onChange={e => setFilter(e.target.value)}><option value="">All categories</option>{[...new Set(transactions.map(t => t.category))].map(c => <option key={c}>{c}</option>)}</select></label>
      {transactions.filter(t => !filter || t.category === filter).map(t => <div className="row" key={t.id}><span>{t.date} · {t.category}<small>{t.description}</small></span><strong>{t.type === 'income' ? '+' : '−'}{currency.format(t.amount)}</strong></div>)}
    </section>
  </main>
}
