# 「오늘 수업」 화면(today_class.html)을 만든다. 승인 시안 20판(연구노트 44716)의 모양에 실제 자료를 이은 판.
# 웹헤즈 디자인 공통 규격의 두 CSS(kz-tokens.css · kz-parts.css)는 고치지 않고 그대로 넣는다.
import re,sys,os
HERE=os.path.dirname(os.path.abspath(__file__))
TOK=open(os.path.join(HERE,'kz-tokens.css')).read(); PARTS=open(os.path.join(HERE,'kz-parts.css')).read()
ORG=open(os.path.join(HERE,'..','..','orp2_director.html')).read()
URL_=re.search(r"const URL_='[^']*'",ORG).group(0); KEY=re.search(r"const KEY='[^']*'",ORG).group(0)
CSS=r"""
body{margin:0;background:var(--kz-page-bg)}
.kz-ui *{box-sizing:border-box}
.kz-ui .kz-main{padding:12px 24px 24px;gap:12px;max-width:1366px;margin:0 auto}
.kz-ui .kz-header{justify-content:space-between;gap:12px;flex-wrap:wrap}
.kz-ui .kz-today-board .kz-map-grid.kz-class-grid{grid-template-columns:178px 244px 84px 150px minmax(0,1fr);min-width:1140px}
.kz-ui .kz-today-board .kz-class-group .kz-btn{min-height:28px;padding:2px 10px}
.kz-ui .kz-today-board .kz-class-group{grid-column:1/-1;display:flex;align-items:center;gap:8px;margin-top:2px;font-size:.875rem;font-weight:600}
.kz-ui .kz-today-board .kz-class-group span{font-size:.75rem;font-weight:400;color:var(--kz-muted-text)}
.kz-ui .kz-today-board .kz-map-row-title.kz-class-name{flex-direction:row;align-items:center;gap:8px;padding:.3rem .5rem}
.kz-ui .kz-today-board .kz-class-name p{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;grid-column:1/-1}
.kz-ui .kz-class-name>div{display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:center;column-gap:6px;flex:1;min-width:0}
.kz-ui .kz-class-mo{border-color:var(--jc-color-orange);color:var(--jc-color-orange)}
.kz-ui .kz-class-name .kz-class-att{padding:.15rem .5rem;min-height:36px;font-size:.8125rem}
.kz-ui .kz-class-name .kz-class-att[aria-pressed="true"],.kz-ui .kz-class-name .kz-class-att[aria-pressed="true"]:hover{background:var(--jc-color-navy);color:var(--jc-color-text-inverse);border-color:var(--jc-color-navy)}
.kz-ui .kz-class-name input{width:18px;height:18px;flex:none;accent-color:var(--jc-color-navy)}
.kz-ui .kz-today-board button.kz-cell-open.kz-class-open{padding:.4rem .75rem;gap:.125rem;min-height:0}
.kz-ui .kz-today-board .kz-class-open .kz-cell-title b,.kz-ui .kz-today-board .kz-class-open .kz-cell-desc{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.kz-ui .kz-today-board .kz-class-field{display:flex;flex-direction:column;justify-content:center;gap:.125rem;width:100%;min-width:0;padding:.4rem .75rem}
.kz-ui .kz-today-board .kz-class-field .kz-cell-desc{white-space:nowrap}
.kz-ui .kz-today-board .kz-class-field select,.kz-ui .kz-today-board .kz-class-field input{width:100%;min-width:0;border:0;background:transparent;padding:0;font-family:inherit;font-size:.875rem;font-weight:600;letter-spacing:inherit;color:var(--jc-color-text);outline:none}
.kz-ui .kz-today-board .kz-class-field input::placeholder{color:var(--kz-muted-text);font-weight:400}
.kz-ui .kz-today-board .kz-class-flow{display:flex;gap:.375rem;min-width:0;flex-wrap:wrap;align-items:stretch}
.kz-ui .kz-class-list{display:flex;flex-direction:column;gap:6px;max-height:232px;overflow:auto;margin-bottom:8px}
.kz-ui .kz-class-list .kz-btn{justify-content:flex-start;text-align:left;height:auto;min-height:36px;white-space:normal;line-height:1.35;padding:6px 12px}
.kz-ui .kz-class-list .kz-btn[aria-pressed="true"],.kz-ui .kz-class-list .kz-btn[aria-pressed="true"]:hover{background:var(--jc-color-navy);color:var(--jc-color-text-inverse);border-color:var(--jc-color-navy)}
.kz-ui .kz-class-list .kz-btn[aria-pressed="true"] .kz-muted{color:var(--jc-color-text-inverse);opacity:.8}
.kz-ui .kz-class-foot{margin-top:4px}
.kz-ui .kz-today-board .kz-class-flow .kz-map-cell{flex:0 0 144px;min-width:0}
.kz-ui .kz-today-board .kz-class-flow .kz-btn{align-self:center;flex:none}
.kz-ui .kz-today-board .kz-map-head.kz-class-head-left{align-items:flex-start;text-align:left}
.kz-ui .kz-class-track{position:relative;flex:1;min-width:200px;height:8px;border-radius:9999px;background:var(--kz-muted-bg)}
.kz-ui .kz-class-track i{position:absolute;left:0;top:0;bottom:0;border-radius:9999px;background:var(--jc-color-navy)}
.kz-ui .kz-class-track u{position:absolute;top:-7px;bottom:-7px;width:2px;background:var(--jc-color-orange)}
.kz-ui .kz-class-panel{position:sticky;bottom:8px;box-shadow:var(--jc-shadow-popover);max-height:56vh;overflow:auto}
.kz-ui .kz-class-panel .kz-card-body{padding:12px 24px 16px}
.kz-ui .kz-class-table th{height:36px;padding:6px 12px;font-size:12px}.kz-ui .kz-class-table td{padding:6px 12px;font-size:14px}
.kz-ui .kz-class-step{display:flex;gap:12px;align-items:flex-start;margin-bottom:12px}.kz-ui .kz-class-step>div{flex:1;min-width:0}
.kz-ui .kz-class-num{display:inline-flex;width:1.75rem;height:1.75rem;align-items:center;justify-content:center;background:var(--jc-color-navy);color:var(--jc-color-text-inverse);border-radius:9999px;font-size:.875rem;font-weight:600;flex:none;margin-top:4px}
.kz-ui .kz-class-opts{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.kz-ui .kz-class-foot{display:flex;justify-content:flex-end;gap:8px;align-items:center}
.kz-ui .kz-class-saved{font-size:12px;color:var(--kz-muted-text)}
#ov{position:fixed;inset:0;background:rgba(20,28,40,.6);display:none;z-index:9;padding:16px}#ov.on{display:flex;flex-direction:column;gap:8px}
#ov .bar{display:flex;gap:8px;align-items:center}#ov .bar b{color:#fff;font-size:16px;font-weight:600;margin-right:auto}#ov iframe{flex:1;background:#fff;border:0;border-radius:var(--kz-radius);width:100%}
"""
BODY=r"""
<div class="kz-ui"><div class="kz-content">
<header class="kz-header"><div class="kz-class-opts"><button class="kz-btn kz-btn-outline kz-btn-sm" id="back">← 오거나이저</button><h1 class="kz-page-title" style="margin:0">오늘 수업</h1><span class="kz-muted" style="font-size:12px" id="sub"></span></div>
<div class="kz-class-opts"><span class="kz-class-saved" id="saved"></span><select class="kz-select" id="tch" style="width:auto;min-width:130px" hidden></select><select class="kz-select" id="slot" style="width:auto;min-width:200px"></select><button class="kz-btn kz-btn-sm" id="mk" disabled>고른 학생으로 그룹 만들기</button><button class="kz-btn kz-btn-outline kz-btn-sm" id="ung">그룹 풀기</button></div></header>
<main class="kz-main">
<div class="kz-today-board">
<div class="kz-phase"><span class="kz-phase-label">수업 시간</span><strong id="tnow"></strong><span class="kz-muted" id="tst"></span><div class="kz-class-track"><i id="tfill"></i><u id="tline"></u></div><span class="kz-muted" id="ten"></span><span class="kz-badge kz-badge-secondary" id="tleft"></span></div>
<section class="kz-map-section"><div class="kz-map-grid kz-class-grid" id="grid"><p class="kz-muted" style="grid-column:1/-1">불러오는 중입니다.</p></div></section></div>
<section class="kz-card kz-class-panel" id="pn" hidden></section>
</main></div>
<div id="ov"><div class="bar"><b id="ot"></b><button class="kz-btn kz-btn-outline kz-btn-sm" id="ovp">인쇄</button><button class="kz-btn kz-btn-sm" id="ovc">닫기</button></div><iframe id="of"></iframe></div></div>
"""
JS=r"""
__URL__;__KEY__;const RPC_=URL_.replace(/\/?$/,'/').replace(/rest\/v1\/$/,'')+'rest/v1/rpc/';
function auth(){let j=null;try{if(window.parent&&window.parent!==window&&window.parent.__GZ_JWT)j=window.parent.__GZ_JWT;}catch(_){}j=j||window.__GZ_JWT||null;return j?{apikey:KEY,Authorization:'Bearer '+j,'Content-Type':'application/json'}:null}
async function rpc(fn,body){const h=auth();if(!h)return {ok:false,reason:'로그인 필요'};try{const r=await fetch(RPC_+fn,{method:'POST',headers:h,body:JSON.stringify(body||{})});return await r.json();}catch(e){return {ok:false,reason:String(e.message||e)}}}
const $=i=>document.getElementById(i),E=s=>String(s==null?'':s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const KD=v=>(v||'복습 평가')==='복습 평가'?'과제확인평가':v,KV=v=>v==='과제확인평가'?'복습 평가':v;/* 저장 값은 그대로 두고 보이는 글자만 바꾼다. 국존 12-31 14:48 */
const KINDS0=['오답 선지 분석','오답 지문 분석','정리','암기','관련 작품 풀이','못다 한 개별 진도'],HW=['100%','80%','60%','40%','안 함'],TK=['복습 평가','심화 평가','월례평가'],NM={hwgo:'못 한 과제 진행',test:'시험',sfb:'빈틈 보완 피드백',sup:'빈틈 보완 활동'};
let KINDS=KINDS0.slice();try{(JSON.parse(localStorage.getItem('gz_tc_kinds')||'[]')).forEach(k=>{if(KINDS.indexOf(k)<0)KINDS.push(k)})}catch(_){}
const now=()=>new Date(new Date().toLocaleString('en-US',{timeZone:'Asia/Seoul'})),p2=n=>String(n).padStart(2,'0');
const N0=now(),DATE=N0.getFullYear()+'-'+p2(N0.getMonth()+1)+'-'+p2(N0.getDate()),DOW=((N0.getDay()+6)%7)+1,DN=['월','화','수','목','금','토','일'];
const ME=(()=>{let m=null;try{m=(window.parent&&window.parent.__GZ_ME)||null}catch(_){}return m||window.__GZ_ME||{}})();
const BOSS=['원장','관리자'].indexOf(ME.role)>=0;let ALL=[],TCH='';
let TT=null,SLOTS=[],SLOT=null,S=[],pick={},cur=null,grpAdd=null,TEST={},PAN={};
function clean(t){return String(t||'').replace(/\([^)]*\)/g,'').replace(/\s+/g,' ').trim()}
function hm(){const n=now();return p2(n.getHours())+':'+p2(n.getMinutes())}
function mins(t){const a=String(t||'').split(':');return (+a[0])*60+(+a[1]||0)}
function tick(){if(!SLOT)return;const a=mins(SLOT.st),b=mins(SLOT.en)||a+180,c=mins(hm()),r=Math.max(0,Math.min(1,(c-a)/(b-a)));$('tst').textContent=SLOT.st;$('ten').textContent=SLOT.en||'';$('tfill').style.width=(r*100)+'%';$('tline').style.left=(r*100)+'%';
 $('tnow').textContent=c<a?'지금 '+hm()+' · 시작 '+((a-c)>=60?Math.floor((a-c)/60)+'시간 ':'')+((a-c)%60)+'분 전':(c>=b?'지금 '+hm()+' · 수업 끝':'지금 '+hm()+' · '+(c-a)+'분 지남');const l=b-c;$('tleft').hidden=c<a;$('tleft').textContent=c<a?'':(l>0?(l>=60?Math.floor(l/60)+'시간 ':'')+(l%60)+'분 남음':'끝남')}
function blank(){return {tg:'',sg:'',unit:'',hw:'',hwfb:'',flow:[],wrap:{note:'',next:''},grp:''}}
function st(x){return x.d?'<b class="kz-legend-done">✓ 끝</b>':(x.c?'<span class="kz-now-pill">지금</span>':'')}
function curIdx(s){const f=s.tc.flow;for(let i=f.length-1;i>=0;i--)if(!f[i].d)return i;return -1}
function fixCur(s){if(!s.tc.hw)return 'hw';if(!s.tc.hwfb&&!s.tc.flow.length)return 'hwfb';return ''}
function cell(cls,inner,sel){return '<div class="kz-map-cell'+(cls?' kz-map-current':'')+'"'+(sel?' style="outline:2px solid var(--jc-color-navy);outline-offset:1px"':'')+'>'+inner+'</div>'}
function field(isCur,inner,desc){return cell(isCur,'<label class="kz-class-field">'+inner+'<span class="kz-cell-desc">'+desc+'</span></label>')}
function opts(a,v,ph){return '<option value="">'+ph+'</option>'+a.map(o=>'<option'+(o===v?' selected':'')+'>'+E(o)+'</option>').join('')}
function isSel(sid,i){return cur&&cur[0]===sid&&cur[1]===i}
function goalText(s){return s.tc.tg||s.tc.sg||s.goal||''}
function shortNm(t){return String(t||'').replace(/^\[국존\]\s*/,'').replace(/\s*\(\d+문항\)\s*$/,'')}
function testLine(s,x){if(x.score!=null)return x.score+'/'+x.total+' · '+E(shortNm(x.name));return x.name?E(shortNm(x.name)):(x.req?E((x.unit||'')+' 시험지 신청함'):'단원 · 시험지 고르기')}
function flowCell(s,i,x,ci){const ed=' data-ed="'+s.sid+'|'+i+'"',isC=!x.d&&i===ci,desc=(x.d?'<b class="kz-legend-done">✓ 끝</b> ':(isC?'<span class="kz-now-pill">지금</span> ':''))+E(x.t==='test'?'시험 · '+KD(x.kind):NM[x.t]);
 return cell(isC,'<button type="button" class="kz-btn kz-btn-ghost kz-cell-open kz-class-open" data-sid="'+s.sid+'" data-i="'+i+'"><span class="kz-cell-title"><b>'+(x.t==='test'?testLine(s,x):E(x.t==='sup'?([x.v,x.note].filter(Boolean).join(' · ')||'종류 · 내용 입력'):(x.v||'내용 입력')))+'</b></span><span class="kz-cell-desc">'+desc+'</span></button>',isSel(s.sid,i))}
function rowH(s){const fc=fixCur(s),ci=curIdx(s),g=goalText(s);
 let h='<div class="kz-map-row-title kz-class-name"><input type="checkbox" data-pick="'+s.sid+'"'+(pick[s.sid]?' checked':'')+'><div><h3 data-coach="'+s.sid+'" title="코칭 카드 열기" style="cursor:pointer;text-decoration:underline;text-underline-offset:3px">'+E(s.n)+'</h3>'+attH(s)+'<p>'+E([s.gr,s.sch].filter(Boolean).join(' · '))+'</p></div></div>';
 h+=cell(!g,'<button type="button" class="kz-btn kz-btn-ghost kz-cell-open kz-class-open" data-sid="'+s.sid+'" data-i="goal"><span class="kz-cell-title"><b>'+(g?E(g):'목표를 아직 안 적었습니다')+'</b></span><span class="kz-cell-desc">'+(g?E([(s.tc.tg&&(s.tc.sg||s.goal))?'학생: '+(s.tc.sg||s.goal):'',s.tc.unit?'단원: '+s.tc.unit:''].filter(Boolean).join(' · ')||'누르면 선생님 목표 · 단원 입력'):'누르면 입력 <span class="kz-now-pill">지금</span>')+'</span></button>',isSel(s.sid,'goal'));
 h+=field(fc==='hw','<select data-ed="'+s.sid+'|hw">'+opts(HW,s.tc.hw,'고르기')+'</select>',s.tc.hw?'<b class="kz-legend-done">✓ 끝</b>':(fc==='hw'?'<span class="kz-now-pill">지금</span>':''));
 h+=cell(fc==='hwfb','<button type="button" class="kz-btn kz-btn-ghost kz-cell-open kz-class-open" data-sid="'+s.sid+'" data-i="hw"><span class="kz-cell-title"><b>'+(s.tc.hwfb?E(s.tc.hwfb):'누르면 입력')+'</b></span><span class="kz-cell-desc">'+(s.tc.hwfb?'<b class="kz-legend-done">✓ 끝</b>':(fc==='hwfb'?'<span class="kz-now-pill">지금</span>':''))+'</span></button>',isSel(s.sid,'hw'));
 h+='<div class="kz-class-flow">'+s.tc.flow.map((x,i)=>flowCell(s,i,x,ci)).join('')+'<button type="button" class="kz-btn kz-btn-outline kz-btn-sm" data-sid="'+s.sid+'" data-i="add">+ 활동</button>'+((s.mo&&s.mo.due&&!s.tc.flow.some(x=>x.kind==='월례평가'))?'<button type="button" class="kz-btn kz-btn-outline kz-btn-sm kz-class-mo" data-mo="'+s.sid+'">월례평가 볼 때</button>':'')+'<button type="button" class="kz-btn kz-btn-ghost kz-btn-sm" data-sid="'+s.sid+'" data-i="end">정리'+((s.tc.wrap.note||s.tc.wrap.next)?' ✓':'')+'</button></div>';return h}
function attH(s){if(!SLOT||SLOT.d!==DOW)return '';const a=s.att||'';if(a==='결')return '<span class="kz-badge kz-class-att">결석</span>';return '<button type="button" class="kz-btn kz-btn-outline kz-btn-sm kz-class-att" title="결석은 이름을 눌러 학생 카드에서 적습니다" data-att="'+s.sid+'" aria-pressed="'+(a==='출')+'">'+(a==='출'?'✓ 출석':'출석')+'</button>'}
async function setAtt(s,t){const next=s.att==='출'?'':'출';if(!next&&!t.dataset.sure){t.dataset.sure='1';t.textContent='한 번 더 누르면 지웁니다';return}t.disabled=true;const r=await rpc('gz_att_set',{p:{student_id:s.sid,status:next,date:DATE,start_time:SLOT.st}});if(r&&r.ok){s.att=next;$('saved').textContent='출석 저장됨 '+hm()}else $('saved').textContent='출석 저장 안 됨: '+((r&&(r.error||r.reason||r.message))||'');draw()}
function groups(){const m=[];S.forEach(s=>{const g=s.tc.grp||'';let b=m.find(x=>x.g===g);if(!b){b={g:g,L:[]};m.push(b)}b.L.push(s)});return m.sort((a,b)=>(a.g?0:1)-(b.g?0:1)||a.g.localeCompare(b.g,'ko',{numeric:true}))}
function draw(){if(!S.length){$('grid').innerHTML='<p class="kz-muted" style="grid-column:1/-1">'+(SLOTS.length?'이 시간에 개인 수업 학생이 없습니다.':'오늘 개인 수업이 없습니다. 위 상자에서 다른 시간을 고를 수 있습니다.')+'</p>';return}
 let h='<div class="kz-map-corner" aria-hidden="true"></div><div class="kz-map-head"><h3>오늘 수업 목표</h3><p>학생 · 선생님 · 단원</p></div><div class="kz-map-head"><h3>과제 현황</h3></div><div class="kz-map-head"><h3>과제 피드백</h3></div><div class="kz-map-head kz-map-now kz-class-head-left"><h3>학생마다 다른 활동</h3><p>못 한 과제 진행 · 시험 · 빈틈 보완 피드백 · 빈틈 보완 활동 → 정리</p></div>';
 const G=groups(),any=G.some(b=>b.g);G.forEach(b=>{if(any)h+='<div class="kz-class-group">'+(b.g?E(b.g):'그룹 없는 학생')+' <span>'+b.L.length+'명</span>'+(b.g?'<button class="kz-btn kz-btn-ghost kz-btn-sm" data-ga="'+E(b.g)+'">이 그룹에 활동 한 번에 넣기</button>':'')+'</div>';b.L.forEach(s=>{h+=rowH(s)})});
 $('grid').innerHTML=h;$('mk').disabled=Object.keys(pick).filter(k=>pick[k]).length<2}
const timers={};function saveNow(s){clearTimeout(timers[s.sid]);return rpc('gz2_lesson_sheet_save',{p_sid:s.sid,p_date:DATE,p:{tc:Object.assign({},s.tc,{slot:SLOT.st,teacher:SLOT.t,at:new Date().toISOString()})}})}
function save(s){s.msg='';$('saved').textContent='저장 중…';clearTimeout(timers[s.sid]);timers[s.sid]=setTimeout(async()=>{const r=await saveNow(s);$('saved').textContent=(r&&r.ok)?'저장됨 '+hm():'저장 안 됨: '+((r&&(r.reason||r.message))||'')},500)}
function by(sid){return S.find(s=>s.sid===+sid)}
function tabs(a,on,key){return '<div class="kz-tabs" role="tablist" data-tabs="'+key+'">'+a.map(u=>'<button class="kz-tab" role="tab" aria-selected="'+(u===on)+'">'+E(u)+'</button>').join('')+'</div>'}
function step(n,label,body){return '<div class="kz-class-step"><span class="kz-class-num">'+n+'</span><div><label class="kz-label">'+label+'</label>'+body+'</div></div>'}
function selUnits(s){if(Array.isArray(s.tc.units)&&s.tc.units.length)return s.tc.units;return s.tc.unit_id?[{id:s.tc.unit_id,title:s.tc.unit}]:[]}
function doneUnits(s){return Object.keys((s.mo&&s.mo.done)||{}).filter(k=>!s.mo.last||s.mo.done[k]>s.mo.last).map(k=>/^\d+$/.test(k)?{id:+k,title:((s.courses||[]).find(c=>c.id===+k)||{}).title||''}:{id:null,title:k})}
function unitsOf(s,mo){const out=[],add=t=>{t=clean(t);if(t&&out.indexOf(t)<0)out.push(t)};(mo?doneUnits(s).concat(selUnits(s)):selUnits(s)).forEach(u=>{const c=(s.courses||[]).find(c=>c.id===u.id),w=(s.weeks||[]).find(w=>w.lecture_id===u.id);
  if(w)(w.items||[]).forEach(it=>add(it.title));else if(c&&c.work_title)add(c.work_title);else if(!u.id)add(u.title)});
 if(!out.length&&s.tc.unit&&!selUnits(s).length)add(s.tc.unit);return out}
function lecOf(s,unit){const u=selUnits(s).map(u=>(s.courses||[]).find(c=>c.id===u.id)).filter(Boolean).find(c=>clean(c.work_title)===unit);return u?u.id:null}
function endRow(x){return '<div class="kz-class-foot"><button class="kz-btn kz-btn-ghost kz-btn-sm" id="del" style="margin-right:auto">이 활동 빼기</button><label class="kz-class-opts"><input type="checkbox" id="pd"'+(x.d?' checked':'')+'> 끝</label><button class="kz-btn" id="sv">저장</button></div>'}
function panel(s,i){let h='',ti='';const who=grpAdd?E(grpAdd)+' '+S.filter(x=>x.tc.grp===grpAdd).length+'명':E(s.n);
 if(i==='add'){ti='활동 넣기';h='<div class="kz-class-opts">'+['hwgo','test','sfb','sup'].map(k=>'<button class="kz-btn kz-btn-outline" data-add="'+k+'">'+NM[k]+'</button>').join('')+'</div>'}
 else if(i==='end'){ti='정리';PAN={ud:selUnits(s).map(u=>!!u.done)};const rows=[['오늘 수업 목표',goalText(s),true],['과제 현황',s.tc.hw,!!s.tc.hw],['과제 피드백',s.tc.hwfb,!!s.tc.hwfb]].concat(s.tc.flow.map(x=>[x.t==='test'?'시험 · '+KD(x.kind):NM[x.t],x.t==='test'?[x.unit,x.name,x.score!=null?x.score+'/'+x.total:'',x.wrong?'틀린 번호 '+x.wrong:''].filter(Boolean).join(' · '):[x.v,x.note].filter(Boolean).join(' · '),x.d]));
  h=step(1,'오늘 한 것 (적은 대로 모여 나옵니다)','<div class="kz-table-wrap"><table class="kz-table kz-class-table"><thead><tr><th style="width:48px">차례</th><th style="width:180px">활동</th><th>내용</th><th style="width:96px">상태</th></tr></thead><tbody>'+rows.map((r,j)=>'<tr><td>'+(j+1)+'</td><td>'+E(r[0])+'</td><td>'+(r[1]?E(r[1]):'<span class="kz-muted">안 적음</span>')+'</td><td>'+(j===0?'':(r[2]?'<span class="kz-badge kz-badge-success">✓ 끝</span>':'<span class="kz-badge">하는 중</span>'))+'</td></tr>').join('')+'</tbody></table></div>')+step(2,'강좌 끝냄',endUnits(s))+step(3,'특이사항','<input class="kz-input" id="wn" value="'+E(s.tc.wrap.note)+'" placeholder="한 줄">')+step(4,'다음 주 과제','<input class="kz-input" id="wx" value="'+E(s.tc.wrap.next)+'" placeholder="예: STEP6 21~40번, 해설 강의 2편">')+'<p class="kz-muted" style="margin:0 0 8px">저장하면 학생 카드에도 적힙니다: 과제 현황(과제 이행률), 오늘 한 것, 특이사항, 다음 주 과제. 특이사항은 학부모 글에 들어가지 않습니다.</p>'+(s.msg?step(5,'학부모 수업 정리 글 (저절로 보내지 않습니다)','<textarea class="kz-input" id="pm" readonly style="width:100%;height:210px;line-height:1.6;padding:10px">'+E(s.msg)+'</textarea><div class="kz-class-opts" style="margin-top:8px"><button type="button" class="kz-btn kz-btn-outline kz-btn-sm" id="pmc">글 복사</button><span class="kz-muted" id="pmm">복사해서 카카오톡에 붙여 보냅니다.</span></div>'):'')}
 else if(i==='goal'){ti='오늘 수업 목표';const cs=s.courses||[];PAN={sel:selUnits(s).filter(u=>u.id).map(u=>u.id)};
  h=step(1,s.pre&&s.pre.goal?'학생이 쓴 목표 (학생 화면에서 '+E(s.pre.at)+'에 보냄)':'학생이 쓴 목표'+(s.wgoal?' (오늘 보낸 것은 아직 없어 이번 주 목표를 보입니다)':''),'<input class="kz-input" id="gs" value="'+E(s.tc.sg||s.goal||'')+'" placeholder="학생이 아직 안 적었습니다. 물어보고 적습니다">')+step(2,'선생님이 더하는 목표 (저장하면 학생 화면 「오늘 수업」에 보입니다)','<input class="kz-input" id="gt" value="'+E(s.tc.tg)+'" placeholder="오늘 끝나면 무엇을 할 수 있어야 하는지">')
  +step(3,'오늘 정리할 단원 (이 학생이 수강신청한 강좌 '+cs.length+'개 · 여러 개 고를 수 있습니다)',(cs.length?'<div class="kz-class-list">'+cs.map(c=>'<button type="button" class="kz-btn kz-btn-outline kz-btn-sm" data-cu="'+c.id+'" aria-pressed="'+(PAN.sel.indexOf(c.id)>=0)+'">'+E(c.title)+' <span class="kz-muted">'+E(c.group)+(c.done?' · '+c.done+'단계 끝냄':'')+'</span></button>').join('')+'</div>':'<p class="kz-muted">수강신청한 강좌가 없습니다.</p>')+'<div class="kz-class-opts"><button type="button" class="kz-btn kz-btn-outline kz-btn-sm" data-enroll="'+s.sid+'">새 수강신청 (강좌 배정) ›</button><input class="kz-input" id="gu" style="width:300px" value="'+E(selUnits(s).filter(u=>!u.id).map(u=>u.title).join(', ')||(selUnits(s).length?'':s.tc.unit||''))+'" placeholder="목록에 없는 단원 적기"></div>')}
 else if(i==='hw'){ti='과제';PAN={hw:s.tc.hw};h=step(1,'과제 현황',tabs(HW,s.tc.hw,'hwv'))+step(2,'과제 피드백','<input class="kz-input" id="hf" value="'+E(s.tc.hwfb)+'" placeholder="과제를 보고 학생에게 한 말">')}
 else if(s.tc.flow[i].t==='sup'){const x=s.tc.flow[i];ti='빈틈 보완 활동';PAN={kind:x.v||''};h=step(1,'활동 종류','<div class="kz-class-opts">'+tabs(KINDS,x.v||'','supk')+'<input class="kz-input" id="nk" style="width:200px" placeholder="+ 종류 추가"></div>')+step(2,'활동 내용','<input class="kz-input" id="sn" value="'+E(x.note||'')+'" placeholder="무엇을 어디까지 하는지 (예: 3 · 7번 선지마다 틀린 까닭 한 줄)">')+endRow(x)}
 else if(s.tc.flow[i].t!=='test'){const x=s.tc.flow[i];ti=NM[x.t];h=step(1,x.t==='sfb'?'피드백 내용':'진행할 과제','<input class="kz-input" id="fv" value="'+E(x.v||'')+'" placeholder="'+(x.t==='sfb'?'학생에게 한 말, 다음에 볼 것':'어느 과제를 어디까지')+'">')+endRow(x)}
 else{const x=s.tc.flow[i];ti='시험';const mo=x.kind==='월례평가',u=unitsOf(s,mo);TEST={kind:x.kind||'복습 평가',unit:x.unit||u[0]||'',id:x.id||null,name:x.name||''};
  h=step(1,'시험 종류',tabs(TK.map(KD),KD(TEST.kind),'kind')+'<span class="kz-muted" id="mi" style="margin-left:12px">'+(TEST.kind==='월례평가'?E(moText(s)):'')+'</span>')+step(2,'시험 단원'+(mo?' (지난 월례평가 뒤 끝낸 강좌에서 나온 것)':s.tc.unit?' (오늘 정리할 단원 '+(selUnits(s).length||1)+'개에서 나온 것)':''),(u.length?'':'<p class="kz-muted" style="margin:0 0 6px">「오늘 수업 목표」에서 오늘 정리할 단원을 고르면 그 단원의 시험 단원이 여기에 나옵니다.</p>')+'<div class="kz-class-opts">'+(u.length?tabs(u,TEST.unit,'tunit'):'')+'<input class="kz-input" id="tq" style="width:260px" value="'+(u.indexOf(TEST.unit)<0?E(TEST.unit):'')+'" placeholder="단원 · 작품 이름으로 찾기"><button class="kz-btn kz-btn-outline kz-btn-sm" id="tgo">찾기</button></div>')+step(3,'시험지와 이 학생의 시험 이력','<div id="tl" class="kz-muted">단원을 고르면 시험지가 나옵니다.</div>')+(x.id?step(4,'결과','<div class="kz-class-opts"><span class="kz-muted">맞은 수</span><input class="kz-input" id="ts" style="width:80px" inputmode="numeric" value="'+(x.score!=null?x.score:'')+'"><span class="kz-muted">/</span><input class="kz-input" id="tt" style="width:80px" inputmode="numeric" value="'+(x.total!=null?x.total:'')+'"><span class="kz-muted">틀린 번호</span><input class="kz-input" id="tw" style="width:260px" value="'+E(x.wrong||'')+'" placeholder="예: 3, 7, 9"></div><span class="kz-muted">'+(x.auto?'학생이 '+E(x.at||'')+'에 낸 온라인 답안지에서 들어온 값입니다.':'학생 화면 「오늘 수업」에 이 시험지의 답안지가 열려 있습니다. 학생이 내면 맞은 수와 틀린 번호가 1분 안에 들어옵니다.')+'</span>'):'')+endRow(x)}
 $('pn').hidden=false;$('pn').innerHTML='<div class="kz-card-head" style="display:flex;align-items:center;justify-content:space-between;padding-top:16px"><h2 class="kz-card-title">'+who+' · '+ti+'</h2><button class="kz-btn kz-btn-ghost kz-btn-sm" id="cl">닫기</button></div><div class="kz-card-body">'+h+((i==='add'||typeof i==='number')?'':'<div class="kz-class-foot"><button class="kz-btn" id="sv">저장</button></div>')+'</div>';
 if(typeof i==='number'&&s.tc.flow[i].t==='test'&&TEST.unit)loadTests(s)}
function hist(s,id){const L=(s.sheets||[]).filter(z=>z.test_id===id);if(!L.length)return '';const z=L[0];return '<span class="kz-badge kz-badge-secondary">'+E(String(z.date||'').slice(5))+' · '+(z.correct_n!=null?z.correct_n+'/'+z.total_n:'채점 전')+(z.wrong&&z.wrong.length?' · 틀린 '+E([].concat(z.wrong).join(', ')):'')+(L.length>1?' · '+L.length+'번 봄':'')+'</span>'}
function reqBtn(txt){return '<span class="kz-muted">필요한 날</span><input class="kz-input" type="date" id="rqd" style="width:160px" min="'+DATE+'"><button class="kz-btn kz-btn-outline kz-btn-sm" id="rq">'+txt+'</button>'}
async function loadTests(s){const el=$('tl');if(!el)return;el.textContent='찾는 중입니다.';const r=await rpc('gz2_review_tests_search',{p_q:TEST.unit,p_grade:null});const L=Array.isArray(r)?r:[];
 const av=L.length?await rpc('gz2_tc_test_avg',{p_ids:L.slice(0,12).map(t=>t.id)}):null,AV={};((av&&av.rows)||[]).forEach(z=>{AV[z.id]=z});if(!$('tl'))return;
 const key=clean(TEST.unit),HS=(s.sheets||[]).filter(z=>key&&String(z.label||'').indexOf(key)>=0),ids=L.map(t=>t.id),other=HS.filter(z=>ids.indexOf(z.test_id)<0);
 let h='';if(!L.length)h='<div class="kz-class-opts"><span class="kz-muted">「'+E(TEST.unit)+'」으로 등록된 시험지가 없습니다.</span>'+reqBtn('이 단원 '+E(KD(TEST.kind))+' 시험지 신청')+'</div>';
 else h='<div class="kz-table-wrap"><table class="kz-table kz-class-table"><thead><tr><th>시험지</th><th style="width:70px">문항</th><th style="width:150px">본 학생 평균</th><th style="width:230px">이 학생이 본 기록</th><th style="width:380px"></th></tr></thead><tbody>'+L.slice(0,12).map(t=>'<tr><td>'+E(t.name||t.title||'')+(t.id===TEST.id?' <span class="kz-badge">고름</span>':'')+'</td><td>'+(t.n?t.n+'문항':'')+'</td><td>'+(AV[t.id]?'<b>'+AV[t.id].avg+'%</b> <span class="kz-muted">· '+AV[t.id].n+'명</span>':'<span class="kz-muted">아직 본 학생 없음</span>')+'</td><td>'+(hist(s,t.id)||'<span class="kz-muted">안 봄</span>')+'</td><td><div class="kz-class-opts"><button class="kz-btn kz-btn-outline kz-btn-sm" data-big="'+t.id+'" data-nm="'+E(t.name||t.title||'')+'">시험지 크게 · 출력</button><button class="kz-btn kz-btn-outline kz-btn-sm" data-ans="'+t.id+'" data-nm="'+E(t.name||t.title||'')+'">해설지 크게</button><button class="kz-btn kz-btn-outline kz-btn-sm" data-pk="'+t.id+'" data-nm="'+E(t.name||t.title||'')+'" data-n="'+(t.n||'')+'">고름</button></div></td></tr>').join('')+'</tbody></table></div>'+(L.length>12?'<span class="kz-muted">'+L.length+'개 가운데 12개만 보입니다. 이름을 더 적어 좁히십시오.</span>':'')+'<div class="kz-class-opts" style="margin-top:8px"><span class="kz-muted">맞는 시험지가 없으면</span>'+reqBtn('이 단원 '+E(KD(TEST.kind))+' 시험지 신청')+'</div>';
 if(other.length)h+='<p class="kz-muted" style="margin:8px 0 0">이 단원에서 본 다른 시험: '+other.slice(0,5).map(z=>E(String(z.date||'').slice(5)+' '+z.label+' '+(z.correct_n!=null?z.correct_n+'/'+z.total_n:''))).join(' · ')+'</p>';
 el.className='';el.innerHTML=h}
async function big(id,nm,ans){$('ot').textContent=nm+(ans?' · 해설지':'');$('of').srcdoc='<p style="font-family:sans-serif;padding:24px">불러오는 중입니다.</p>';$('ov').className='on';const r=await rpc(ans?'gz2_tc_answer_html':'gz2_review_print_html',{p_id:+id});const html=typeof r==='string'?r:(r&&(r.html||r.content_html))||'';$('of').srcdoc=html?'<meta charset="utf-8"><style>body{zoom:1.35;margin:14px 22px}</style>'+html:'<p style="font-family:sans-serif;padding:24px">'+(ans?'이 시험지에 이어진 해설지가 아직 없습니다.':'이 시험지는 시험지 글이 등록되어 있지 않습니다. 번호와 정답만 있는 시험지입니다.')+'</p>'}
function addAct(k,list){list.forEach(s=>{s.tc.flow.forEach(x=>{if(x.t!=='test')x.d=true});s.tc.flow.push(k==='test'?{t:'test',kind:'복습 평가',unit:'',id:null,name:'',d:false}:{t:k,v:'',d:false});save(s)})}
document.addEventListener('change',e=>{const d=e.target.dataset;if(d.pick){pick[d.pick]=e.target.checked;$('mk').disabled=Object.keys(pick).filter(k=>pick[k]).length<2;return}
 if(e.target.id==='slot'){pickSlot(+e.target.value);return}
 if(e.target.id==='tch'){setTeacher(e.target.value,null);return}
 if(!d.ed)return;const p=d.ed.split('|'),s=by(p[0]);let v=e.target.value;
 if(p[1]==='hw')s.tc.hw=v;
 save(s);draw()});
async function finish(s,b){b.disabled=true;b.textContent='저장하는 중…';$('saved').textContent='저장 중…';const r=await saveNow(s);let why='';if(!(r&&r.ok))why=(r&&(r.reason||r.message))||'';else{const c=await rpc('gz2_tc_finish',{p_sid:s.sid,p_date:DATE});if(!(c&&c.ok))why='학생 카드: '+((c&&(c.reason||c.message))||'')}
 if(why){$('saved').textContent='저장 안 됨: '+why;b.disabled=false;b.textContent='저장';return}
 $('saved').textContent='학생 카드까지 저장됨 '+hm();s.fin=hm();const [m,cx]=await Promise.all([rpc('gz2_lesson_msg',{p_sid:s.sid,p_date:DATE}),rpc('gz2_tc_context',{p_sid:s.sid})]);if(cx&&cx.monthly)s.mo=cx.monthly;s.msg=(m&&m.ok&&m.text)||'';draw();if(cur&&cur[0]===s.sid&&cur[1]==='end'){panel(s,'end');if($('pm'))$('pm').scrollIntoView({block:'center'})}}
function confirmDel(b){if(b.dataset.sure)return true;b.dataset.sure='1';b.textContent='한 번 더 누르면 뺍니다';return false}
document.addEventListener('click',e=>{const t=e.target,d=t.dataset;
 if(d.ud){const j=+d.ud;PAN.ud[j]=!PAN.ud[j];t.setAttribute('aria-pressed',String(PAN.ud[j]));t.textContent=t.textContent.replace(/ · (✓ )?끝냄$/,'')+(PAN.ud[j]?' · ✓ 끝냄':' · 끝냄');return}
 if(d.mo){const s0=by(d.mo);s0.tc.flow.push({t:'test',kind:'월례평가',unit:'',id:null,name:'',d:false});save(s0);cur=[s0.sid,s0.tc.flow.length-1];draw();panel(s0,cur[1]);return}
 if(d.att){setAtt(by(d.att),t);return}
 if(d.coach){try{parent.postMessage({gz:'open_coach',sid:+d.coach},'*')}catch(_){}return}
 if(t.id==='back'){try{parent.postMessage({gmap2:'open',f:'orp2_director.html'},'*')}catch(_){}return}
 if(t.id==='ovc'){$('ov').className='';return}if(t.id==='ovp'){try{$('of').contentWindow.print()}catch(_){}return}
 if(t.id==='cl'){$('pn').hidden=true;cur=null;grpAdd=null;draw();return}
 if(t.id==='mk'){const ids=Object.keys(pick).filter(k=>pick[k]);let n=1;const used=S.map(s=>s.tc.grp);while(used.indexOf('그룹 '+n)>=0)n++;ids.forEach(id=>{const s=by(id);s.tc.grp='그룹 '+n;save(s)});pick={};draw();return}
 if(t.id==='ung'){S.forEach(s=>{if(s.tc.grp){s.tc.grp='';save(s)}});draw();return}
 if(d.ga!==undefined){grpAdd=d.ga;cur=null;draw();panel(S.find(s=>s.tc.grp===grpAdd),'add');return}
 if(d.add){const L=grpAdd?S.filter(s=>s.tc.grp===grpAdd):[by(cur[0])];addAct(d.add,L);const s0=L[0],i0=s0.tc.flow.length-1;grpAdd=null;if(L.length===1){cur=[s0.sid,i0];draw();panel(s0,i0)}else{cur=null;$('pn').hidden=true;draw()}return}
 if(t.getAttribute&&t.getAttribute('role')==='tab'){const k=t.parentNode.dataset.tabs;[].forEach.call(t.parentNode.children,c=>c.setAttribute('aria-selected','false'));t.setAttribute('aria-selected','true');if(k==='kind'){TEST.kind=KV(t.textContent);const s0=by(cur[0]),x0=s0.tc.flow[cur[1]];if(!x0.id&&(x0.kind==='월례평가')!==(TEST.kind==='월례평가')){x0.kind=TEST.kind;x0.unit='';save(s0);draw();panel(s0,cur[1]);return}if($('mi'))$('mi').textContent=TEST.kind==='월례평가'?moText(s0):''}if(k==='tunit'){TEST.unit=t.textContent;if($('tq'))$('tq').value='';loadTests(by(cur[0]))}if(k==='supk'){PAN.kind=t.textContent;if($('nk'))$('nk').value=''}if(k==='hwv')PAN.hw=t.textContent;return}
 if(d.cu){const s0=by(cur[0]),c=(s0.courses||[]).find(c=>c.id===+d.cu);const k=PAN.sel.indexOf(c.id);if(k>=0)PAN.sel.splice(k,1);else PAN.sel.push(c.id);t.setAttribute('aria-pressed',String(k<0));return}
 if(d.enroll){try{sessionStorage.setItem('gz_open_coach',String(d.enroll))}catch(_){}try{parent.postMessage({gmap2:'open',f:'gmap2_shell.html'},'*')}catch(_){}return}
 if(t.id==='del'){const s0=by(cur[0]);if(confirmDel(t)){s0.tc.flow.splice(cur[1],1);save(s0);cur=null;$('pn').hidden=true;draw()}return}
 if(t.id==='rq'){if(!TEST.unit)return;const s0=by(cur[0]);if(!t.dataset.sure){t.dataset.sure='1';t.textContent='한 번 더 누르면 본점 접수함에 신청됩니다';return}t.disabled=true;t.textContent='신청하는 중…';
  rpc('gz2_content_req',{p:{kind:'SPARK',lecture_id:lecOf(s0,TEST.unit),label:TEST.unit+' ('+KD(TEST.kind)+' 시험지 · 오늘 수업에서 신청)'+(($('rqd')&&$('rqd').value)?' · 필요한 날 '+$('rqd').value.slice(5):''),sid:s0.sid}}).then(r=>{t.textContent=(r&&r.ok)?(r.dup?'이미 접수된 신청에 이름을 올렸습니다 (접수 '+r.id+')':'접수했습니다 (접수 '+r.id+')'):'신청 안 됨: '+((r&&(r.reason||r.message))||'');if(r&&r.ok){const x=s0.tc.flow[cur[1]];if(x){x.req=r.id;x.unit=TEST.unit;x.kind=TEST.kind;save(s0)}}});return}
 if(t.id==='pmc'){const s0=by(cur[0]);navigator.clipboard.writeText(s0.msg).then(()=>{$('pmm').textContent='복사했습니다.';rpc('gz2_lesson_sheet_save',{p_sid:s0.sid,p_date:DATE,p:{msg_at:new Date().toISOString(),msg_copied:true}})}).catch(()=>{$('pm').select();$('pmm').textContent='자동 복사가 막혀 있습니다. 선택된 글을 직접 복사해 주십시오.'});return}
 if(t.id==='tgo'){const v=($('tq').value||'').trim();if(v){TEST.unit=v;loadTests(by(cur[0]))}return}
 if(d.big){big(d.big,d.nm);return}
 if(d.ans){big(d.ans,d.nm,true);return}
 if(d.pk){const s=by(cur[0]),x=s.tc.flow[cur[1]];Object.assign(x,{id:+d.pk,name:d.nm,kind:TEST.kind,unit:TEST.unit},x.id===+d.pk?{}:{total:+d.n||null,score:null,wrong:'',auto:false,at:'',d:false});takeSheets(s);TEST.id=+d.pk;save(s);draw();panel(s,cur[1]);return}
 if(t.id==='sv'){const s=by(cur[0]),i=cur[1];if(i==='goal'){s.tc.sg=($('gs').value||'').trim();if(s.tc.sg===(s.goal||''))s.tc.sg='';s.tc.tg=($('gt').value||'').trim();const free=($('gu').value||'').trim(),U=PAN.sel.map(id=>{const c=(s.courses||[]).find(c=>c.id===id);return {id:id,title:c?c.title:''}});if(free)U.push({id:null,title:free});const was=selUnits(s).filter(u=>u.done).map(uKey);U.forEach(u=>{if(was.indexOf(uKey(u))>=0)u.done=true});s.tc.units=U;s.tc.unit=U.map(u=>u.title).join(' · ');s.tc.unit_id=(U[0]&&U[0].id)||null}
  else if(i==='hw'){s.tc.hw=PAN.hw||'';s.tc.hwfb=($('hf').value||'').trim()}
  else if(i==='end'){if(selUnits(s).length)s.tc.units=selUnits(s).map((u,j)=>Object.assign({},u,{done:!!(PAN.ud&&PAN.ud[j])}));s.tc.wrap={note:($('wn').value||'').trim(),next:($('wx').value||'').trim()};s.tc.flow.forEach(x=>{if(x.t!=='test'||x.score!=null)x.d=true});finish(s,t);return}
  else{const x=s.tc.flow[i];if(x.t==='test'){x.kind=TEST.kind;x.unit=TEST.unit;if($('ts')){const a=$('ts').value.trim(),b=$('tt').value.trim();if(a!==''||!x.auto){x.score=a===''?null:+a;x.total=b===''?null:+b;x.wrong=($('tw').value||'').trim()}}x.d=$('pd').checked||x.score!=null}
   else if(x.t==='sup'){const nk=($('nk').value||'').trim();if(nk&&KINDS.indexOf(nk)<0){KINDS.push(nk);loadKinds(nk)}x.v=nk||PAN.kind||'';x.note=($('sn').value||'').trim();x.d=$('pd').checked}
   else{x.v=($('fv').value||'').trim();x.d=$('pd').checked}}
  save(s);cur=null;$('pn').hidden=true;draw();return}
 const b=t.closest&&t.closest('[data-i]');if(b){const s=by(b.dataset.sid),i=/^\d+$/.test(b.dataset.i)?+b.dataset.i:b.dataset.i;grpAdd=null;cur=[s.sid,i];draw();panel(s,i)}});
async function loadStudent(s){const [ls,g,cx,cw]=await Promise.all([rpc('gz2_lesson_sheet_get',{p_sid:s.sid,p_date:DATE}),rpc('gz2_goal_get',{p_sid:s.sid}),rpc('gz2_tc_context',{p_sid:s.sid}),rpc('gz2_course_weeks',{p_sid:s.sid})]);s.courses=(cx&&cx.courses)||[];s.sheets=(cx&&cx.sheets)||[];s.weeks=(cw&&cw.weeks)||[];
 const data=(ls&&ls.data)||{};s.tc=Object.assign(blank(),data.tc||{});s.tc.flow=Array.isArray(s.tc.flow)?s.tc.flow:[];s.tc.wrap=Object.assign({note:'',next:''},s.tc.wrap||{});
 const wg=g&&Array.isArray(g.week_goals)&&g.week_goals.length?g.week_goals[0]:null;s.wgoal=(wg&&(typeof wg==='string'?wg:(wg.text||wg.title||wg.goal)))||(g&&g.title)||'';s.pre=(cx&&cx.pre)||null;s.mo=(cx&&cx.monthly)||{n:0,done:{}};s.goal=(s.pre&&s.pre.goal)||s.wgoal;
 if(takeSheets(s))save(s)}
function takeSheets(s){let n=0;s.tc.flow.forEach(x=>{if(x.t!=='test'||!x.id||x.score!=null)return;const z=(s.sheets||[]).find(z=>z.test_id===x.id&&z.date===DATE&&z.correct_n!=null);if(z){x.score=z.correct_n;x.total=z.total_n;x.wrong=[].concat(z.wrong||[]).join(', ');x.at=z.at||'';x.d=true;x.auto=true;n++}});return n}
async function poll(){if(document.hidden||!SLOT)return;const L=S.filter(s=>!(s.pre&&s.pre.goal)||s.tc.flow.some(x=>x.t==='test'&&x.id&&x.score==null));if(!L.length)return;let ch=false;const slot=SLOT;
 const A=await rpc('gz_att_day',{p_date:DATE});await Promise.all(L.map(async s=>{const cx=await rpc('gz2_tc_context',{p_sid:s.sid});if(!cx||!cx.ok||slot!==SLOT)return;s.sheets=cx.sheets||[];if(cx.pre&&cx.pre.goal&&!(s.pre&&s.pre.goal)){s.pre=cx.pre;s.goal=cx.pre.goal;ch=true}if(takeSheets(s)){save(s);ch=true}}));
 if(slot!==SLOT)return;if(A&&!A.code)S.forEach(s=>{const a=attOf(A,s);if(a!==(s.att||'')){s.att=a;ch=true}});if(ch&&!(document.activeElement&&document.activeElement.dataset&&document.activeElement.dataset.ed))draw()}
function uKey(u){return String(u.id||u.title)}
function moText(s){const m=s.mo||{};return '끝낸 강좌 '+(m.n||0)+'개 (4개마다 봄) · 지난 월례평가 '+(m.last||'없음')+(m.exam?' · 지금은 내신 기간('+m.exam+')이라 보지 않음':'')+(m.due?' · 볼 때가 됨':'')}
function endUnits(s){const U=selUnits(s),D=(s.mo&&s.mo.done)||{};if(!U.length)return '<p class="kz-muted" style="margin:0">「오늘 수업 목표」에서 오늘 정리할 단원을 고르면 여기에 나옵니다.</p>';
 return '<div class="kz-class-list">'+U.map((u,j)=>{const d=D[uKey(u)],old=d&&d!==DATE;return '<button type="button" class="kz-btn kz-btn-outline kz-btn-sm" data-ud="'+j+'" aria-pressed="'+(!!u.done||!!old)+'"'+(old?' disabled':'')+'>'+E(u.title)+(old?' · '+d.slice(5)+'에 끝냄':(u.done?' · ✓ 끝냄':' · 끝냄'))+'</button>'}).join('')+'</div><p class="kz-muted" style="margin:6px 0 0">다 끝난 강좌만 누릅니다. '+E(moText(s))+'</p>'}
function attOf(A,s){return A[s.sid+'@'+SLOT.st]||''}
async function pickSlot(i){SLOT=SLOTS[i];if(!SLOT){S=[];draw();return}try{sessionStorage.setItem('gz_today_class',JSON.stringify({d:SLOT.d,st:SLOT.st,t:SLOT.t}))}catch(_){}
 $('sub').textContent=DN[SLOT.d-1]+'요일 '+SLOT.st+' 개인 수업 · '+SLOT.t+' · '+SLOT.L.length+'명'+(SLOT.d!==DOW?' · 오늘('+DN[DOW-1]+'요일) 수업이 아닙니다. 기록은 오늘 날짜('+DATE+')로 적힙니다':'');
 S=SLOT.L.map(x=>({sid:+x.sid,n:x.n,gr:x.gr||'',sch:x.sch||'',goal:'',units:[],tc:blank()}));pick={};cur=null;$('pn').hidden=true;$('grid').innerHTML='<p class="kz-muted" style="grid-column:1/-1">학생 '+S.length+'명의 기록을 불러오는 중입니다.</p>';tick();const sl=SLOT,[A]=await Promise.all([rpc('gz_att_day',{p_date:DATE})].concat(S.map(loadStudent)));if(sl!==SLOT)return;if(A&&!A.code)S.forEach(s=>{s.att=attOf(A,s)});draw()}
async function loadKinds(add){const r=await rpc('gz2_tc_kinds',{p_add:add||null});if(r&&r.ok)(r.kinds||[]).forEach(k=>{if(KINDS.indexOf(k)<0)KINDS.push(k)})}
async function init(){if(!auth()){$('grid').innerHTML='<p class="kz-muted" style="grid-column:1/-1">G-MAP 2.0에 로그인한 화면 안에서 열어 주십시오.</p>';return}
 let inHost=false;try{inHost=window.parent&&window.parent!==window}catch(_){}
 if(inHost)$('back').style.display='none';let own=[];try{own=JSON.parse(localStorage.getItem('gz_tc_kinds')||'[]')}catch(_){}loadKinds('').then(async()=>{for(const k of own)await loadKinds(k);try{localStorage.removeItem('gz_tc_kinds')}catch(_){}});TT=await rpc('gz_tt_data',{});const solo=(TT&&TT.solo)||[];if(!solo.length){$('grid').innerHTML='<p class="kz-muted" style="grid-column:1/-1">시간표를 불러오지 못했습니다.'+E((TT&&(TT.reason||TT.message))||'')+'</p>';return}
 const ok=x=>(!x.ef||DATE>=x.ef)&&(!x.eto||DATE<=x.eto)&&x.sid,m={};solo.filter(ok).forEach(x=>{const st=String(x.st).slice(0,5),k=x.d+'|'+st+'|'+x.t;if(!m[k])m[k]={d:x.d,st:st,en:String(x.en||'').slice(0,5),t:x.t,L:[]};m[k].L.push(x);if(String(x.en||'').slice(0,5)>m[k].en)m[k].en=String(x.en||'').slice(0,5)});
 const me=String(ME.name||''),mine=s=>me&&s.t&&(me.includes(s.t)||s.t.includes(me));
 ALL=Object.values(m);ALL.forEach(s=>s.L.sort((a,b)=>String(a.n).localeCompare(String(b.n),'ko')));
 let want=null;try{want=JSON.parse(sessionStorage.getItem('gz_today_class')||'null')}catch(_){}
 const names=[...new Set(ALL.map(s=>s.t))].sort((a,b)=>a.localeCompare(b,'ko')),mineName=names.find(n=>me&&(me.includes(n)||n.includes(me)))||'';
 if(BOSS){$('tch').hidden=false;$('tch').innerHTML=names.map(n=>'<option'+(n===mineName?' value="'+E(n)+'">'+E(n)+' (나)':' value="'+E(n)+'">'+E(n))+'</option>').join('');await setTeacher((want&&names.indexOf(want.t)>=0&&want.t)||mineName||names[0]||'',want)}
 else{if(!mineName){$('slot').hidden=true;$('grid').innerHTML='<p class="kz-muted" style="grid-column:1/-1">시간표에 '+E(me||'로그인한 선생님')+' 선생님의 개인 수업이 없습니다.</p>';return}await setTeacher(mineName,want)}
 setInterval(tick,30000);setInterval(poll,60000);document.addEventListener('visibilitychange',()=>{if(!document.hidden)poll()})}
async function setTeacher(name,want){TCH=name;if(BOSS)$('tch').value=name;
 SLOTS=ALL.filter(s=>s.t===name).sort((a,b)=>((a.d===DOW?0:1)-(b.d===DOW?0:1))||(a.d-b.d)||a.st.localeCompare(b.st));
 $('slot').innerHTML=SLOTS.map((s,i)=>'<option value="'+i+'">'+DN[s.d-1]+' '+s.st+' · '+s.L.length+'명'+(s.d===DOW?' (오늘)':'')+'</option>').join('');
 let i=want?SLOTS.findIndex(s=>s.d===want.d&&s.st===String(want.st).slice(0,5)):-1;
 if(i<0){const c=hm(),today=SLOTS.map((s,j)=>[s,j]).filter(a=>a[0].d===DOW);const live=today.find(a=>!a[0].en||a[0].en>c)||today[today.length-1];i=live?live[1]:0}
 $('slot').value=String(i);await pickSlot(i)}
init();
"""
JS=JS.replace('__URL__',URL_).replace('__KEY__',KEY)
H='<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>오늘 수업</title><link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/pretendard@1.3.9/dist/web/static/pretendard.min.css"><style>'+TOK+PARTS+CSS+'</style></head><body>'+BODY+'<script>'+JS+'</script></body></html>'
out=os.path.join(HERE,'..','..','today_class.html'); open(out,'w').write(H); print(len(H))
