import {motionState} from './motions.mjs';import {presets,fps,frames,size} from './presets.mjs';
console.log(JSON.stringify({fps,frames,size,clips:presets.map(p=>({...p,states:Array.from({length:frames},(_,i)=>motionState(p.motion,i/frames,p.strength))}))}));
