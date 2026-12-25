import pandas as pd,numpy as np,json,sqlite3,sys,zipfile
from scipy import stats
z=zipfile.ZipFile(sys.argv[1])
def read(name):return pd.read_csv(z.open(name+'.csv'))
d=read('orders'); c=json.load(z.open('cost_sheet.json'))
s=read('stores').set_index('store_id')
a=read('experiment_assignment').merge(read('customers'),validate='1:1').set_index('customer_id')
utc=d.created_at.str.endswith('Z')
assert utc.equals(d.source_system.eq('legacy_pos'))
t=pd.to_datetime(d.created_at.str.rstrip('Z'),format='mixed')
d['ts']=t+pd.to_timedelta(utc.astype(int)*330,unit='m')
print('date changes', (d.ts.dt.date!=t.dt.date).sum(),'night flips',((d.ts.dt.hour<4)!=(t.dt.hour<4)).sum())
con=sqlite3.connect(':memory:')
pd.DataFrame(dict(id=d.order_id,utc=utc)).to_sql('raw',con,index=False)
city=d.store_id.map(s.city)
print('aliases', (d.city!=city).sum(),d.groupby('city').store_id.apply(lambda x:list(x.map(s.city).unique())))
d.city=city
d=d.drop(columns=['source_system','created_at']).drop_duplicates()
print(len(d),d.order_id.duplicated().sum())
assert d.order_id.is_unique
d=d[~d.is_test]
r=-d[d.status=='REFUNDED'].set_index('order_id').gmv
r.index=r.index.str.removesuffix('-R')
d=d[d.status=='DELIVERED'].copy()
print('unmatched', (~r.index.isin(d.order_id)).sum(),d.ts.agg(['min','max']))
d['refund']=d.order_id.map(r).fillna(0)
d['hour']=d.ts.dt.hour
d['band']=np.where(d.hour<4,'Night','Day')
d['date']=d.ts.dt.normalize()
d['week']=(d.date-pd.Timestamp('2026-09-28')).dt.days//7+1
d['arm']=d.customer_id.map(a.experiment_group)
d['ontime']=(d.delivered_minutes<=d.promised_minutes).astype(int)
d['rider']=d.hour.map(read('cost_rider_by_hour').set_index('hour').rider_cost_per_order)
d['pack']=c['packaging_cost_per_order']
d['revenue']=c['gross_margin_on_goods']*(d.gmv-d.discount)+d.delivery_fee
d['variable']=d.revenue-d.rider-d.pack
n=d[(d.week>0)&(d.hour<4)]
grid=pd.MultiIndex.from_product([s[s.night_enabled].index,pd.date_range('2026-09-28',periods=56)],names=['store_id','date'])
counts=n.groupby(['store_id','date']).size().reindex(grid,fill_value=0)
assert counts.sum()==len(n)
cost=c['night_store_cost_per_store_per_night_inr']
empty=counts[counts==0].reset_index()
empty['city']=empty.store_id.map(s.city)
empty['week']=(empty.date-pd.Timestamp('2026-09-28')).dt.days//7+1
print('empty',empty.shape,empty.groupby('city').size(),n.groupby(['arm','delivery_fee']).size())
d['fixed']=0.
d.loc[n.index,'fixed']=cost/counts.reindex(pd.MultiIndex.from_frame(n[['store_id','date']])).values
# Pool idle cost by city-week across active night deliveries.
idle=empty.groupby(['city','week']).size()*cost
d.loc[n.index,'fixed']+=idle.reindex(pd.MultiIndex.from_frame(n[['city','week']]),fill_value=0).values/n.groupby(['city','week']).gmv.transform('size')
assert np.isclose(d.fixed.sum(),len(grid)*cost)
d['cm']=d.variable-d.fixed
assert not d[['cm','arm','city','delivered_minutes']].isna().any().any()
d.to_sql('orders',con,index=False)
a.reset_index().to_sql('users',con,index=False)
con.execute('create view live as select * from orders where week>0')
qs=open('answers.sql').read().strip().rstrip(';').split(';')
labels=['Delivered','Net GMV (INR)','Night share %','AOV','On time %','CM/order','Lowest night CM','Repeat %','Refund %','Extra rows','UTC rows','Free / control / lift %']
with open('Answers.md','w') as out:
 print('# SQLite results | INR and percentages\n\nAll queries run in build.py. The live view selects week > 0.\n\nQuestion | Result | SQL\n---|---|---',file=out)
 for i,q in enumerate(qs):
  ans=' / '.join(' '.join(f'{x:,.6f}' if isinstance(x,float) else str(x) for x in row) for row in con.execute(q))
  print(i+1,ans)
  print(i+1,labels[i],'|',ans,'|',chr(96)+q.strip()+chr(96),file=out)
l=d[d.week>0]
for keys,name in [(['band'],'period'),(['city','band'],'cities'),(['city','hour'],'hours'),(['week','band'],'weeks')]:
 g=l.groupby(keys)
 b=g[['gmv','refund','discount','delivery_fee','revenue','rider','pack','variable','fixed','cm']].mean()
 b.insert(0,'orders',g.size());b['total_cm']=g.cm.sum()
 b.to_csv(name+'.csv',float_format='%.5f')
 if name in ['cities','period']: print(b.round(2).to_string())
n=l[l.hour<4]
T=a.experiment_group.eq('free_delivery')
print('SRM',stats.binomtest(T.sum(),len(T)).pvalue,'city',stats.chi2_contingency(pd.crosstab(a.city,T))[1])
def count(df):return df.groupby('customer_id').size().reindex(a.index,fill_value=0)
k=count(n);pre=count(d[d.week<=0]);day=count(l[l.hour>=4])
print('day',pd.DataFrame(dict(pre=pre,day=day)).groupby(k>0).mean())
rows=[]
def test(label,x,y=None):
 if y is None:y=pd.Series(1.,index=a.index)
 def calc(m):
  r=x[m].sum()/y[m].sum()
  return r,((x[m]-r*y[m])/y[m].mean()).var()/m.sum()
 f,v=calc(T);h,w=calc(~T);e=f-h;se=np.sqrt(v+w)
 rows.append([label,f,h,e,e-1.96*se,e+1.96*se,2*stats.norm.sf(abs(e/se))])
 if label=='Orders':
  z=1.96*np.sqrt(v/h**2+w*f**2/h**4);print('lift CI',f/h-1-z,f/h-1+z)
test('Pre orders',pre);test('Signup days',(pd.Timestamp('2026-09-28')-pd.to_datetime(a.signup_date)).dt.days)
test('Conversion %',100*(k>0));test('Orders',k);test('Per buyer',k,1*(k>0))
for col in ['gmv','variable','cm']:
 x=n.groupby('customer_id')[col].sum().reindex(a.index,fill_value=0)
 test(col+'/order',x,k);test(col+'/user',x)
test('Day orders',day)
for w in range(1,9):test('Week '+str(w),count(n[n.week==w]))
test('Late - early',(count(n[n.week>4])-count(n[n.week<=4]))/4)
res=pd.DataFrame(rows,columns=['Metric','Free','Control','Delta','Low','High','p'])
print(res.round(5).to_string(index=False));res.to_csv('experiment.csv',index=False)
print(n.groupby('week').size())
# Compare simple level forecasts on rolling origins.
series=n.groupby('week').size().to_numpy()
for h in [1,3,4]:
 errors=[abs(series[i]-series[i-h:i].mean()) for i in range(4,8)]
 print('forecast',h,series[-h:].mean(),np.mean(errors))
age=(pd.Timestamp('2026-09-28')-pd.to_datetime(a.signup_date)).dt.days
print('SMD', (age[T].mean()-age[~T].mean())/age.std())
print('buyers',sum(k>0),sum(k>=2))
print('before',d[d.week<=0].shape, 'pre night',sum((d.week<=0)&(d.hour<4)))
print('week counts',l.groupby('week').size())
print('late avg',series[-4:].mean())
# Randomly permute opaque buyer keys, preserving cross-filter repeat calculations.
x=l[['city','week','arm','hour','band','store_id','gmv','cm','ontime','variable']].copy()
x['buyer']=np.random.default_rng(42).permutation(len(a))[a.index.get_indexer(l.customer_id)]
x.to_csv('dashboard.csv.gz',index=False,float_format='%.8f')
assert len(d)==316981 and np.isclose(n.cm.sum(),n.variable.sum()-2060800)
assert (n.delivery_fee==n.arm.eq('control')*25).all()
