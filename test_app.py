from streamlit.testing.v1 import AppTest
t=AppTest.from_file('app.py',default_timeout=30).run()
assert not t.exception and t.metric[0].value=='29,343' and t.metric[3].value=='-21.52'
assert t.metric[1].value=='13,940,154'
t.selectbox[0].select('Hyderabad').run()
assert t.metric[3].value=='-52.14'
t.selectbox[1].select('Day')
t.selectbox[2].select(3)
t.selectbox[3].select('control').run()
t.radio[0].set_value('hour').run()
t.chat_input[0].set_value('Mumbai night margin week 3 control').run()
assert not t.exception and len(t.dataframe)==2
