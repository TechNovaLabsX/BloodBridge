'use strict';
const $=x=>document.getElementById(x);
const demo=[
{id:'Demo 01',group:'A+',area:'Harbour District',consent:true},
{id:'Demo 02',group:'O−',area:'Lake District',consent:true},
{id:'Demo 03',group:'B+',area:'Garden District',consent:false},
{id:'Demo 04',group:'AB+',area:'Harbour District',consent:true},
{id:'Demo 05',group:'O+',area:'Garden District',consent:true},
{id:'Demo 06',group:'A−',area:'Lake District',consent:false},
{id:'Demo 07',group:'B−',area:'Harbour District',consent:true},
{id:'Demo 08',group:'AB−',area:'Garden District',consent:true}
];
let records=[];
const node=(tag,text)=>{const el=document.createElement(tag);if(text)el.textContent=text;return el;};
function result(){
 const group=$('group').value,area=$('area').value;
 const visible=records.filter(r=>r.consent&&(group==='All'||r.group===group)&&(area==='All'||r.area===area));
 $('directory').replaceChildren(...visible.map(r=>node('li',r.id+' · '+r.group+' · '+r.area)));
 $('count').textContent=visible.length?(visible.length+' fictional record(s) shown.'):'No consented fictional records match these filters.';
}
function controls(){
 $('consent-list').replaceChildren(...records.map(r=>{
  const label=node('label'),box=node('input');box.type='checkbox';box.checked=r.consent;
  label.className='check';label.append(box,' '+r.id+' consent');
  box.onchange=()=>{r.consent=box.checked;result();$('notice').textContent=r.id+(r.consent?' simulated consent enabled.':' simulated consent withdrawn.');};
  return label;
 }));
}
function reset(){
 records=demo.map(r=>({...r}));$('group').value='All';$('area').value='All';controls();result();
}
$('group').onchange=result;$('area').onchange=result;
$('reset').onclick=()=>{reset();$('notice').textContent='Fictional demo reset.';};
$('download').onclick=()=>{
 const total=records.length,consented=records.filter(x=>x.consent).length;
 const data={education_only:true,fictional_total:total,simulated_consent_enabled:consented,simulated_consent_withdrawn:total-consented};
 const url=URL.createObjectURL(new Blob([JSON.stringify(data,null,2)+'\n'],{type:'application/json'}));
 const a=node('a');a.href=url;a.download='bloodbridge-fictional-counts.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);$('notice').textContent='Downloaded aggregate fictional counts only.';
};
reset();
