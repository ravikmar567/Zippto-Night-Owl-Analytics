from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import simpleSplit
import csv
ink='#102540';mint='#00796F';red='#B73F27';grey='#476077'
def txt(x,y,s,size=11,color=ink,b=False):
 font='Helvetica-Bold' if b else 'Helvetica'
 assert x+p.stringWidth(s,font,size)<594,s
 p.setFont(font,size);p.setFillColor(color);p.drawString(x,842-y,s)
def block(y,s):
 for i,line in enumerate(simpleSplit(s,'Helvetica',11,501)):txt(44,y+16*i,line)
def head(i,tag,title):
 p.setFillColor(ink);p.rect(0,730,595,112,fill=1,stroke=0)
 txt(44,37,'ZIPPTO    /    NIGHT OWL                                    '+tag,10,'#7DE9CD',True)
 txt(44,83,title,23,'#FFFFFF',True)
 txt(44,811,'FINANCE    /    28 SEP - 22 NOV 2026     +     IST                                    IN INDIA RUPEES     /     0'+str(i),9,grey,True)
def sub(y,s):txt(44,y,s,14,mint,True)
def table(y,rows,xx,h=24):
 for i,row in enumerate(rows):
  top=y+i*h
  p.setFillColor('#DEF2EE' if i==0 else ('#F0F5F8' if i%2 else '#FFFFFF'));p.rect(42,842-top-h,511,h,stroke=0,fill=1)
  for x,v in zip(xx,row):txt(x,top+h*.68,str(v),9,ink if not str(v).startswith('-') else red,i==0)
def memo():
 head(1,'CFO MEMO     /     DECISION','End the waiver. Narrow the night trial.')
 block(147,'Keep Bengaluru and Mumbai open for a four-week paid pilot. Consolidate coverage in Hyderabad and Gurugram where shifts can be cancelled. Confirm avoidable staffing costs before closing any site.')
 for x,v,l in [(44,'-631,513','NIGHT CONTRIBUTION'),(227,'+14.85%','ORDER LIFT'),(395,'-12.48','VARIABLE CM / USER*')]:
  txt(x,238,v,24,red if x!=227 else mint,True);txt(x,260,l,9,grey,True)
 sub(311,'01    Each shift needs more orders')
 block(337,'Each night order earns 48.71 before store costs. A 2,300 shift needs 48 orders at that mix. The average shift handles 32.75. After staffing, night loses 21.52 per order while day earns 97.17. This is contribution under the supplied cost model, before any unlisted overhead.')
 sub(418,'02    Two cities account for 84% of losses')
 block(445,'Hyderabad loses 52.14 per order and Gurugram loses 50.65. Together they lose 529,276. Bengaluru is within 1.77 of break-even and Mumbai within 9.41. Test paid demand there before committing to another rollout.')
 sub(522,'03    The waiver buys frequency, with little sign of habit')
 block(548,'Free delivery adds 0.0966 night orders per assigned user over eight weeks. The weekly advantage falls from 0.0290 to effectively zero. Conversion rises just 0.35 percentage points and its interval includes zero. The waiver costs contribution even before store costs.*')
 sub(633,'Pilot decision rule and risks')
 block(659,'Renew a store only if four-week variable contribution covers all scheduled night shifts. Track daytime contribution, refunds and on-time service against matched coverage areas. Closing a store can shift demand or increase travel times. Sunk shifts still cost money, and a paid-only rollout may change basket mix.')
 txt(44,764,'* Free minus control, per assigned user. The trial tests the fee. It cannot identify the effect of opening at night.',9,grey)
 p.showPage()
p=Canvas('CFO.pdf',pagesize=(595,842));memo();p.save()
p=Canvas('Report.pdf',pagesize=(595,842));memo()
head(2,'UNIT ECONOMICS','The shift costs more than it earns')
sub(148,'Contribution bridge per delivered order')
table(164,[['Item','Night','Day','Treatment'],['Gross basket','475.08','575.30','Before discounts'],['Discount','10.84','11.73','Deduct from basket'],['Delivery fee','11.58','15.00','Add after goods margin'],['Net revenue','113.71','138.99','22% x (basket - discount) + fee'],['Rider','58.00','34.81','Local hour tariff'],['Packaging','7.00','7.00','Per delivery'],['Variable contribution','48.71','97.17','Revenue less rider and pack'],['Store allocation','70.23','0.00','16 stores x 56 nights x 2,300'],['Contribution','-21.52','97.17','Unrounded inputs used']],[50,203,273,342])
sub(441,'Density explains the gap')
rows=[['City','Orders','Per shift','Variable','Store','CM/order','Total CM']]
for r in csv.DictReader(open('cities.csv')):
 if r['band']=='Night':rows.append([r['city'],r['orders'],round(int(r['orders'])/224,2)]+[f"{float(r[k]):,.2f}" for k in ['variable','fixed','cm','total_cm']])
table(459,rows,[50,146,201,262,329,389,463])
block(611,'Each city operates four night stores. Divide 2,300 by deliveries at each store on each local date, then sum allocations. The complete calendar has 896 shifts and zero empty shifts. The pipeline pools any idle charge across active night orders in that city-week and checks the full ledger.')
sub(695,'Refund sensitivity')
block(720,'The cost sheet specifies GMV less discounts. Refunds reduce net GMV separately. Charging back 22% of refunds as well would reduce night contribution to about -24.36 per order. See hours.csv for the full city-by-hour bridge and cities.csv for day and night comparisons.')
p.showPage()
head(3,'EXPERIMENT','More orders, lower contribution')
block(144,'All 42,000 assignments enter the analysis, including zero buyers. Free has 21,098 users and control 20,902. All 15,754 free night orders paid zero and all 13,589 control orders paid 25.')
sub(201,'Eight-week effects   /   free minus control')
e=list(csv.DictReader(open('experiment.csv')))
def result(i,label):
 r=e[i];f,c,d,l,h,v=[float(r[k]) for k in ['Free','Control','Delta','Low','High','p']]
 return [label,f'{f:.4f}',f'{c:.4f}',f'{d:+.4f}',f'{l:.4f} to {h:.4f}',f'{v:.3f}' if v>=.001 else '<0.001']
table(218,[['Outcome','Free','Control','Delta','95% interval','p']]+[result(i,l) for i,l in [(2,'Conversion (%)'),(3,'Orders / user'),(4,'Orders / buyer'),(5,'AOV'),(7,'Variable / order'),(8,'Variable / user'),(9,'CM / order'),(10,'CM / user'),(11,'Day orders / user')]],[48,153,222,288,355,510])
block(486,'The primary frequency lift is 14.85% (95% interval 9.99% to 19.72%). Conversion means any night purchase. Orders per buyer and AOV describe changing customer mixes. Buyer status itself can depend on the offer.')
sub(560,'What can be attributed to the fee?')
block(587,'Use variable contribution per assigned user for the fee decision. Allocating shared staffing to orders mechanically charges the higher-volume arm more. Its fully loaded comparison is descriptive. Both groups can use Night Owl, so this experiment cannot value the launch itself.')
sub(666,'Inference')
block(692,'Two-sided large-sample tests use independent assigned users. For ratios, the user residual (numerator minus ratio times denominator) divided by the mean denominator gives the delta-method standard error after scaling by sample size. Intervals are pointwise. Shared store congestion or spillovers could understate uncertainty.')
p.showPage()
head(4,'DURABILITY','The initial gap fades by week eight')
sub(149,'Additional night orders per 1,000 assigned users')
for i,r in enumerate(e[12:20]):
 y=185+24*i;v=float(r['Delta'])*1000
 txt(45,y,'W'+str(i+1),10,ink,True)
 p.setFillColor(mint);p.rect(140,841-y,v*10,10,stroke=0,fill=1)
 p.setStrokeColor(ink);p.line(140+float(r['Low'])*10000,846-y,140+float(r['High'])*10000,846-y)
 txt(505,y,f'{v:+.1f}',10)
txt(44,383,'Lines show pointwise 95% intervals. Weekly estimates share the same assigned users.',9,grey)
block(414,'The weekly advantage fell by 11.92 per 1,000 users from weeks 1-4 to weeks 5-8 (95% interval -15.93 to -7.92, p < 0.001). The test first differences each user across halves. This fits novelty, though changing prices or service could also explain the pattern.')
sub(497,'Randomisation checks')
block(523,'The 50/50 split passes an exact binomial check (p = 0.341). Customer city balance gives p = 0.492, and pre-launch orders average 3.408 vs 3.414 (p = 0.826). Free users signed up 2.95 days more recently (p = 0.009). This small imbalance is 0.026 standard deviations. Check assignment logs and replicate with tenure strata.')
sub(624,'Do night buyers buy more in the day?')
block(653,'Night buyers averaged 3.439 daytime orders versus 3.437 for other assigned users. Before launch they averaged 3.454 versus 3.399. The post-launch difference is negligible and self-selection limits causal interpretation. Random assignment gives an uncertain +0.033 day orders per user.')
block(748,'Of 8,968 night buyers, 7,687 returned at least once. This 85.72% repeat share gives early buyers more time to return and says little about retention after fee removal.')
p.showPage()
head(5,'DATA QUALITY','From events to delivered orders')
table(146,[['Processing step','Affected','Remaining'],['Raw event rows','-','340,249'],['UTC to IST (+05:30)','102,224','340,249'],['Canonical city from store','102,359','340,249'],['Collapse normalised duplicate IDs','3,702','336,547'],['Remove tests (870 delivered, 30 cancelled)','900','335,647'],['Remove cancellations','8,661','326,986'],['Separate and match refund events','10,005','316,981'],['Restrict to launch onward','143,255','173,726'],['Select midnight to before 04:00','144,383','29,343']],[52,347,461])
sub(422,'Why order matters')
block(450,'Legacy POS uses the Z suffix. App times are already IST. Conversion changes 10,423 raw calendar dates and 17,710 night flags. Use order placement time for the launch, hour, delivery tariff and refund attribution. No pre-launch deliveries fall in the night window.')
block(530,'Store mapping resolves BLR, Bangalore, Bombay, Gurgaon, Hyd and lower-case forms. Once city and time are canonical, repeated IDs agree across business fields. Strip the -R suffix from negative events and attach their absolute value to the original order. All match.')
block(616,'The 18,921 blank delivery durations belong to cancellations and refunds. Keep the 280,899 blank promo codes as missing and use numeric discounts. On-time includes equality to promised minutes.')
sub(692,'AI judgment   /   review trail')
block(719,'AI wrote and ran the analysis, built the app and drafted the report. Its first duplicate check used exact raw matches and found only 1,133. Comparing repeated IDs exposed another 2,569 copies with differing representations. A uniqueness assertion after normalization and a separate raw ID count now agree. The fixed-cost check reconciles to 2,060,800.')
p.showPage()
head(6,'PLANNING','Four weeks at current pricing')
sub(150,'Use 14,152 orders as a staffing baseline')
table(174,[['Week (IST)','Projected orders','Required at current mix*'],['23-29 Nov','3,538','5,289'],['30 Nov - 6 Dec','3,538','5,289'],['7-13 Dec','3,538','5,289'],['14-20 Dec','3,538','5,289']],[50,235,385])
block(330,'* Weekly staffing costs 257,600. At about 48.71 variable contribution per order, the network needs roughly 5,289 orders to cover that cost. A store-level decision should use local margins and integer shift thresholds.')
sub(415,'Backtest before choosing a model')
block(442,'For each of weeks 5 to 8, forecast one week ahead using only earlier orders. Average absolute error was 55 for the last observed week, 57.25 for a three-week mean and 89.13 for a four-week mean. Carry the final observation forward for all four weeks.')
block(526,'Eight observations provide little evidence about seasonality. The four validation errors also selected the model. They do not establish four-week accuracy. Reforecast after each weekly close and reset the baseline when pricing or coverage changes.')
sub(617,'What would change the decision?')
block(646,'At constant volume, recovering 21.52 per order would erase the average loss. Recovering the entire waived fee on the observed free orders would bring back only 393,850, leaving a 237,663 shortfall even before any demand response. A fee change alone is unlikely to cover all shifts.')
block(740,'Next test fewer staffed stores in matched catchments. Compare total contribution per catchment, including daytime shifts and travel costs. Predefine the stop rule before reviewing results.')
p.showPage()
import textwrap
items=[line.split(' | ') for line in open('Answers.md') if line[0].isdigit()]
queries=[s.strip() for s in open('answers.sql').read().split(';') if s.strip()]
labels=['Delivered orders across all 16 weeks','Net GMV by city, highest first (INR)','Night share of deliveries (%)','Average gross order value (INR)','On-time deliveries (%)','Contribution per delivery (INR)','Lowest city contribution per night order (INR)','Night buyers with two or more night orders (%)','Refunded GMV as a share of gross GMV (%)','Duplicate rows removed','Raw rows with UTC timestamps','Night orders per assigned user and relative lift']
assert len(items)==len(queries)==12
for page,start in [(7,0),(8,6)]:
 head(page,'SQL ANSWER TABLE','Business questions  '+('01 - 06' if page==7 else '07 - 12'))
 block(140,'The live view covers delivered orders from 28 September 2026 in IST. The orders table covers all 16 weeks. The raw table preserves input rows. The users table includes all assignments.')
 y=202
 for i in range(start,start+6):
  _,result,sql=items[i]
  assert sql.strip().strip(chr(96))==queries[i]
  txt(44,y,f'{i+1:02}    '+labels[i],12,mint,True)
  y+=20
  if i==1:
   result=' / '.join(f'{j}. {v.split()[0]} {float(v.split()[1].replace(",","")):,.2f}' for j,v in enumerate(result.split(' / '),1))
  if i in [0,9,10]:result=f'{int(result):,}'
  if i==11:
   f,c,l=result.split()
   result=f'Free {f}     /     Control {c}     /     Lift +{l}%'
  for line in simpleSplit(result,'Helvetica-Bold',11,495):
   txt(44,y,line,11,ink,True);y+=16
  for line in textwrap.wrap(queries[i]+';',91,break_long_words=False):
   p.setFont('Courier',9);p.setFillColor(grey);p.drawString(44,842-y,line);y+=13
  y+=29
 assert y<825,y
 p.showPage()
p.save()
