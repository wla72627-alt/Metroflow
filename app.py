import streamlit as st
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
st.set_page_config(page_title='Metroflow | Control Center',page_icon='🚇',layout='wide')
st.markdown('''<style>
.stApp {background:#f1f5f9;color:#102b40} [data-testid="stSidebar"] {background:#e3edf3} .hero {background:#0d2a40;color:white;padding:28px;border-radius:18px;margin-bottom:16px} .hero h1 {color:white;margin:0;font-size:36px} .hero p {color:#c6dce8;margin:8px 0} .tile {background:white;border-radius:14px;padding:18px;border:1px solid #dce5ec;min-height:145px} .tile b {font-size:30px} .small {font-size:13px;color:#526779} .rail {display:flex;gap:8px;background:#0d2a40;padding:18px;border-radius:18px;align-items:center} .car {flex:1;text-align:center;padding:18px 5px;border-radius:12px;color:#102b40;background:#fff;border:4px solid} .car strong {font-size:23px} </style>''',unsafe_allow_html=True)
st.markdown('<div class="hero"><small>METROFLOW / CONCEPT PROTOTYPE V2</small><h1>Smart Crowd Control Center</h1><p>Riyadh Metro · KAFD station concept · Predict. Guide. Balance.</p><small>SIMULATION ONLY — no live sensors or connection to Riyadh Metro</small></div>',unsafe_allow_html=True)
@st.cache_resource
def train():
    rng=np.random.default_rng(42)
    x=rng.uniform([0,0,0],[100,12,8],(4000,3))
    y=np.clip(x[:,0]+5*(x[:,1]-x[:,2])+rng.normal(0,3,len(x)),0,150)
    m=RandomForestRegressor(n_estimators=60,random_state=42,n_jobs=1).fit(x[:3200],y[:3200])
    return m,float(np.mean(abs(m.predict(x[3200:])-y[3200:])))
m,mae=train()
st.sidebar.header('Simulation controls')
scenario=st.sidebar.selectbox('Scenario',['Peak hour','Normal flow','Event surge'])
defaults={'Peak hour':([75,55,25],[9,5,3]),'Normal flow':([35,40,25],[4,4,3]),'Event surge':([90,70,35],[12,9,4])}
o,a=defaults[scenario]
occ=np.array([st.sidebar.slider(f'Zone {z} occupancy (%)',0,100,v,key=f'{scenario}o{z}') for z,v in zip('ABC',o)],dtype=float)
arr=np.array([st.sidebar.slider(f'Zone {z} arrivals / min',0,12,v,key=f'{scenario}a{z}') for z,v in zip('ABC',a)],dtype=float)
dep=np.array([st.sidebar.slider(f'Zone {z} departures / min',0,8,3) for z in 'ABC'],dtype=float)
blocked=st.sidebar.multiselect('Unavailable destination zones',list('ABC'))
stale=st.sidebar.checkbox('Simulate stale sensor data')
threshold=80
pred=m.predict(np.column_stack([occ,arr,dep]))
def color(v): return '#dc4545' if v>=80 else '#d9a526' if v>=65 else '#27966a'
def status(v): return 'HIGH RISK' if v>=80 else 'WATCH' if v>=65 else 'NORMAL'
if stale: st.error('STALE DATA — guidance suspended. Displayed values are not valid for operational decisions.')
cols=st.columns(3)
for i,c in enumerate(cols):
    with c:
        st.markdown(f'<div class="tile" style="border-top:5px solid {color(pred[i])}"><div class="small">ZONE {"ABC"[i]} · CURRENT OCCUPANCY</div><b>{occ[i]:.0f}%</b><div style="background:#e5edf3;height:8px;border-radius:5px"><div style="width:{occ[i]}%;background:{color(occ[i])};height:8px;border-radius:5px"></div></div><p>5-min forecast: <strong>{pred[i]:.1f}%</strong></p><strong style="color:{color(pred[i])}">{status(pred[i])}</strong></div>',unsafe_allow_html=True)
st.subheader('Station flow map')
source=int(np.argmax(pred)); candidates=[i for i in range(3) if i!=source and 'ABC'[i] not in blocked and pred[i]<threshold and occ[i]<threshold]
transfer=0; dest=None
if not stale and pred[source]>=threshold and candidates:
    dest=min(candidates,key=lambda i:pred[i]); transfer=max(0,int(min(pred[source]-70,75-pred[dest],occ[source],75-occ[dest])))
svg='<svg viewBox="0 0 840 240" xmlns="http://www.w3.org/2000/svg" style="width:100%;background:#e3edf3;border-radius:16px"><defs><marker id="arrow" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0 0 L6 3 L0 6Z" fill="#087b68"/></marker></defs><rect x="20" y="20" width="800" height="195" rx="18" fill="#fff" stroke="#9ab2c3"/><text x="420" y="45" text-anchor="middle" fill="#0d2a40" font-size="15">CONCEPT PLATFORM · NOT ACTUAL STATION LAYOUT</text>'
for i,z in enumerate('ABC'):
    x=50+260*i; col=color(pred[i]); svg+=f'<rect x="{x}" y="60" width="220" height="85" rx="12" fill="{col}" fill-opacity=".15" stroke="{col}" stroke-width="2"/><text x="{x+110}" y="91" text-anchor="middle" fill="#0d2a40" font-size="20" font-weight="bold">ZONE {z}</text><text x="{x+110}" y="119" text-anchor="middle" fill="#0d2a40" font-size="16">{pred[i]:.1f}% forecast</text>'
if transfer and dest is not None: svg+=f'<path d="M{160+260*source} 145 V180 H{160+260*dest} V150" fill="none" stroke="#087b68" stroke-width="5" marker-end="url(#arrow)"/>'
svg+='</svg>'
st.markdown(svg,unsafe_allow_html=True)
st.subheader('Decision support')
if stale: st.warning('Follow standard station procedures; no guidance issued.')
elif transfer: st.success(f'Recommend redirecting up to {transfer} simulated passengers from Zone {"ABC"[source]} to Zone {"ABC"[dest]}.')
elif pred[source]>=threshold: st.warning('No eligible alternative with sufficient spare capacity. Operator review required.')
else: st.success('No predicted congestion. Continue monitoring.')
if not stale and pred[source]>=threshold: st.warning('Gate advisory: review incoming flow with station operator. No automatic gate actuation.')
approve=st.checkbox('Simulate operator approval',disabled=stale or transfer==0)
base=np.clip(occ+np.arange(6)[:,None]*(arr-dep),0,150)
guided=base.copy()
if approve and not stale and transfer and dest is not None:
    guided[1:,source]-=np.minimum(transfer,guided[1:,source]); guided[1:,dest]+=np.minimum(transfer,base[1:,source])
st.subheader('Illustrative carriage groups')
st.caption('Visual proxy using zone demand; not measured or predicted train occupancy.')
st.markdown('<div class="rail">'+''.join(f'<div class="car" style="border-color:{color(guided[-1,i])}">GROUP {z}<br><strong>{guided[-1,i]:.0f}%</strong><br>Zone demand proxy</div>' for i,z in enumerate('ABC'))+'</div>',unsafe_allow_html=True)
st.subheader('Five-minute outlook')
st.line_chart(pd.DataFrame({f'Zone {z}':np.linspace(occ[i],pred[i],6) for i,z in enumerate('ABC')},index=pd.Index(range(6),name='Minute')))
st.caption('Intermediate points are interpolated from the ML five-minute forecast.')
st.subheader('Scenario comparison')
st.line_chart(pd.DataFrame({'Without guidance':base.max(axis=1),'With guidance':guided.max(axis=1)},index=pd.Index(range(6),name='Minute')))
a,b=st.columns(2); a.metric('Baseline zone-minutes at or above 80%',int((base[1:]>=threshold).sum())); b.metric('Guided zone-minutes at or above 80%',int((guided[1:]>=threshold).sum()))
st.caption(f'ML holdout MAE: {mae:.2f} percentage points on synthetic data only. Each zone assumes 100 people reference capacity. 80% is illustrative, not an official safety limit. Values above 100% indicate demand pressure. Comparison uses a separate simplified flow equation and is not measured impact.')
