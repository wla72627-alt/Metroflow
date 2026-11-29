import streamlit as st
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor

st.set_page_config(page_title='Metroflow | Control Center', page_icon='🚇', layout='wide')
st.markdown('''<style>
.stApp {background:#f1f5f9;color:#102b40} [data-testid="stSidebar"] {background:#e3edf3} .hero {background:#0d2a40;color:white;padding:28px;border-radius:18px;margin-bottom:16px} .hero h1 {color:white;margin:0} .hero p {color:#c6dce8} .tile {background:white;color:#102b40;border-radius:14px;padding:18px;border:1px solid #dce5ec;min-height:125px} .tile b {font-size:30px} .small {font-size:13px;color:#526779} .rail {display:flex;gap:8px;background:#0d2a40;padding:18px;border-radius:18px} .car {flex:1;text-align:center;padding:18px 5px;border-radius:12px;color:#102b40;background:white;border:4px solid} </style>''', unsafe_allow_html=True)
st.markdown('<div class="hero"><small>METROFLOW / CONCEPT PROTOTYPE V3</small><h1>Integrated Mobility Control Center</h1><p>Riyadh Metro · KAFD station concept · Predict. Guide. Transform.</p><small>SIMULATION ONLY — no live sensors or operational integration</small></div>',unsafe_allow_html=True)
@st.cache_resource
def train():
    rng=np.random.default_rng(42)
    x=rng.uniform([0,0,0],[100,12,8],(4000,3))
    y=np.clip(x[:,0]+5*(x[:,1]-x[:,2])+rng.normal(0,3,len(x)),0,150)
    m=RandomForestRegressor(n_estimators=60,random_state=42,n_jobs=1).fit(x[:3200],y[:3200])
    return m,float(np.mean(abs(m.predict(x[3200:])-y[3200:])))
m,mae=train()
# All readings below are simulated. Future MQTT adapter should validate device identity,
# timestamps, units, ranges and freshness before supplying a snapshot.
scenarios={
 'Normal flow':([35,40,25],[4,4,3],[40,45,35],True,20),
 'Single zone congestion':([82,45,25],[9,4,3],[80,45,30],True,20),
 'Full station congestion':([95,92,98],[9,8,7],[40,50,60],True,20),
 'Full incoming train':([75,65,55],[8,6,5],[100,100,100],True,20),
 'Bus alternative available':([95,92,98],[9,8,7],[100,100,100],True,15),
 'Full transport capacity':([95,92,98],[9,8,7],[100,100,100],False,40),
 'IoT connection failure':([82,45,25],[9,4,3],[80,45,30],True,20),
 'Event surge':([90,70,35],[12,9,4],[85,65,45],True,20)}
st.sidebar.header('Simulation controls')
s=st.sidebar.selectbox('Scenario',list(scenarios),index=1)
o,a,t,available,b=scenarios[s]
occ=np.array([st.sidebar.slider(f'Zone {z} passengers',0,100,v,key=f'{s}o{z}') for z,v in zip('ABC',o)],float)
arr=np.array([st.sidebar.slider(f'Zone {z} arrivals/min',0,12,v,key=f'{s}a{z}') for z,v in zip('ABC',a)],float)
dep=np.array([st.sidebar.slider(f'Zone {z} departures/min',0,8,3,key=f'{s}d{z}') for z in 'ABC'],float)
train_occ=np.array([st.sidebar.slider(f'Car {z} passengers',0,100,v,key=f'{s}t{z}') for z,v in zip('ABC',t)])
alight=np.array([st.sidebar.slider(f'Car {z} expected alighting',0,int(v),0,key=f'{s}al{z}{v}') for z,v in zip('ABC',train_occ)])
bus_available=st.sidebar.checkbox('Bus ready and suitable for destination',available,key=f'{s}bus')
bus_occ=st.sidebar.slider('Bus passengers',0,40,b,key=f'{s}bo')
blocked=st.sidebar.multiselect('Unavailable destination zones',list('ABC'))
failed=st.sidebar.multiselect('Simulated offline/stale nodes',['Station','Train','Bus'],default=['Station'] if s=='IoT connection failure' else [],key=f'{s}fail')
safe_wait=st.sidebar.checkbox('Safe upstream waiting area confirmed',True,key=f'{s}wait')
threshold=80
pred=m.predict(np.column_stack([occ,arr,dep]))
spare=100-train_occ+alight
bus_spare=40-bus_occ if bus_available else 0

def color(v): return '#dc4545' if v>=80 else '#d9a526' if v>=65 else '#27966a'
def tile(label,value,detail,col):
    st.markdown(f'<div class="tile" style="border-top:5px solid {col}"><div class="small">{label}</div><b>{value}</b><p>{detail}</p></div>',unsafe_allow_html=True)

st.subheader('IoT network | simulated telemetry')
for col,node,sensor in zip(st.columns(3),['Station','Train','Bus'],['IR passenger counters','Load cell + HX711 / ToF','Load cell + HX711 / ToF']):
    with col:
        tile(node+' node','STALE' if node in failed else 'SIM ONLINE',sensor,'#dc4545' if node in failed else '#27966a')
with st.expander('Inspect simulated IoT payloads'):
    st.json({'source':'simulation','station':{'valid':'Station' not in failed,'zone_counts':occ.astype(int).tolist(),'arrivals_per_min':arr.astype(int).tolist(),'departures_per_min':dep.astype(int).tolist()},'train':{'valid':'Train' not in failed,'car_counts':train_occ.tolist(),'expected_alighting':alight.tolist()},'bus':{'valid':'Bus' not in failed,'ready':bus_available,'count':bus_occ,'capacity':40}})
if failed: st.error('Stale or missing node data. Automated recommendations and intervention simulation suspended; follow operator procedures.')
st.subheader('Station monitoring')
for i,c in enumerate(st.columns(3)):
    with c: tile('ZONE '+'ABC'[i],f'{occ[i]:.0f}%',f'5-min ML forecast: {pred[i]:.1f}%'+(' (unverified)' if 'Station' in failed else ''),color(pred[i]))
st.subheader('Incoming train | independent simulated readings')
st.markdown('<div class="rail">'+''.join(f'<div class="car" style="border-color:{color(train_occ[i])}">CAR {z}<br><strong>{train_occ[i]}%</strong><br>Expected spare: {spare[i]}</div>' for i,z in enumerate('ABC'))+'</div>',unsafe_allow_html=True)
st.caption('Each car assumes 100 passengers capacity. Expected spare includes estimated alighting; actual boarding requires verification.')
st.subheader('Alternative bus service')
c1,c2,c3=st.columns(3)
c1.metric('Service readiness','Available' if bus_available else 'Unavailable'); c2.metric('Bus occupancy',f'{bus_occ}/40'); c3.metric('Potential spare seats',bus_spare)
source=int(np.argmax(pred)); dest=None; transfer=0
candidates=[i for i in range(3) if i!=source and 'ABC'[i] not in blocked and pred[i]<threshold and occ[i]<threshold and spare[i]>0]
full_station=bool(np.all(pred>=threshold)); full_train=bool(np.sum(spare)==0)
if not failed and not full_train and pred[source]>=threshold and candidates:
    dest=min(candidates,key=lambda i:pred[i]); transfer=max(0,int(min(pred[source]-70,75-pred[dest],occ[source],75-occ[dest],spare[dest])))
gate=bool(not failed and safe_wait and (full_station or (pred[source]>=threshold and not transfer)))
bus_divert=int(min(bus_spare,arr.sum()*5)) if not failed and full_train and pred[source]>=threshold else 0
st.subheader('Station flow map')
svg='<svg viewBox="0 0 840 240" xmlns="http://www.w3.org/2000/svg" style="width:100%;background:#e3edf3;border-radius:16px"><defs><marker id="arrow" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0 0 L6 3 L0 6Z" fill="#087b68"/></marker></defs><rect x="20" y="20" width="800" height="195" rx="18" fill="white" stroke="#9ab2c3"/><text x="420" y="45" text-anchor="middle" fill="#0d2a40" font-size="15">CONCEPT PLATFORM — NOT ACTUAL STATION LAYOUT</text>'
for i,z in enumerate('ABC'):
    x=50+260*i; col=color(pred[i]); svg+=f'<rect x="{x}" y="60" width="220" height="85" rx="12" fill="{col}" fill-opacity=".15" stroke="{col}"/><text x="{x+110}" y="91" text-anchor="middle" fill="#0d2a40" font-size="20">ZONE {z}</text><text x="{x+110}" y="119" text-anchor="middle" fill="#0d2a40" font-size="16">{pred[i]:.1f}% forecast</text>'
if transfer: svg+=f'<path d="M{160+260*source} 145 V180 H{160+260*dest} V150" fill="none" stroke="#087b68" stroke-width="5" marker-end="url(#arrow)"/>'
st.markdown(svg+'</svg>',unsafe_allow_html=True)
st.subheader('Operational decision support')
if failed: st.warning('No intervention issued. Operator review required.')
else:
    if transfer: st.success(f'Redirect up to {transfer} passengers from Zone {"ABC"[source]} to Zone {"ABC"[dest]}.')
    if gate: st.warning('Meter station entry only while safe upstream waiting capacity remains.')
    if full_train: st.warning('No expected boarding capacity. Organize safe waiting and review subsequent train service.')
    if bus_divert: st.info(f'Offer alternative bus to up to {bus_divert} incoming passengers, subject to voluntary acceptance and verified service.')
    if full_station or full_train: st.info('Operator may review extra train or shuttle services if feasible.')
    if pred[source]>=threshold and not transfer and not gate and not bus_divert: st.warning('No eligible intervention modeled. Operator review required.')
    if pred[source]<threshold and not full_train: st.success('Continue monitoring.')
approve=st.checkbox('Simulate operator approval',disabled=bool(failed) or not (transfer or gate or bus_divert),key=f'{s}{transfer}{gate}{bus_divert}{failed}{occ.tolist()}{arr.tolist()}{dep.tolist()}{train_occ.tolist()}{alight.tolist()}')
# Separate illustrative flow model: no claim of measured impact.
base=occ.copy(); guided=occ.copy(); history_b=[base.copy()]; history_g=[guided.copy()]; waiting=0.; diverted=0.
for minute in range(5):
    base=np.maximum(0,base+arr-dep)
    incoming=arr.copy()
    if approve and not failed:
        if bus_divert:
            n=min(bus_divert-diverted,float(incoming.sum())); n=max(0,n)
            if incoming.sum()>0: incoming*=1-n/incoming.sum()
            diverted+=n
        if gate:
            # Illustrative waiting area capacity of 30 people, never exceeded.
            held=np.minimum(incoming,np.maximum(0,guided+incoming-dep-75))
            if held.sum()>0: held*=min(1,max(0,30-waiting)/held.sum())
            waiting+=held.sum(); incoming-=held
    guided=np.maximum(0,guided+incoming-dep)
    if minute==0 and approve and not failed and transfer:
        n=min(transfer,guided[source],max(0,75-guided[dest])); guided[source]-=n; guided[dest]+=n
    history_b.append(base.copy()); history_g.append(guided.copy())
base=np.array(history_b); guided=np.array(history_g)
st.subheader('Five-minute ML outlook')
st.line_chart(pd.DataFrame({f'Zone {z}':np.linspace(occ[i],pred[i],6) for i,z in enumerate('ABC')}))
st.caption('Intermediate points interpolated from the synthetic-data ML forecast.')
st.subheader('Intervention comparison | simulated feedback')
st.line_chart(pd.DataFrame({'Without intervention':base.max(axis=1),'With intervention':guided.max(axis=1)}))
a,b,c,d=st.columns(4)
a.metric('Baseline zone-minutes ≥80%',int((base[1:]>=threshold).sum())); b.metric('Intervention zone-minutes ≥80%',int((guided[1:]>=threshold).sum())); c.metric('Upstream waiting',f'{waiting:.1f}/30'); d.metric('Bus diversions',f'{diverted:.1f}')
st.caption(f'ML holdout MAE: {mae:.2f} percentage points on synthetic data only. Zone reference capacity: 100 people; 80% is illustrative, not an official safety limit. Flow comparison is a separate simplified model, with fractional expected flows, no waiting release or vehicle schedule simulation. Departures are scenario assumptions, not necessarily boarding. No measured impact or live MQTT connection.')
