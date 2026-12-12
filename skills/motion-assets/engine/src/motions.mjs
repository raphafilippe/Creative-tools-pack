// Normalized, deterministic motion states; no artwork or color transforms.
export const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const ease=x=>{x=clamp(x);return x*x*(3-2*x)};
export const names=['sway','float','breathing','rotation','pop','reveal','stop-motion','stamp','wind','bloom-reveal'];
export function motionState(name,t,strength=.5){
 t=((t%1)+1)%1;const s=clamp(strength), a=2*Math.PI*t, wave=Math.sin(a), cycle=(1-Math.cos(a))/2;
 const v={x:0,y:0,rotation:0,scale:1,opacity:1,reveal:1,pivot:'center',bend:0};
 switch(name){
 case 'sway':v.rotation=8*s*wave;v.pivot='bottom';break;
 case 'float':v.y=-.07*s*cycle;break;
 case 'breathing':v.scale=1+.12*s*cycle;break;
 case 'rotation':v.rotation=360*t;break;
 case 'pop':v.scale=t<.2?.15+.85*ease(t/.2)+.14*s*Math.sin(Math.PI*clamp(t/.2)):t<.8?1:1-.8*ease((t-.8)/.2);v.opacity=ease(t/.08)*ease((1-t)/.12);break;
 case 'reveal':v.reveal=ease(t/.38)*ease((1-t)/.2);v.pivot='top';break;
 case 'stop-motion':v.rotation=7*s*Math.sin(2*Math.PI*Math.floor(t*10)/10);v.y=.025*s*Math.sin(4*Math.PI*Math.floor(t*10)/10);v.pivot='bottom';break;
 case 'stamp':v.scale=t<.18?1.28-.28*ease(t/.18):1;v.rotation=-5*s*(1-ease(t/.2));v.opacity=ease(t/.06)*ease((1-t)/.15);break;
 case 'wind':v.bend=.045*s*wave;v.pivot='bottom';break;
 case 'bloom-reveal':v.reveal=ease(t/.4)*ease((1-t)/.18);v.pivot='bottom';v.scale=.92+.08*v.reveal;break;
 default:throw new Error('Unknown motion '+name);
 }return v;
}
