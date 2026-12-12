import React from 'react';
import {AbsoluteFill,Composition,Img,registerRoot,staticFile,useCurrentFrame} from 'remotion';
import {motionState} from './motions.mjs';import {presets,fps,frames,size} from './presets.mjs';
function AssetMotion({asset,motion,strength}){
 const frame=useCurrentFrame(),v=motionState(motion,frame/frames,strength),url=staticFile('assets/'+asset);
 const origin=v.pivot==='bottom'?'50% 100%':v.pivot==='top'?'50% 0%':'50% 50%';
 return <AbsoluteFill style={{alignItems:'center',justifyContent:'center',backgroundColor:'transparent'}}>
 <div style={{width:'68%',height:'68%',position:'relative',transformOrigin:origin,transform:`translate(${v.x*size}px,${v.y*size}px) rotate(${v.rotation}deg) scale(${v.scale})`,opacity:v.opacity,clipPath:v.pivot==='top'?`inset(0 0 ${(1-v.reveal)*100}% 0)`:`inset(${(1-v.reveal)*100}% 0 0 0)`}}>
 {motion==='wind'?Array.from({length:48},(_,i)=>{const u=i/48,dx=v.bend*size*(1-u)**2;return <div key={i} style={{position:'absolute',inset:0,clipPath:`inset(${u*100}% 0 ${Math.max(0,100-(i+1)/48*100-.12)}% 0)`,transform:`translateX(${dx}px)`}}><Img src={url} style={{width:'100%',height:'100%',objectFit:'contain'}}/></div>}):<Img src={url} style={{width:'100%',height:'100%',objectFit:'contain'}}/>}
 </div></AbsoluteFill>;
}
const Root=()=> <>{presets.map(p=><Composition key={p.id} id={p.id} component={AssetMotion} durationInFrames={frames} fps={fps} width={size} height={size} defaultProps={p}/>)}</>;
registerRoot(Root);
