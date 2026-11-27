import streamlit as st
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
st.set_page_config(page_title='Metroflow',page_icon='🚇',layout='wide')
st.title('🚇 Metroflow | Smart Crowd Management')
st.caption('KAFD station concept • Synthetic simulation only • Not connected to Riyadh Metro')
@st.cache_resource
def train():
    rng=np.random.default_rng(42)
    x=rng.uniform([0,0,0],[100,12,8],(4000,3))
    y=np.clip(x[:,0]+5*(x[:,1]-x[:,2])+rng.normal(0,3,len(x)),0,150)
    m=RandomForestRegressor(n_estimators=60,random_state=42,n_jobs=1).fit(x[:3200],y[:3200])
    return m,float(np.mean(abs(m.predict(x[3200:])-y[3200:])))
m,mae=train()
st.sidebar.header('Simulation controls')
occ=np.array([st.sidebar.slider(f'Zone {z} occupancy (%)',0,100,v) for z,v in zip('ABC',[75,55,25])],dtype=float)
arr=np.array([st.sidebar.slider(f'Zone {z} arrivals / min',0,12,v) for z,v in zip('ABC',[9,5,3])],dtype=float)
dep=np.array([st.sidebar.slider(f'Zone {z} departures / min',0,8,3) for z in 'ABC'],dtype=float)
blocked=st.sidebar.multiselect('Unavailable destination zones',list('ABC'))
stale=st.sidebar.checkbox('Simulate stale sensor data')
threshold=80
pred=m.predict(np.column_stack([occ,arr,dep]))
cols=st.columns(3)
for i,c in enumerate(cols):
    with c:
        st.metric(f'Zone {"ABC"[i]} • current',f'{occ[i]:.0f}%')
        st.progress(int(occ[i]))
        st.write(f'5-minute forecast: **{pred[i]:.1f}%**')
        (st.error if pred[i]>=threshold else st.success)('Congestion risk' if pred[i]>=threshold else 'Below demo threshold')
st.subheader('Decision support')
source=int(np.argmax(pred)); candidates=[i for i in range(3) if i!=source and 'ABC'[i] not in blocked and pred[i]<threshold and occ[i]<threshold]
transfer=0; dest=None
if stale:
    st.warning('Stale data: suspend automated guidance and follow standard station procedures.')
elif pred[source]>=threshold and candidates:
    dest=min(candidates,key=lambda i:pred[i]); transfer=max(0,int(min(pred[source]-70,75-pred[dest],occ[source])))
    if transfer: st.success(f'Recommend redirecting up to {transfer} simulated passengers from Zone {"ABC"[source]} to Zone {"ABC"[dest]}.')
    else: st.warning('No sufficient spare capacity for redirection.')
    st.warning('Gate advisory: review incoming flow with station operator. No automatic gate actuation.')
elif pred[source]>=threshold: st.warning('No eligible alternative zone. Operator review required.')
else: st.success('No predicted congestion. Continue monitoring.')
approve=st.checkbox('Simulate operator approval',disabled=stale or transfer==0)
base=np.clip(occ+np.arange(6)[:,None]*(arr-dep),0,150)
with_guidance=base.copy()
if approve and not stale and transfer and dest is not None:
    with_guidance[1:,source]=np.maximum(0,with_guidance[1:,source]-transfer)
    with_guidance[1:,dest]+=transfer
st.subheader('Scenario comparison • deterministic simulation')
st.line_chart(pd.DataFrame({'Without guidance':base.max(axis=1),'With guidance':with_guidance.max(axis=1)},index=pd.Index(range(6),name='Minute')))
a,b=st.columns(2); a.metric('Zone-minutes above demo threshold • baseline',int((base[1:]>=threshold).sum())); b.metric('Zone-minutes above demo threshold • guided',int((with_guidance[1:]>=threshold).sum()))
st.caption(f'ML holdout MAE: {mae:.2f} percentage points on synthetic data only. Each zone assumes capacity of 100 people; 80% is an illustrative threshold, not an official safety limit. Forecast values above 100% represent modeled demand pressure. Scenario comparison uses a separate simplified flow equation, not measured impact.')
