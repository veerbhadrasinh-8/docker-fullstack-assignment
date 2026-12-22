import sys
sys.path.insert(0,str(__import__('pathlib').Path(__file__).resolve().parents[1] / 'backend'))
from app import app
c=app.test_client()
for payload,status in [({'name':'Veer'},200),({'name':''},400),({'name':3},400),([],400),({'name':'x'*81},400)]:
 r=c.post('/process',json=payload); assert r.status_code==status,(payload,r.status_code)
 print('PASS',repr(payload),r.status_code,r.json)
