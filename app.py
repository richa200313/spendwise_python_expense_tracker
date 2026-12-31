import sqlite3
from datetime import date
from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px

DB = Path(__file__).with_name('expenses.db')
CATEGORIES = ['Food', 'Shopping', 'Travel', 'Bills', 'Health', 'Other']

def execute(sql, params=()):
    with sqlite3.connect(DB) as conn:
        conn.execute(sql, params)

def load():
    with sqlite3.connect(DB) as conn:
        return pd.read_sql_query('SELECT * FROM expenses ORDER BY day DESC, id DESC', conn)

execute('CREATE TABLE IF NOT EXISTS expenses (id INTEGER PRIMARY KEY, day TEXT NOT NULL, category TEXT NOT NULL, description TEXT NOT NULL, amount REAL NOT NULL CHECK(amount > 0))')
execute('CREATE TABLE IF NOT EXISTS budgets (month TEXT PRIMARY KEY, amount REAL NOT NULL)')
st.set_page_config(page_title='SpendWise', page_icon='💰', layout='wide')
st.title('💰 SpendWise')
st.caption('Personal expense tracker and analytics dashboard')
with st.sidebar.form('add', clear_on_submit=True):
    st.subheader('Add expense')
    day = st.date_input('Date', date.today())
    category = st.selectbox('Category', CATEGORIES)
    description = st.text_input('Description')
    amount = st.number_input('Amount (INR)', min_value=0.01, value=100.0)
    if st.form_submit_button('Save expense'):
        execute('INSERT INTO expenses(day,category,description,amount) VALUES(?,?,?,?)', (day.isoformat(),category,description.strip(),amount))
        st.success('Expense saved')
month = st.date_input('Select reporting month', date.today()).strftime('%Y-%m')
with sqlite3.connect(DB) as conn:
    saved = conn.execute('SELECT amount FROM budgets WHERE month=?',(month,)).fetchone()
with st.sidebar.form('budget_'+month):
    budget = st.number_input('Monthly budget (INR)', min_value=0.0, value=float(saved[0]) if saved else 15000.0)
    if st.form_submit_button('Save budget'):
        execute('INSERT OR REPLACE INTO budgets VALUES (?,?)',(month,budget))
        st.rerun()
budget = float(saved[0]) if saved else 15000.0
df = load()
monthly = df[df['day'].str.startswith(month)] if not df.empty else df
spent = float(monthly['amount'].sum())
a,b,c = st.columns(3)
a.metric('Monthly budget',f'₹{budget:,.2f}')
b.metric('Expenses',f'₹{spent:,.2f}')
c.metric('Remaining',f'₹{budget-spent:,.2f}')
if spent > budget: st.warning('You have exceeded your monthly budget.')
if not monthly.empty:
    totals = monthly.groupby('category',as_index=False)['amount'].sum()
    st.plotly_chart(px.bar(totals,x='category',y='amount',title='Expenses by category'),use_container_width=True)
else: st.info('Add an expense to start your dashboard.')
selected = st.multiselect('Filter categories', CATEGORIES, default=CATEGORIES)
start,end = st.columns(2)
first = start.date_input('From',date.fromisoformat(month+'-01'))
last = end.date_input('To',date.fromisoformat(month+'-01')+pd.offsets.MonthEnd(0))
filtered = monthly[monthly['category'].isin(selected) & monthly['day'].between(first.isoformat(),last.isoformat())]
st.dataframe(filtered,hide_index=True,use_container_width=True)
st.download_button('Export CSV',filtered.to_csv(index=False),'expenses.csv','text/csv')
if not df.empty:
    with st.expander('Edit or delete a transaction'):
        item = st.selectbox('Transaction ID',df['id'].tolist())
        row = df.loc[df['id']==item].iloc[0]
        with st.form('edit_'+str(item)):
            d = st.date_input('Transaction date',date.fromisoformat(row.day))
            cat = st.selectbox('Transaction category',CATEGORIES,index=CATEGORIES.index(row.category))
            desc = st.text_input('Transaction description',row.description)
            amt = st.number_input('Transaction amount',min_value=0.01,value=float(row.amount))
            confirm = st.checkbox('Confirm deletion')
            update = st.form_submit_button('Update')
            delete = st.form_submit_button('Delete')
            if update:
                execute('UPDATE expenses SET day=?,category=?,description=?,amount=? WHERE id=?',(d.isoformat(),cat,desc,amt,item)); st.rerun()
            if delete and confirm:
                execute('DELETE FROM expenses WHERE id=?',(item,)); st.rerun()
            elif delete: st.warning('Confirm deletion first.')
