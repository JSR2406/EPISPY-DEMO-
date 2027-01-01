import { useState } from 'react';
import rawFixtures from './researchFixtures.json';
import { researchState, SCENARIOS, STATES, type Scenario, type DataState, type Fixture } from './researchState';

const fixtures = rawFixtures as unknown as Record<string, Fixture>;
const names = { baseline:'Reference rate', lower_rate:'Lower hypothetical transmission rate', higher_rate:'Higher hypothetical transmission rate' };
const stateNames = {synthetic:'Fictional scenario',stale:'Stale observation simulation',unavailable:'Data unavailable',unknown_age:'Unknown observation age'};
const series = [
    {key:'susceptible',name:'Susceptible',color:'#2563eb'},
    {key:'exposed',name:'Exposed',color:'#d97706'},
    {key:'infectious',name:'Infectious',color:'#b91c1c'},
    {key:'recovered',name:'Recovered',color:'#047857'},
] as const;
const format = (x: number) => x.toFixed(1);

export default function App() {
    const [state,setState] = useState<DataState>('synthetic');
    const [scenario,setScenario] = useState<Scenario>('baseline');
    const [days,setDays] = useState(30);
    const data = researchState(fixtures,state,scenario,days);
    const last = data.trajectory?.[data.trajectory.length - 1];
    const assumptions = data.assumptions;
    return <main className="research-page">
        <div className="research-wrap">
            <header><span className="eyebrow">EPISPY · RESEARCH REVIEWER</span>
                <h1>Epidemic dynamics explorer</h1>
                <p>Compare deterministic, hypothetical SEIR compartment trajectories. This is an educational model illustration, not a disease-specific forecast.</p>
            </header>
            <section role="alert" className="notice"><strong>Fictional research demonstration only.</strong>
                <p>No personal health information, diagnosis, treatment or public-health operational recommendation is accepted or provided. Live surveillance, clinical advice, medical intake, alerts, and appointments are disabled.</p></section>
            <section className="card">
                <h2>Scenario and provenance</h2>
                <div className="form-grid">
                    <label>Data availability case<select value={state} onChange={e=>setState(e.target.value as DataState)}>{STATES.map(x=><option key={x} value={x}>{stateNames[x]}</option>)}</select></label>
                    <label>Hypothetical rate preset<select value={scenario} disabled={state!=='synthetic'} onChange={e=>setScenario(e.target.value as Scenario)}>{SCENARIOS.map(x=><option key={x} value={x}>{names[x]}</option>)}</select></label>
                    <label>Relative simulation days<select value={days} onChange={e=>setDays(Number(e.target.value))}>{[7,14,30,60,90].map(x=><option key={x} value={x}>{x} days</option>)}</select></label>
                </div>
                <dl className="provenance">
                    <dt>Data state</dt><dd>{stateNames[data.data_state as DataState]}</dd>
                    <dt>Source</dt><dd>{data.source}</dd>
                    <dt>Actual observation time</dt><dd>None — no live observations</dd>
                    {data.simulated_observed_at && <><dt>Fictional stale timestamp</dt><dd>{data.simulated_observed_at} (test case only)</dd></>}
                    <dt>Model calibration</dt><dd>Not calibrated for any actual population or disease</dd>
                    <dt>Clinical/public-health status</dt><dd>Unknown / not assessed</dd>
                </dl>
            </section>
            {data.trajectory && last && assumptions ? <section className="card">
                <h2>Illustrative compartment dynamics (relative days)</h2>
                <p>Closed fictional population: {assumptions.population}. Single-day steps, uniform mixing. Transmission β={assumptions.beta}; exposed transition σ={assumptions.sigma}; recovery transition γ={assumptions.gamma}. Rates are arbitrary teaching assumptions, not measured estimates.</p>
                <svg viewBox="0 0 600 260" className="chart" role="img" aria-label="Fictional SEIR compartment trajectories by relative simulation day">
                    <line x1="45" y1="220" x2="580" y2="220" stroke="#94a3b8" />
                    <line x1="45" y1="25" x2="45" y2="220" stroke="#94a3b8" />
                    <text x="5" y="30" fill="#475569" fontSize="12">1000</text><text x="22" y="220" fill="#475569" fontSize="12">0</text>
                    <text x="45" y="243" fill="#475569" fontSize="12">Day 0</text><text x="535" y="243" fill="#475569" fontSize="12">Day {days}</text>
                    {series.map(s=><polyline key={s.key} fill="none" stroke={s.color} strokeWidth="2.5"
                        points={data.trajectory!.map(r=>`${45 + r.day/days*535},${220-r[s.key]/assumptions.population*195}`).join(' ')} />)}
                </svg>
                <div className="metric-grid">{series.map(s=><div key={s.key} className="metric"><span style={{color:s.color}}>{s.name}</span><strong>{format(last[s.key])}</strong><small>Fictional model count, day {days}</small></div>)}</div>
                <p className="hint">Fractional model counts describe a mathematical population approximation; they are not reported cases. Changing the preset does not demonstrate a real intervention effect, treatment, or disease risk.</p>
            </section>:<section className="card abstain" role="status"><h2>Simulation withheld</h2><p>Missing, stale or unknown-age observations cannot produce a credible real-time forecast. Select a fictional scenario to examine the model illustration; no actual public-health or clinical risk is inferred.</p></section>}
            <section className="card"><h2>Disabled legacy workflows</h2><p>Patient reports, symptom logs, health assistant, mental-health transcripts, live weather/outbreak signals, resource assignment, alerts and authentication/clinical workflows are not accessible in reviewer mode. Original research source remains recoverable for future validation.</p></section>
        </div>
    </main>;
}
