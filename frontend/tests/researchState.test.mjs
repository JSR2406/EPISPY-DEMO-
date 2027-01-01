import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import { researchState, SCENARIOS } from '../src/researchState.ts';
const fixtures=JSON.parse(readFileSync(new URL('../src/researchFixtures.json',import.meta.url)));
for(const scenario of SCENARIOS) test('fictional bounded scenario '+scenario,()=>{
    const r=researchState(fixtures,'synthetic',scenario,30);
    assert.equal(r.trajectory.length,31);
    assert.equal(r.observed_at,null);
    assert.equal(r.forecast,null);
    assert.equal(r.risk,null);
    assert.equal(r.operational_use_allowed,false);
    for(const row of r.trajectory) assert(Math.abs(row.susceptible+row.exposed+row.infectious+row.recovered-1000)<1e-5)
});
for(const state of ['stale','unavailable','unknown_age']) test('withholds '+state,()=>{
    const r=researchState(fixtures,state,'baseline',30);
    assert.equal(r.trajectory,null);
    assert.equal(r.risk,null);
    assert.equal(r.observed_at,null);
    assert.equal(r.operational_use_allowed,false);
});
test('unsafe input/metadata and invalid values do not produce trajectory',()=>{
    for(const [raw,state,scenario,days] of [
        [fixtures,'synthetic','baseline',91],
        [fixtures,'synthetic','unknown',30],
        [{...fixtures,baseline:{...fixtures.baseline,operational_use_allowed:true}},'synthetic','baseline',30],
        [{...fixtures,baseline:{...fixtures.baseline,observed_at:'2025-12-01'}},'synthetic','baseline',30],
        [{...fixtures,baseline:{...fixtures.baseline,trajectory:[{day:0,susceptible:1000}]}},'synthetic','baseline',30],
    ]) assert.equal(researchState(raw,state,scenario,days).trajectory,null);
});
test('active UI is local only and no longer mounts medical intake/auth/providers',()=>{
    const app=readFileSync(new URL('../src/App.tsx',import.meta.url),'utf8');
    assert.match(app,/Fictional research demonstration only/);
    assert.doesNotMatch(app,/UploadReport|SymptomLogger|AuthProvider|AIHealthAssistant|fetch\(|axios|localStorage|type="file"/);
});
