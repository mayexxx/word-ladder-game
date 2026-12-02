import json, time, urllib.request, websocket
url='http://127.0.0.1:9222/json'
for _ in range(30):
    try:
        tabs=json.load(urllib.request.urlopen(url)); break
    except Exception: time.sleep(.2)
ws=websocket.create_connection(tabs[0]['webSocketDebuggerUrl'],origin='http://localhost')
counter=0
errors=[]
requests=[]
def call(method,params={}):
    global counter
    counter+=1; ident=counter
    ws.send(json.dumps({'id':ident,'method':method,'params':params}))
    while True:
        msg=json.loads(ws.recv())
        if msg.get('method') in ('Runtime.exceptionThrown','Log.entryAdded'): errors.append(msg)
        if msg.get('method')=='Network.requestWillBeSent': requests.append(msg['params']['request']['url'])
        if msg.get('id')==ident: return msg
call('Runtime.enable'); call('Log.enable'); call('Network.enable'); call('Page.enable')
call('Page.navigate',{'url':'http://127.0.0.1:8765/?shot=play'}); time.sleep(2)
script="""(()=>{for(const key of ['W','A','R','M','Enter']) document.dispatchEvent(new KeyboardEvent('keydown',{key,bubbles:true})); return document.body.innerText})()"""
result=call('Runtime.evaluate',{'expression':script,'returnByValue':True})
body=result['result']['result']['value']
assert 'LADDER COMPLETE' in body,body
assert not errors,errors
assert all(u.startswith('http://127.0.0.1:8765/') for u in requests),requests
print('PASS full level via keyboard; no browser exceptions or log errors; requests:',requests)
