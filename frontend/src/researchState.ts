export type Scenario = 'baseline' | 'lower_rate' | 'higher_rate';
export type DataState = 'synthetic' | 'stale' | 'unavailable' | 'unknown_age';
export type Point = { day: number; susceptible: number; exposed: number; infectious: number; recovered: number };
export type Assumptions = { population: number; initial: Point; beta: number; sigma: number; gamma: number; time_step_days: number; description: string };
export type Fixture = {
    schema_version: number; source_kind: string; source: string;
    data_state: string; observed_at: null; simulated_observed_at: string | null;
    calibrated: boolean; clinical_advice: boolean; operational_use_allowed: boolean;
    forecast: null; risk: null; recommendations: unknown[];
    trajectory: Point[] | null; scenario: string | null; days: number;
    assumptions: Assumptions | null; notice: string;
};
export const SCENARIOS: Scenario[] = ['baseline','lower_rate','higher_rate'];
export const STATES: DataState[] = ['synthetic','stale','unavailable','unknown_age'];

export function researchState(fixtures: Record<string, Fixture>, state: DataState, scenario: Scenario, days: number): Fixture {
    const empty: Fixture = {
        schema_version: 1, source_kind: 'fictional_preset', source: 'EpiSPY classroom scenario (fictional)',
        data_state: STATES.includes(state) ? state : 'unavailable', observed_at: null,
        simulated_observed_at: state === 'stale' ? '2000-01-01T00:00:00Z' : null,
        calibrated: false, clinical_advice: false, operational_use_allowed: false,
        forecast: null, risk: null, recommendations: [], scenario: null,
        trajectory: null, assumptions: null, days,
        notice: 'Research illustration only. Not an actual outbreak forecast, clinical advice or public-health decision.',
    };
    if (empty.data_state !== 'synthetic') return empty;
    const f = fixtures[scenario];
    if (!SCENARIOS.includes(scenario) || !Number.isInteger(days) || days < 1 || days > 90 ||
        !f || f.schema_version !== 1 || f.source_kind !== 'fictional_preset' ||
        f.data_state !== 'synthetic' || f.source !== 'EpiSPY classroom scenario (fictional)' ||
        f.scenario !== scenario || f.observed_at !== null || f.simulated_observed_at !== null || f.operational_use_allowed !== false ||
        f.calibrated !== false || f.clinical_advice !== false || f.forecast !== null ||
        f.risk !== null || !f.assumptions || !Array.isArray(f.trajectory) || f.trajectory.length !== 91) {
        return {...empty, data_state:'unavailable'};
    }
    const p = f.assumptions.population;
    const trajectory = f.trajectory.slice(0,days+1);
    const valid = p === 1000 && trajectory.every((row,index) => {
        const vals = [row.susceptible,row.exposed,row.infectious,row.recovered];
        return row.day === index && vals.every(x=>Number.isFinite(x)&&x>=0) &&
            Math.abs(vals.reduce((a,b)=>a+b,0)-p) < 0.00001;
    });
    if (!valid) return {...empty,data_state:'unavailable'};
    return {...empty, scenario, assumptions:f.assumptions, trajectory};
}
