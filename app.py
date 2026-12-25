import streamlit as st
import pandas as pd
import re
st.set_page_config(page_title="Night Owl | Operations",layout="wide")
@st.cache_data
def load():return pd.read_csv('dashboard.csv.gz')
data=load()
st.markdown("**ZIP P TO  /  FINANCE**　 ·　 28 SEP — 22 NOV 2026　 ·　 IST".replace('ZIP P TO','ZIPPTO'))
st.title('Night Owl · Shift review')
st.caption('Delivered orders only  /  Night runs from 00:00 to 03:59  /  All amounts in INR')
cols=st.columns(4)
x=data
for box,key,label in zip(cols,['city','band','week','arm'],['City','Shift','Launch week','Fee assignment']):
 v=box.selectbox(label,['All']+sorted(data[key].unique().tolist()),index=2 if key=='band' else 0)
 if v!='All':x=x[x[key]==v]
def metrics(d):
 return pd.Series({'Orders':len(d),'GMV':d.gmv.sum(),'AOV':d.gmv.mean(),'CM/order':d.cm.mean(),'Repeat %':100*d.buyer.value_counts().ge(2).mean(),'On time %':100*d.ontime.mean()})
m=metrics(x)
for i,(box,(label,val)) in enumerate(zip(st.columns([1,1.6,1,1,1,1]),m.items())):
 box.metric(label,f'{val:,.0f}' if i<2 else f'{val:,.2f}',border=True)
st.caption('Repeat counts buyers with 2+ orders within the selection. Fixed costs stay allocated to the original store-night.')
st.subheader(f"Contribution after store costs   ·   ₹{x.cm.sum():,.0f}")
left,right=st.columns(2)
left.write('**Average contribution by city (INR)**')
left.bar_chart(x.groupby('city').cm.mean(),color='#147D77',height=235)
right.write('**Delivered orders by week**')
right.bar_chart(x.groupby('week').size(),color='#5865BB',height=235)
st.subheader('Drill into this selection')
by=st.radio('Group by',['store_id','hour','city','week','arm'],horizontal=True)
def summary(frame,key):
 return pd.DataFrame({name:metrics(part) for name,part in frame.groupby(key)}).T.rename_axis(key)
table=summary(x,by)
st.dataframe(table.round(2),width='stretch')
st.download_button('Export breakdown',table.to_csv(),'selection.csv')
st.subheader('Ask the data')
st.caption('Rule-based lookup across all weeks. Include a city, night/day, free/control or week 1–8. Each response shows all six metrics.')
if q:=st.chat_input('Try “Mumbai night margin week 3 control”'):
 y=data
 tags=[]
 for key,options in {'city':{v.lower():v for v in data.city.unique()},'band':{'night':'Night','day':'Day'},'arm':{'free':'free_delivery','control':'control'},'week':{'week '+str(i):i for i in range(1,9)}}.items():
  hits=[v for term,v in options.items() if re.search(r'\b'+term+r'\b',q.lower())]
  if len(hits)>1:st.warning('Use one value per filter.');st.stop()
  if hits:y=y[y[key]==hits[0]];tags.append(f'{key} = {hits[0]}')
 with st.chat_message('user'):st.write(q)
 with st.chat_message('assistant'):
  if tags:st.write(' · '.join(tags));st.dataframe(metrics(y).to_frame('Result').round(2))
  else:st.write('Include a supported filter to start.')
