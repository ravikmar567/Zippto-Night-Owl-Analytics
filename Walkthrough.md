# Viva notes | Night Owl

**Opening (30 seconds)**

Night shift mein 29,343 deliveries hui. Har order se store cost se pehle 48.71 rupees bache. Store cost per order 70.23 thi. Isliye actual contribution minus 21.52 hai. Free delivery se frequency badhi, lekin har assigned customer par variable contribution 12.48 gira. Meri recommendation hai waiver end karo aur dense cities mein paid pilot chalao.

**UTC ko pehle kyun fix kiya?**

Example ke liye 27 Sep 19:00 UTC ka order 28 Sep 00:30 IST hai. Raw time use karne par launch aur night dono miss hote. Pehle IST aur city standardize kiye, phir ID uniqueness verify ki. Refund ID ke end se -R baad mein hataya, warna refund duplicate samajh ke delete ho sakta tha.

**Margin ka proof?**

16 stores x 56 nights x 2,300 = 2,060,800. Har shift ka charge usi store aur date ke orders mein baanta. Sab charges sum karke original total verify kiya. Refund Q2 aur Q9 mein use hua. Cost sheet ka base 22% of (GMV minus discount) hai, phir fee add hoti hai.

**Experiment galat ho sakta hai?**

42,000 users randomly assign hue. Order nahi karne wale bhi include kiye. Free group mein tenure slightly shorter tha. Same stores use karne se groups ek dusre ki service affect kar sakte hain. Week 8 ka effect near zero hai, permanent habit claim nahi kar sakte. Dono arms mein night available thi, to opening ka causal impact measure nahi hua.

**Demo**

Night > Hyderabad > store. Check -52.14 before drilling down. Compare Bengaluru at -1.77. In Streamlit ask “Mumbai night margin week 3 control”. Explain that filtering buyers changes repeat rate and the dashboard does not compute assignment-level lift. Open experiment.csv for that.
