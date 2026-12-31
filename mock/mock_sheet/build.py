# 「모의고사 분석지」 화면(mock_sheet.html)을 만든다. 국존 2026-12-31 19:36 「승인」(시안 4판 구성) · 19:42 「승인. 진행」. 채팅 627, 계획표 567번.
# 웹헤즈 디자인 공통 규격의 두 CSS(kz-tokens.css · kz-parts.css)는 고치지 않고 그대로 넣는다. 새 모양은 kz-mock- 로 시작한다.
import re,os
HERE=os.path.dirname(os.path.abspath(__file__));T=os.path.join(HERE,'..','today_class')
TOK=open(os.path.join(T,'kz-tokens.css')).read();PARTS=open(os.path.join(T,'kz-parts.css')).read();OWN=open(os.path.join(HERE,'mock.css')).read()
ORG=open(os.path.join(HERE,'..','..','orp2_director.html')).read()
URL_=re.search(r"const URL_='[^']*'",ORG).group(0);KEY=re.search(r"const KEY='[^']*'",ORG).group(0)
CSS=OWN+r"""
.kz-mock-pick{padding:12px 16px;display:grid;gap:10px}
.kz-mock-row{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
.kz-mock-row>label{width:44px;font-size:13px;font-weight:600;color:var(--kz-muted-text)}
.kz-mock-row input[type=text]{height:36px;border:1px solid var(--kz-line);border-radius:8px;padding:0 10px;font:inherit;font-size:14px;min-width:220px}
.kz-mock-list{display:flex;gap:6px;flex-wrap:wrap;max-height:150px;overflow:auto}
.kz-mock-list .kz-btn{height:auto;min-height:32px;white-space:normal;text-align:left;line-height:1.3;padding:4px 10px}
.kz-mock-list .kz-btn[aria-pressed="true"]{background:var(--jc-color-navy);color:var(--jc-color-text-inverse);border-color:var(--jc-color-navy)}
.kz-mock-ans{display:grid;grid-template-columns:repeat(auto-fill,minmax(104px,1fr));gap:6px;padding:0 16px 12px}
.kz-mock-ans label{display:flex;align-items:center;gap:6px;border:1px solid var(--kz-line);border-radius:8px;padding:3px 8px;font-size:13px;font-variant-numeric:tabular-nums}
.kz-mock-ans label.w{border-color:var(--jc-color-danger);background:var(--jc-color-danger-bg)}
.kz-mock-ans select{border:0;background:transparent;font:inherit;font-size:13px;flex:1;min-width:0;height:28px}
.kz-mock-chips{padding:12px 16px 4px;display:flex;gap:6px;flex-wrap:wrap}
.kz-mock-gap{height:10px}
.kz-ui [hidden]{display:none!important}
.kz-mock-list .kz-btn[aria-pressed="true"] .kz-muted{color:inherit;opacity:.8}
"""
BODY=r"""
<div class="kz-ui"><div class="kz-mock-wrap">
<div class="kz-mock-top"><div><h1 class="kz-page-title" style="margin:0">모의고사 분석지</h1><p class="kz-page-sub" style="margin:4px 0 0">영역별 성취, 오답 사고 패턴, 틀린 문항 클리닉, 종합 진단을 차례로 봅니다.</p></div>
<div class="noprint" style="display:flex;gap:8px"><button class="kz-btn kz-btn-outline" id="back" hidden>← 오거나이저</button><button class="kz-btn" id="print" hidden>인쇄</button></div></div>
<div class="kz-card noprint" id="pick" hidden><div class="kz-card-head"><h2 class="kz-card-title">학생과 시험 고르기</h2></div><div class="kz-mock-pick">
<div class="kz-mock-row"><label>학생</label><input type="text" id="sq" placeholder="이름"><button class="kz-btn kz-btn-outline kz-btn-sm" id="sgo">찾기</button><b id="sname"></b></div><div class="kz-mock-list" id="slist"></div>
<div class="kz-mock-row"><label>시험</label><input type="text" id="eq" placeholder="예: 2026년 10월 고3"><button class="kz-btn kz-btn-outline kz-btn-sm" id="ego">찾기</button><b id="ename"></b></div><div class="kz-mock-list" id="elist"></div>
<div class="kz-mock-row" id="savedRow" hidden><label>기록</label><div class="kz-mock-list" id="saved"></div></div>
</div>
<div id="ansBox" hidden><div class="kz-card-head"><h2 class="kz-card-title">틀린 번호와 고른 답</h2></div><p class="kz-mock-note" style="padding-top:0">틀린 문항만 고른 번호를 고릅니다. 고른 번호를 모르면 「모름」을 고릅니다. 그대로 둔 문항은 맞힌 것으로 저장합니다.</p>
<div class="kz-mock-ans" id="ans"></div><div class="kz-mock-row" style="padding:0 16px 14px"><button class="kz-btn" id="save">저장하고 분석지 보기</button><span class="kz-mock-note" id="msg" style="padding:0"></span></div></div></div>
<div id="out"><p class="kz-mock-note" id="wait">불러오는 중입니다.</p></div>
</div></div>
"""
JS=r"""
%(URL)s;%(KEY)s;
const RPC_=URL_.replace(/\/?$/,'/').replace(/rest\/v1\/$/,'')+'rest/v1/rpc/';
const MS=window.__MS||null;/* 학생 화면에서 열 때: {sid,k,exam} */
const $=id=>document.getElementById(id),E=s=>String(s==null?'':s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function auth(){if(MS)return {apikey:KEY,Authorization:'Bearer '+KEY,'Content-Type':'application/json'};let j=null;try{if(window.parent&&window.parent!==window&&window.parent.__GZ_JWT)j=window.parent.__GZ_JWT;}catch(_){}j=j||window.__GZ_JWT||null;return j?{apikey:KEY,Authorization:'Bearer '+j,'Content-Type':'application/json'}:null}
async function rpc(fn,body){const h=auth();if(!h)return {ok:false,reason:'로그인이 필요합니다'};try{const r=await fetch(RPC_+fn,{method:'POST',headers:h,body:JSON.stringify(body||{})});const j=await r.json();return (j&&j.message&&j.ok===undefined)?{ok:false,reason:j.message}:j;}catch(e){return {ok:false,reason:String(e.message||e)}}}
let STU=null,EXAM=null,D=null;
const card=(t,inner,note)=>'<div class="kz-card"><div class="kz-card-head"><h2 class="kz-card-title">'+t+'</h2></div>'+inner+(note?'<div class="kz-mock-note">'+note+'</div>':'')+'</div>';
const tbl=(h,b)=>'<table class="kz-table kz-mock-t"><thead><tr>'+h.map(x=>'<th>'+x+'</th>').join('')+'</tr></thead><tbody>'+b+'</tbody></table>';
const bar=p=>'<td class="barc"><div class="bar"><i style="width:'+p+'%%"></i></div></td>';
const pct=(a,b)=>b?Math.round(a*100/b):0;
const GB={'최상':'kz-badge-danger','상':'kz-badge-warning','중':'kz-badge-secondary','하':'kz-badge-outline'};
const short=s=>String(s||'').replace(/\(\d{4}-\d{1,2}[^)]*\)\s*$/,'');
function render(d){
 D=d;const I=d.items||[],PW={};(d.passages||[]).forEach(p=>PW[p.w]=p);
 const any=I.some(x=>x.pick!=null||true)&&d.answered>0;
 if(!any){$('out').innerHTML='<p class="kz-mock-note">아직 이 학생의 답이 들어 있지 않습니다.</p>';$('print').hidden=true;return;}
 const mul=I.some(x=>x.rate>1||(x.o||[]).some(v=>v>1))?1:100,R=v=>v==null?null:Math.round(v*mul);
 I.forEach(x=>{x.ok=x.pick!=null&&String(x.pick)===String(x.ans);x.sc=x.score||0;});
 const wrong=I.filter(x=>!x.ok),tot=I.reduce((a,x)=>a+x.sc,0),got=I.reduce((a,x)=>a+(x.ok?x.sc:0),0);
 /* 지문 묶음 */
 const G=[],GM={};I.forEach(x=>{const k=x.w?('w'+x.w):('p'+(x.passage||x.q));let g=GM[k];if(!g){g=GM[k]={area:x.area,name:short(x.passage)||'-',p:x.w?PW[x.w]:null,n:0,ok:0,s:0,gs:0,wr:[]};G.push(g);}g.n++;g.s+=x.sc;if(x.ok){g.ok++;g.gs+=x.sc;}else g.wr.push(x.q);});
 const hasKar=G.some(g=>g.p&&g.p.grid),hasToc=G.some(g=>g.p&&g.p.toc);
 const tocLine=g=>!(g.p&&g.p.toc)?'<span class="psg">'+(g.p?'독본 지도에 아직 자리 없음':'')+'</span>':g.p.toc.map(t=>E(t.area)+' · '+E(t.major)+(t.minor?' '+E(t.minor):'')+' · '+(t.stage==null?'-':t.stage)+'단계 · 학습 순번 '+(t.order==null?'-':t.order)).join('<br>');
 let h='';
 /* 영역별 성취 */
 const AR=[],AM={};I.forEach(x=>{const k=x.area||'-';let a=AM[k];if(!a){a=AM[k]={k:k,n:0,ok:0,s:0,gs:0,ex:0,rn:0};AR.push(a);}a.n++;a.s+=x.sc;if(x.ok){a.ok++;a.gs+=x.sc;}if(x.rate!=null){a.ex+=x.sc*R(x.rate)/100;a.rn++;}});
 /* [국존 2026-12-31 20:15 「모의고사마다 kar 난이도가 다름 … 영역별 성취도만 가지고는 정말 거기가 약한지 알 수 없음」] 약한지는 득점률이 아니라 전국 평균(전국 정답률대로 맞혔을 때의 점수)과의 차이로 본다 */
 const hasEx=AR.every(a=>a.rn===a.n),df=v=>(v>0?'+':'')+(Math.round(v*10)/10),dcell=v=>'<td class="num '+(v<0?'lost':'')+'"><b>'+df(v)+'</b></td>';
 let t1=tbl(['영역','문항 수','맞힌 문항','득점','성취도',''].concat(hasEx?['전국 평균','전국 평균과의 차이']:[]),AR.map(a=>'<tr><td><b>'+E(a.k)+'</b></td><td class="num">'+a.n+'</td><td class="num">'+a.ok+'</td><td class="num">'+a.gs+' / '+a.s+'</td><td class="num"><b>'+pct(a.gs,a.s)+'%%</b></td>'+bar(pct(a.gs,a.s))+(hasEx?'<td class="num">'+(Math.round(a.ex*10)/10)+'</td>'+dcell(a.gs-a.ex):'')+'</tr>').join(''));
 t1+='<div class="kz-mock-gap"></div>'+tbl(['영역','지문'].concat(hasKar?['KAR 등급','Lv']:[]).concat(['맞힌 문항','득점','틀린 번호']).concat(hasKar||hasToc?['독본 지도 자리']:[]),G.map(g=>'<tr><td>'+E(g.area)+'</td><td class="psg" style="max-width:300px">'+E(g.name)+'</td>'+(hasKar?'<td class="num">'+(g.p&&g.p.grid?'<span class="kz-badge '+(GB[g.p.grid]||'')+'">'+E(g.p.grid)+'</span>':'')+'</td><td class="num">'+(g.p&&g.p.lv!=null?'Lv '+g.p.lv:'')+'</td>':'')+'<td class="num">'+g.ok+' / '+g.n+'</td><td class="num">'+g.gs+' / '+g.s+'</td><td class="num '+(g.wr.length?'lost':'')+'">'+g.wr.join(' · ')+'</td>'+(hasKar||hasToc?'<td style="font-size:12px">'+tocLine(g)+'</td>':'')+'</tr>').join(''));
 const GR={};let grRows='';
 if(hasKar){I.forEach(x=>{const p=x.w&&PW[x.w];if(!(p&&p.grid))return;const r=GR[p.grid]=GR[p.grid]||[0,0];r[0]++;if(x.ok)r[1]++;});
  grRows=['하','중','상','최상'].filter(k=>GR[k]).map(k=>'<tr><td><b>'+k+'</b></td><td class="num">'+GR[k][0]+'</td><td class="num">'+GR[k][1]+'</td><td class="num"><b>'+pct(GR[k][1],GR[k][0])+'%%</b></td>'+bar(pct(GR[k][1],GR[k][0]))+'</tr>').join('');
  t1+='<div class="kz-mock-gap"></div>'+tbl(['지문 KAR 등급','문항 수','맞힌 문항','성취도',''],grRows);}
 const KL=[],KM={};I.forEach(x=>{if(!x.kla)return;let k=KM[x.kla];if(!k){k=KM[x.kla]={k:x.kla,tip:x.kla_tip,o:x.kla_o||99,n:0,ok:0,r:0,rn:0};KL.push(k);}k.n++;if(x.ok)k.ok++;if(x.rate!=null){k.r+=R(x.rate);k.rn++;}});KL.sort((a,b)=>a.o-b.o);
 if(KL.length)t1+='<div class="kz-mock-gap"></div>'+tbl(['문항 유형','무엇을 묻는 문항인가','맞힌 문항','성취도','','전국 평균 정답률'],KL.map(k=>'<tr><td><b>'+E(k.k)+'</b></td><td class="psg">'+E(k.tip)+'</td><td class="num">'+k.ok+' / '+k.n+'</td><td class="num"><b>'+pct(k.ok,k.n)+'%%</b></td>'+bar(pct(k.ok,k.n))+'<td class="num">'+(k.rn?Math.round(k.r/k.rn)+'%%':'')+'</td></tr>').join(''));
 h+=card('영역별 성취',t1,(hasEx?'「전국 평균」은 전국 정답률대로 맞혔을 때 그 영역에서 받는 점수입니다. 시험마다 난이도가 달라서, 약한 영역은 성취도가 아니라 「전국 평균과의 차이」로 봅니다. ':'이 시험은 전국 정답률이 없어 성취도만 나옵니다. 성취도만으로는 약한 영역을 판정하지 않습니다. ')+(hasKar?'KAR 등급과 Lv는 지문이 읽기에 얼마나 어려운지를 잰 값입니다.':''));
 /* [국존 2026-12-31 20:03 「그 이전에 본 모의고사 성적과 비교」] 이 학생의 답이 들어 있는 모의고사를 시행 순으로 */
 const TR=d.trend||[],big=k=>/독서/.test(k)?'독서':/화작|언매|화법|작문|문법|매체/.test(k)?'화작 · 언매':'문학',BG=['독서','문학','화작 · 언매'];
 const trB=t=>{const o={};(t.areas||[]).forEach(a=>{const g=big(a.k||'');o[g]=o[g]||[0,0,0,true];o[g][0]+=a.gs;o[g][1]+=a.s;if(a.ex==null)o[g][3]=false;else o[g][2]+=a.ex;});return o;};
 let flow='',weakNote='';
 if(TR.length>=2){const tn=t=>short(t.name).replace(/\((화법과 작문|언어와 매체)\)/,'').trim(),lab=t=>t.y+'년 '+t.m+'월';
  const W=560,Hh=130,X=i=>50+i*(W-100)/(TR.length-1),Y=v=>Hh-26-(v/100)*(Hh-56);
  const exPts=TR.map((t,i)=>t.ex==null?null:X(i)+','+Y(t.ex*100/(t.total||100))).filter(Boolean);
  const svg='<svg viewBox="0 0 '+W+' '+Hh+'" style="width:100%%;max-width:'+W+'px;display:block;margin:8px 16px">'+(exPts.length>1?'<polyline fill="none" stroke="var(--kz-muted-text)" stroke-width="1.5" stroke-dasharray="5 4" points="'+exPts.join(' ')+'"/>':'')+'<polyline fill="none" stroke="var(--jc-color-navy)" stroke-width="2.5" points="'+TR.map((t,i)=>X(i)+','+Y(t.score*100/(t.total||100))).join(' ')+'"/>'+TR.map((t,i)=>(t.ex==null?'':'<circle cx="'+X(i)+'" cy="'+Y(t.ex*100/(t.total||100))+'" r="3" fill="var(--kz-muted-text)"/><text x="'+X(i)+'" y="'+(Y(t.ex*100/(t.total||100))+16)+'" text-anchor="middle" font-size="11" fill="var(--kz-muted-text)">전국 평균 '+t.ex+'</text>')+'<circle cx="'+X(i)+'" cy="'+Y(t.score*100/(t.total||100))+'" r="'+(t.cur?6:4)+'" fill="'+(t.cur?'var(--jc-color-orange)':'var(--jc-color-navy)')+'"/><text x="'+X(i)+'" y="'+(Y(t.score*100/(t.total||100))-10)+'" text-anchor="middle" font-size="13" font-weight="700" fill="var(--jc-color-navy)">'+t.score+'</text><text x="'+X(i)+'" y="'+(Hh-4)+'" text-anchor="middle" font-size="11" fill="var(--kz-muted-text)">'+lab(t)+'</text>').join('')+'</svg>';
  const gc=(o,g)=>!o[g]?'<td class="num">–</td>':o[g][3]?'<td class="num '+(o[g][0]-o[g][2]<0?'lost':'')+'">'+o[g][0]+' / '+o[g][1]+' · <b>'+df(o[g][0]-o[g][2])+'</b></td>':'<td class="num">'+o[g][0]+' / '+o[g][1]+' · <span class="psg">정답률 없음</span></td>';
  const rowsT=TR.map(t=>{const o=trB(t);return '<tr><td'+(t.cur?' class="cur"':'')+'>'+E(tn(t))+(t.cur?' (이번)':'')+'</td><td class="num"><b>'+t.score+'</b> / '+t.total+'</td><td class="num">'+(t.ex==null?'<span class="psg">정답률 없음</span>':t.ex)+'</td>'+(t.ex==null?'<td class="num">–</td>':dcell(t.score-t.ex))+BG.map(g=>gc(o,g)).join('')+'</tr>';}).join('');
  const cur=TR.find(t=>t.cur)||TR[TR.length-1],ak=(cur.areas||[]).map(a=>a.k),ord=AR.map(a=>a.k).filter(k=>ak.indexOf(k)>=0);
  const rowsA=ord.map(k=>'<tr><td><b>'+E(k)+'</b></td>'+TR.map(t=>{const a=(t.areas||[]).find(x=>x.k===k);return '<td class="num'+(t.cur?' cur':'')+(a&&a.ex!=null&&a.gs-a.ex<0?' lost':'')+'">'+(a?a.gs+' / '+a.s+(a.ex!=null?' · '+df(a.gs-a.ex):''):'–')+'</td>';}).join('')+'</tr>').join('');
  const GRD=['하','중','상','최상'].filter(g=>TR.some(t=>(t.kar||[]).some(k=>k.g===g)));
  const rowsK=GRD.map(g=>'<tr><td><b>'+g+'</b></td>'+TR.map(t=>{const k=(t.kar||[]).find(x=>x.g===g);return '<td class="num'+(t.cur?' cur':'')+'">'+(!t.kar_n?'<span class="psg">지문 KAR 없음</span>':k?k.ok+' / '+k.n+'문항 · '+pct(k.ok,k.n)+'%%'+(k.ex!=null?' · 전국 평균과 '+df(k.gs-k.ex):''):'–')+'</td>';}).join('')+'</tr>').join('');
  const noK=TR.filter(t=>!t.kar_n).map(lab),noR=TR.filter(t=>t.ex==null).map(lab);
  h+=card('지난 모의고사와 비교',svg+tbl(['시험','점수','전국 평균','전국 평균과의 차이'].concat(BG.map(g=>g+' (득점 · 차이)')),rowsT)+'<div class="kz-mock-gap"></div>'+tbl(['영역 (득점 · 전국 평균과의 차이)'].concat(TR.map(lab)),rowsA)+(GRD.length?'<div class="kz-mock-gap"></div>'+tbl(['지문 KAR 등급'].concat(TR.map(lab)),rowsK):''),'시험마다 난이도가 달라 점수와 성취도를 그대로 견주지 않습니다. 「전국 평균」은 전국 정답률대로 맞혔을 때의 점수이고, 시험끼리는 「전국 평균과의 차이」로 견줍니다. 지문의 난이도는 KAR 등급별로 따로 봅니다.'+(noR.length?' 전국 정답률이 없는 시험: '+noR.join(' · ')+'.':'')+(noK.length?' 지문 KAR이 없어 등급별로 견주지 못하는 시험: '+noK.join(' · ')+'.':'')+' 영역 칸의 「–」는 그 시험에 그 이름의 영역이 없다는 뜻입니다.');
  const RT=TR.filter(t=>t.ex!=null);
  flow=TR.map(t=>lab(t)+' '+t.score+'점'+(t.ex!=null?'(전국 평균과 '+df(t.score-t.ex)+')':'(정답률 없음)')).join(' → ')+'.';
  if(RT.length>=2){const a=RT[0],z=RT[RT.length-1],d1=Math.round(((z.score-z.ex)-(a.score-a.ex))*10)/10;flow+=' 점수는 '+df(z.score-a.score)+'점이지만 전국 평균과의 차이로 보면 '+df(d1)+'점입니다.';
   const wk=BG.filter(g=>{const v=RT.map(t=>trB(t)[g]).filter(x=>x&&x[3]);return v.length>=2&&v.every(x=>x[0]-x[2]<0);}),lowest=BG.map(g=>{const v=RT.map(t=>trB(t)[g]).filter(x=>x&&x[3]);return v.length>=2?[g,v.reduce((s,x)=>s+(x[0]-x[2])/x[1],0)/v.length]:null;}).filter(Boolean).sort((p,q)=>p[1]-q[1])[0];
   weakNote=wk.length?'정답률이 있는 '+RT.length+'번의 시험 모두에서 전국 평균보다 낮은 묶음은 '+wk.join(' · ')+'입니다.':'정답률이 있는 '+RT.length+'번의 시험 모두에서 전국 평균보다 낮은 묶음은 없습니다.'+(lowest?' 전국 평균과의 차이가 가장 작은 묶음은 '+lowest[0]+'입니다.':'');
   flow+=' '+weakNote;}
  else flow+=' 전국 정답률이 있는 시험이 두 번이 안 되어, 시험끼리 난이도를 걸러 견주지 못합니다.';
  if(TR.filter(t=>t.kar_n).length<2)flow+=' 지문 KAR이 있는 시험이 한 번뿐이라 KAR 등급별 흐름은 아직 판정하지 않습니다.';}
 /* 오답 사고 패턴 — 한 지문 문항을 모두(2문항 이상) 틀리면 그 지문을 읽지 못한 것 하나로 본다(국존 2026-12-14 19:50) */
 const allw=G.filter(g=>g.n>=2&&g.ok===0),AC=[],AMc={};I.forEach(x=>{if(!x.acl)return;let a=AMc[x.acl];if(!a){a=AMc[x.acl]={k:x.acl,nm:x.acl_name,n:0,w:0};AC.push(a);}a.n++;if(!x.ok)a.w++;});AC.sort((a,b)=>b.w-a.w||b.n-a.n);
 if(wrong.length){const inAll=q=>allw.some(g=>g.wr.indexOf(q)>=0);
  let chips=allw.map(g=>'<span class="kz-badge kz-badge-danger">지문을 읽지 못함 · '+E(g.name)+' '+g.wr.join(' · ')+'번</span>').join('')+wrong.filter(x=>!inAll(x.q)&&x.acl).map(x=>'<span class="kz-badge kz-badge-danger">'+E(x.acl)+' · '+x.q+'번</span>').join('')+(allw.length?'':'<span class="kz-badge kz-badge-outline">지문 묶음 오답 없음</span>');
  h+=card('오답 사고 패턴','<div class="kz-mock-chips">'+chips+'</div>'+(AC.length?tbl(['선지가 틀리게 만드는 방식','이름','이 시험의 문항 수','이 학생이 틀린 문항'],AC.map(a=>'<tr><td><b>'+E(a.k)+'</b></td><td class="psg">'+E(a.nm)+'</td><td class="num">'+a.n+'</td><td class="num '+(a.w?'lost':'')+'">'+a.w+'</td></tr>').join('')):'<p class="kz-mock-note">이 시험은 선지 분석이 아직 들어 있지 않아 틀린 번호만 보입니다.</p>'));
  /* 틀린 문항 클리닉 */
  const cl=wrong.map(x=>{const p=x.w&&PW[x.w];return '<div class="kz-mock-rx"><div class="hd"><b>'+x.q+'번</b> '+(x.kla?'<span class="kz-badge kz-badge-secondary">'+E(x.kla)+'</span> ':'')+(x.acl?'<span class="kz-badge kz-badge-secondary">'+E(x.acl)+'</span> ':'')+(p&&p.grid?'<span class="kz-badge kz-badge-outline">지문 KAR '+E(p.grid)+' · Lv '+p.lv+'</span> ':'')+(x.rate!=null?'<span class="kz-badge kz-badge-outline">정답률 '+R(x.rate)+'%%</span>':'')+'<span class="pn">'+E(short(x.passage))+'</span></div><dl><dt>나의 답</dt><dd><b style="color:var(--jc-color-danger-strong)">'+(x.pick?x.pick+'번':'확인 못 함')+'</b> &nbsp; 정답 <b>'+x.ans+'번</b></dd>'+(x.intent||x.concept?'<dt>묻는 것</dt><dd>'+E([x.intent,x.concept].filter(Boolean).join(' — '))+'</dd>':'')+(x.cause?'<dt>정답 풀이</dt><dd>'+E(x.cause)+'</dd>':'')+(x.clinic?'<dt>처방</dt><dd><b>'+E(x.clinic)+'</b></dd>':'')+'</dl></div>';}).join('');
  h+=card('틀린 문항 클리닉',cl);}
 /* 종합 진단 */
 const full=AR.filter(a=>a.ok===a.n).map(a=>a.k),low=AR.filter(a=>a.ok<a.n).sort((a,b)=>pct(a.gs,a.s)-pct(b.gs,b.s))[0];
 const s1=[],s2=[];
 if(!wrong.length)s1.push('모든 문항을 맞혔습니다.');else if(full.length)s1.push(full.join(' · ')+' 영역을 모두 맞혔습니다.');
 if(hasEx&&wrong.length){const top=AR.filter(a=>a.gs-a.ex>0).sort((a,b)=>(b.gs-b.ex)-(a.gs-a.ex))[0];if(top)s1.push('전국 평균보다 가장 많이 앞선 영역은 「'+top.k+'」('+df(top.gs-top.ex)+'점)입니다.');}
 if(hasKar){const e=['하','중'].filter(k=>GR[k]&&GR[k][0]===GR[k][1]);if(e.length&&wrong.length)s1.push('KAR 등급 '+e.join(' · ')+' 지문 '+e.reduce((a,k)=>a+GR[k][0],0)+'문항을 모두 맞혔습니다.');}
 if(hasEx){const neg=AR.filter(a=>a.gs-a.ex<0).sort((a,b)=>(a.gs-a.ex)/a.s-(b.gs-b.ex)/b.s);if(neg.length)s2.push('전국 평균보다 낮은 영역은 '+neg.map(a=>'「'+a.k+'」('+df(a.gs-a.ex)+'점)').join(' · ')+'입니다.');else if(wrong.length)s2.push('전국 평균보다 낮은 영역은 없습니다.');}
 else if(low)s2.push('「'+low.k+'」 영역이 '+low.gs+' / '+low.s+'점으로 가장 낮지만, 이 시험은 전국 정답률이 없어 약한 영역으로 판정하지 않습니다.');
 if(hasKar&&wrong.length){const top=['최상','상','중','하'].find(k=>GR[k]&&GR[k][1]<GR[k][0]);const wk=wrong.filter(x=>x.w&&PW[x.w]&&PW[x.w].grid===top).length;if(top&&wk===wrong.length)s2.push('틀린 '+wrong.length+'문항이 모두 KAR 등급 '+top+' 지문에서 나왔습니다.');else if(top)s2.push('틀린 '+wrong.length+'문항 가운데 '+wk+'문항이 KAR 등급 '+top+' 지문에서 나왔습니다.');}
 const kw=KL.filter(k=>k.n>=3&&k.ok<k.n).sort((a,b)=>pct(a.ok,a.n)-pct(b.ok,b.n))[0];if(kw)s2.push('문항 유형으로는 「'+kw.k+'」의 성취도가 '+pct(kw.ok,kw.n)+'%%로 가장 낮습니다.');
 if(AC.length&&AC[0].w)s2.push('선지 함정으로는 「'+AC[0].k+'」에 '+AC[0].w+'번 걸렸습니다.');
 const s3=!wrong.length?'':allw.length?'문항을 모두 틀린 지문이 있습니다('+allw.map(g=>g.name).join(' · ')+'). 문항마다 따지지 않고 그 지문을 읽지 못한 것으로 봅니다.':'한 지문의 문항을 모두 틀린 묶음은 없습니다. 오답이 여러 지문에 흩어져 있어 문항마다 따로 봅니다.';
 h+=card('종합 진단','<div class="kz-mock-rx" style="border-top:0"><dl>'+(s1.length?'<dt>강점</dt><dd>'+E(s1.join(' '))+'</dd>':'')+(s2.length?'<dt>보강</dt><dd>'+E(s2.join(' '))+'</dd>':'')+(s3?'<dt>지문 묶음</dt><dd>'+E(s3)+'</dd>':'')+(flow?'<dt>시험 흐름</dt><dd>'+E(flow)+'</dd>':'')+'</dl></div>');
 /* 독본 지도 자리 — 틀린 지문을 먼저 */
 if(hasToc){const rows=[];G.slice().sort((a,b)=>(b.wr.length?1:0)-(a.wr.length?1:0)).forEach(g=>{(g.p&&g.p.toc||[]).forEach(t=>rows.push('<tr'+(g.wr.length?' class="wr"':'')+'><td>'+E(t.area)+'</td><td class="psg">'+E(short(t.title))+'</td><td>'+E(t.major)+(t.minor?' · '+E(t.minor):'')+'</td><td class="num">'+(t.stage==null?'-':t.stage+'단계')+'</td><td class="num">'+(t.kar==null?'-':t.kar)+'</td><td class="num">'+(t.order==null?'-':t.order)+'</td><td style="font-size:12px">'+E((t.core||[]).join(' · ')||'–')+'</td><td style="font-size:12px">'+E((t.pre||[]).join(' · ')||'–')+'</td><td style="font-size:12px">'+E((t.before||[]).map(short).join(' · ')||'–')+'</td></tr>'));});
  h+=card('독본 지도 자리',tbl(['영역','지문','장','단계','KAR','학습 순번','중심 개념','전제 개념','앞서 읽을 지문'],rows.join('')),'이 시험의 지문 가운데 독본 지도에 자리가 있는 것만 나옵니다. 붉은 줄은 틀린 문항이 있는 지문입니다. 전제 개념은 이 지문을 읽기 전에 알아야 하는 개념입니다.');}
 /* [국존 2026-12-31 20:03 「추천 커리 제시」] 공통 커리큘럼(그 학년 과정의 주차 글자 그대로) + 1:1 커리큘럼(틀린 지문의 독본 지도 자리에서 같은 장 · 한 단계 아래 지문을 학습 순번대로) */
 if(wrong.length){const TG=[],NO=[];G.filter(g=>g.wr.length).sort((a,b)=>(b.s-b.gs)-(a.s-a.gs)).forEach(g=>{const ts=(g.p&&g.p.toc||[]).filter(t=>t.next&&t.next.length);if(ts.length)ts.forEach(t=>TG.push({g:g,t:t,i:0}));else NO.push(g);});
  const C=d.course,WK=C&&C.weeks?C.weeks:(TG.length?Array.from({length:Math.min(10,TG.length*4)},(_,i)=>({no:i+1})):[]);
  const one=i=>{if(!TG.length)return '<span class="psg">선생님이 정합니다</span>';const x=TG[i%%TG.length],L=x.t.next,pick=L.slice(x.i,x.i+2);x.i+=2;const hd='<b>'+E(x.t.area)+' · '+E(x.t.major)+(x.t.minor?' '+E(x.t.minor):'')+'</b> ';return pick.length?hd+pick.map(n=>E(short(n.title))+' <span class="psg">('+n.stage+'단계)</span>').join(' · '):hd+'틀린 지문 다시 읽기: '+E(short(x.t.title))+' <span class="psg">('+x.t.stage+'단계)</span>';};
  const body=WK.map((w,i)=>'<tr><td class="num">'+w.no+'주</td><td class="num">'+(w.from?w.from+' ~ '+w.to:'')+'</td>'+(C?'<td style="font-size:12px">'+E(String(w.title||'').replace(/^.*?주 — /,''))+'</td>':'')+'<td style="font-size:12px">'+one(i)+'</td></tr>').join('');
  const lead='<div class="kz-mock-rx" style="border-top:0"><dl>'+(C?'<dt>공통</dt><dd>'+E(C.name)+'. 이 학년 모두가 같이 하는 과정입니다.</dd>':'')+'<dt>1:1</dt><dd>이번 시험에서 틀린 지문에 맞춰 이 학생에게 더하는 독본 지문입니다. 틀린 지문과 같은 장에서 한 단계 아래 지문을 학습 순번대로 한 주에 두 편씩 읽습니다.'+(TG.length?' 대상: '+TG.map(x=>E(short(x.t.title))+'('+x.t.stage+'단계 → '+Math.max(x.t.stage-1,1)+'단계부터)').join(' · ')+'.':'')+'</dd>'+(NO.length?'<dt>정하지 못함</dt><dd>'+NO.map(g=>E(g.name)+' ('+g.wr.join(' · ')+'번)').join(' / ')+' — 독본 지도에 자리가 없어 단계를 알 수 없습니다. 선생님이 정합니다.</dd>':'')+'</dl></div>';
  if(WK.length)h+=card('추천 커리큘럼 — 공통 커리큘럼 + 1:1 커리큘럼',lead+tbl(['주차','날짜'].concat(C?['공통 커리큘럼']:[]).concat(['1:1 커리큘럼']),body),'1:1 커리큘럼은 이 시험 한 번으로 정한 것입니다. 선생님이 학생과 확인해 고칩니다.');}
 /* 문항별 분석표 */
 const hk=I.some(x=>x.kla),ha=I.some(x=>x.acl),hq=I.some(x=>x.qkar!=null);
 h+=card('문항별 분석표','<div class="kz-table-wrap">'+tbl(['번호','영역','지문'].concat(hk?['문항 유형']:[]).concat(ha?['선지 함정']:[]).concat(hq?['문항 KAR']:[]).concat(['제출','정답','배점','정답률','1번','2번','3번','4번','5번','결과']),I.map(x=>'<tr class="'+(x.ok?'':'wr')+'"><td class="num">'+x.q+'</td><td>'+E(x.area)+'</td><td class="psg">'+E(short(x.passage))+'</td>'+(hk?'<td>'+E(x.kla)+'</td>':'')+(ha?'<td>'+E(x.acl)+'</td>':'')+(hq?'<td class="num">'+(x.qkar==null?'':x.qkar)+'</td>':'')+'<td class="num sub">'+(x.pick||'?')+'</td><td class="num">'+x.ans+'</td><td class="num">'+x.sc+'</td><td class="num">'+(x.rate==null?'':R(x.rate))+'</td>'+[0,1,2,3,4].map(i=>{const v=x.o&&x.o[i];return '<td class="num '+((i+1)===+x.ans?'ra':'')+(!x.ok&&(i+1)===+x.pick?' pick':'')+'">'+(v==null?'–':R(v))+'</td>';}).join('')+'<td><span class="kz-badge '+(x.ok?'kz-badge-success">맞음':'kz-badge-danger">틀림')+'</span></td></tr>').join(''))+'</div>');
 const s=d.student||{},info=[['응시일','<b>'+E(d.date||'-')+'</b>'],['시험명','<b>'+E(d.exam&&d.exam.name)+'</b>'],['학교','<b>'+E(s.school||'-')+'</b>'],['학년','<b>'+E(s.grade||'-')+'</b>'],['이름','<b>'+E(s.name||'-')+'</b>'],['점수','<b>'+got+'</b> / '+tot+'점<small style="margin-top:4px">맞음 '+(I.length-wrong.length)+' · 틀림 '+wrong.length+'</small>']];
 $('out').innerHTML='<div class="kz-card"><div class="kz-mock-info">'+info.map((x,i)=>'<div'+(i===5?' class="sc"':'')+'><small>'+x[0]+'</small>'+x[1]+'</div>').join('')+'</div></div>'+h;$('print').hidden=false;
}
function ansGrid(d){const I=d.items||[];$('ans').innerHTML=I.map(x=>{const v=d.answered?(x.pick==null?'?':(String(x.pick)===String(x.ans)?'':x.pick)):'';return '<label class="'+(v?'w':'')+'">'+x.q+'<select data-q="'+x.q+'"><option value="">맞음</option>'+[1,2,3,4,5].filter(n=>n!==+x.ans).map(n=>'<option value="'+n+'"'+(String(v)===String(n)?' selected':'')+'>'+n+'번</option>').join('')+'<option value="?"'+(v==='?'?' selected':'')+'>모름</option></select></label>';}).join('');
 $('ans').querySelectorAll('select').forEach(s=>s.onchange=()=>s.parentNode.classList.toggle('w',!!s.value));$('ansBox').hidden=false;}
async function load(){if(!STU||!EXAM)return;$('out').innerHTML='<p class="kz-mock-note">불러오는 중입니다.</p>';$('msg').textContent='';const d=await rpc('gz2_mock_sheet',{p_exam:EXAM.id,p_sid:STU.id});if(!d||!d.ok){$('out').innerHTML='<p class="kz-mock-note">'+E((d&&d.reason)||'불러오지 못했습니다')+'</p>';return;}ansGrid(d);render(d);}
async function savedList(){const r=await rpc('gz2_mock_sheet_list',{p_sid:STU.id});const L=(r&&r.rows)||[];$('savedRow').hidden=!L.length;$('saved').innerHTML=L.map(x=>'<button class="kz-btn kz-btn-outline kz-btn-sm" data-e="'+x.exam+'" data-n="'+E(x.name)+'">'+E(x.name)+' · '+(x.score==null?'-':x.score)+'점 · '+E(x.date||'')+'</button>').join('');$('saved').querySelectorAll('button').forEach(b=>b.onclick=()=>{EXAM={id:+b.dataset.e,name:b.dataset.n};$('ename').textContent=EXAM.name;load();});}
function staff(){$('pick').hidden=false;$('back').hidden=!(window.parent&&window.parent!==window);$('out').innerHTML='<p class="kz-mock-note">학생과 시험을 고르면 분석지가 나옵니다.</p>';
 $('back').onclick=()=>{try{parent.postMessage({gmap2:'open',f:'orp2_director.html'},'*');}catch(_){}};
 const sgo=async()=>{const r=await rpc('gz2_mock_students',{p_q:$('sq').value});const L=(r&&r.rows)||[];$('slist').innerHTML=L.length?L.map(x=>'<button class="kz-btn kz-btn-outline kz-btn-sm" data-i="'+x.id+'">'+E(x.name)+' · '+E(x.school||'')+' '+E(x.grade||'')+'</button>').join(''):'<span class="kz-mock-note" style="padding:0">'+E((r&&r.reason)||'찾는 학생이 없습니다')+'</span>';
  $('slist').querySelectorAll('button').forEach(b=>b.onclick=()=>{STU=L.find(x=>x.id===+b.dataset.i);$('sname').textContent=STU.name;$('slist').querySelectorAll('button').forEach(o=>o.setAttribute('aria-pressed',o===b));savedList();load();});};
 const ego=async()=>{const r=await rpc('gz2_mock_exam_search',{p_q:$('eq').value});const L=(r&&r.rows)||[];$('elist').innerHTML=L.length?L.map(x=>'<button class="kz-btn kz-btn-outline kz-btn-sm" data-i="'+x.id+'">'+E(x.name)+' <span class="kz-muted">· '+x.n+'문항'+(x.full?' · 문항 분석 '+x.full:'')+'</span></button>').join(''):'<span class="kz-mock-note" style="padding:0">'+E((r&&r.reason)||'찾는 시험이 없습니다')+'</span>';
  $('elist').querySelectorAll('button').forEach(b=>b.onclick=()=>{EXAM=L.find(x=>x.id===+b.dataset.i);$('ename').textContent=EXAM.name;$('elist').querySelectorAll('button').forEach(o=>o.setAttribute('aria-pressed',o===b));load();});};
 $('sgo').onclick=sgo;$('ego').onclick=ego;$('sq').onkeydown=e=>{if(e.key==='Enter')sgo();};$('eq').onkeydown=e=>{if(e.key==='Enter')ego();};
 $('save').onclick=async()=>{if(!STU||!EXAM)return;const a={};$('ans').querySelectorAll('select').forEach(s=>{if(s.value)a[s.dataset.q]=s.value;});$('save').disabled=true;$('msg').textContent='저장하는 중입니다.';const r=await rpc('gz2_mock_answers_save',{p_exam:EXAM.id,p_sid:STU.id,p_answers:a});$('save').disabled=false;if(!r||!r.ok){$('msg').textContent=(r&&r.reason)||'저장하지 못했습니다';return;}savedList();await load();$('msg').textContent='저장했습니다. 틀린 문항 '+r.wrong+'개.';};
 ego();}
async function student(){const d=await rpc('gz2_mock_sheet_student',{p_sid:MS.sid,p_k:MS.k,p_exam:MS.exam});if(!d||!d.ok){$('out').innerHTML='<p class="kz-mock-note">'+E((d&&d.reason)||'불러오지 못했습니다')+'</p>';return;}render(d);}
$('print').onclick=()=>window.print();
if(MS)student();else staff();
"""%{'URL':URL_,'KEY':KEY}
HTML='<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>모의고사 분석지</title><link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/pretendard@1.3.9/dist/web/static/pretendard.min.css"><style>'+TOK+'\n'+PARTS+'\n'+CSS+'</style></head><body>'+BODY+'<script>'+JS+'</script></body></html>'
open(os.path.join(HERE,'..','..','mock_sheet.html'),'w').write(HTML);print(len(HTML))
