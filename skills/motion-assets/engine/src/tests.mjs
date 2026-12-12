import assert from 'node:assert/strict';import {names,motionState} from './motions.mjs';
for(const n of names){assert.deepEqual(motionState(n,0),motionState(n,1));for(let i=0;i<100;i++){const s=motionState(n,i/100,.84);assert(Object.entries(s).filter(([k])=>k!=='pivot').every(([,v])=>Number.isFinite(v)));assert(s.opacity>=0&&s.opacity<=1&&s.reveal>=0&&s.reveal<=1&&s.scale>0)}}
console.log(`${names.length} presets: endpoint and range checks passed`)
