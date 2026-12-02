import { bfs } from './solver.js';
export const WORLDS=[{name:'Warm-Up',time:90,range:[2,4]},{name:'Brain Burn',time:120,range:[5,6]},{name:'Master',time:150,range:[7,99]}];
const pairs=[['love','hate'],['cold','warm'],['dark','pale'],['song','tune'],['head','tail'],['gold','mine'],['book','page'],['warm','cool'],['ship','boat'],['word','play'],['love','moon'],['rain','snow']];
export const LEVELS=pairs.map(([start,target],i)=>({start,target,world:Math.floor(i/4),par:(bfs(start,target)?.length??1)-1}));
