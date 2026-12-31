# 「관리자」 탭이 여는 화면(admin_home.html). 웹헤즈 디자인 공통 규격의 두 CSS는 mock/today_class의 것을 고치지 않고 그대로 넣는다.
import re,os
H=os.path.dirname(os.path.abspath(__file__));R=os.path.join(H,'..','..');rd=lambda p:open(p,encoding='utf-8').read()
TOK=rd(os.path.join(H,'..','today_class','kz-tokens.css'));PARTS=rd(os.path.join(H,'..','today_class','kz-parts.css'));ORG=rd(os.path.join(R,'orp2_director.html'))
URL_=re.search(r"const URL_='[^']*'",ORG).group(0);KEY=re.search(r"const KEY='[^']*'",ORG).group(0)
CSS='''body{margin:0;background:var(--kz-page-bg)}
.kz-ui .kz-main{padding:20px 24px 32px;gap:24px;max-width:1366px;display:flex;flex-direction:column}
.kz-ui .kz-adm-h{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:12px;font-size:1.125rem}
.kz-ui .kz-adm-two{display:grid;grid-template-columns:repeat(auto-fit,minmax(420px,1fr));gap:20px;align-items:start}
.kz-ui .kz-table th,.kz-ui .kz-table td{text-align:left;vertical-align:top;white-space:normal;word-break:keep-all}
.kz-ui .kz-adm-kv th{width:150px;white-space:nowrap}.kz-ui .kz-adm-kv th,.kz-ui .kz-adm-kv td{padding-top:6px;padding-bottom:6px}.kz-ui .kz-table-wrap{background:var(--jc-color-surface)}
.kz-ui .kz-table td.kz-adm-n,.kz-ui .kz-table td.kz-adm-m,.kz-ui .kz-table .kz-btn{white-space:nowrap}
.kz-ui .kz-adm-n{font-weight:700;color:var(--jc-color-navy);white-space:nowrap}
.kz-ui .kz-table tr.kz-adm-now td{background:var(--jc-color-surface-warm)}
.kz-ui .kz-card-head{display:flex;align-items:center;justify-content:space-between;gap:12px}
'''
JS=URL_+";"+KEY+r''';
const E=s=>String(s==null?'':s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const $=document.getElementById('app');
async function rpc(f){const j=window.__GZ_JWT;const r=await fetch(URL_.replace(/\/?(rest\/v1\/?)?$/,'')+'/rest/v1/rpc/'+f,{method:'POST',headers:{apikey:KEY,Authorization:'Bearer '+j,'Content-Type':'application/json'},body:'{}'});return r.json();}
const D=x=>x?(+x.slice(5,7))+'월 '+(+x.slice(8,10))+'일':'',W=n=>Number(n||0).toLocaleString('ko-KR')+'원',left=(t,x)=>Math.round((new Date(x)-new Date(t))/864e5);
const go=g=>({'초':0,'중':10,'예':19,'고':20}[String(g)[0]]||0)+(+String(g).replace(/\D/g,'')||0)*(String(g)[0]==='예'?0:1);
const L=a=>a.map(x=>E(x[0])+' '+x[1]+'명').join(' · '),G=a=>L(a.slice().sort((x,y)=>go(x[0])-go(y[0])));
const warn=s=>' <span class="kz-badge kz-badge-warning">'+s+'</span>',R=(a,b)=>'<tr><th scope="row">'+a+'</th><td>'+b+'</td></tr>';
const btn=(ac,br,n)=>'<button type="button" class="kz-btn kz-btn-outline kz-btn-sm" data-ac="'+ac+'" data-br="'+E(br)+'" data-n="'+E(n)+'">학생 현황 ›</button>';
const next=(t,c)=>{const l=[];if(c.next_on&&c.next_on>=t)l.push([c.next_on,c.next_what||'']);if(c.start&&c.start>t)l.push([c.start,'서비스 시작']);if(c.due&&c.due>=t)l.push([c.due,'초기 분석 기한']);return l.sort((a,b)=>a[0]<b[0]?-1:1);};
const ok=x=>'<span class="kz-badge kz-badge-outline">'+x+'</span>';
const fast=k=>E(k.course)+' <span class="kz-adm-n">'+(k.fast?k.fast+'주':'본 강의 없음')+'</span>'+(k.fast?' ('+k.dist[0][1]+'명)':'')+' · '+D(k.asof)+'까지 본 강의';
const weeks=(c,k)=>{const up=k.weeks.filter(w=>w.w<=k.have),m=up.filter(w=>w.miss.length||!w.n),e=up.filter(w=>!w.full),ds=Object.fromEntries(k.dist||[]);
 return '<section><div class="kz-adm-h"><h2>'+E(c.alias||c.name)+' · '+E(k.course)+'</h2></div><p style="margin:0 0 12px">신청한 '+k.have+'주까지 강의가 빠진 주는 <b>'+(m.length?m.map(w=>w.w+'주').join(' · '):'없음')+'</b>, 과제확인평가가 없는 주는 <b>'+(e.length?e.map(w=>w.w+'주').join(' · '):'없음')+'</b></p><div class="kz-table-wrap"><table class="kz-table"><thead><tr><th>주</th><th>단원</th><th>학생 진도</th><th>강의</th><th style="white-space:nowrap">과제확인평가</th></tr></thead><tbody>'
 +k.weeks.map(w=>'<tr'+(w.w===k.fast?' class="kz-adm-now"':'')+'><td class="kz-adm-n">'+w.w+'주</td><td>'+E(String(w.t).split('— ').pop())+'</td><td class="kz-adm-m">'+(ds[w.w]?ds[w.w]+'명'+(w.w===k.fast?' · 가장 빠름':''):'')+'</td><td>'+(!w.n?warn('없음'):w.miss.length?warn(w.miss.length+'개 빠짐')+' '+w.miss.map(x=>E(x[0])+(x[1]?' ('+E(x[1])+')':'')).join(' · '):ok('모두 올림'))+'</td><td class="kz-adm-m">'+(w.full?ok('올림'):w.go?warn('고전시만 올림'):warn('없음'))+'</td></tr>').join('')+'</tbody></table></div></section>';};
const card=(t,c)=>'<section class="kz-card"><div class="kz-card-head"><h3 class="kz-card-title">'+E(c.name)+(c.alias?' ('+E(c.alias)+')':'')+'</h3>'+(c.start<=t?'<span class="kz-badge">서비스 중</span>':'<span class="kz-badge kz-badge-outline">'+D(c.start)+' 서비스 시작</span>')+'</div><div class="kz-card-body"><table class="kz-table kz-adm-kv"><tbody>'
 +R('다가오는 날',next(t,c).map(x=>'<span class="kz-adm-n">'+D(x[0])+'</span> '+E(x[1])+' · '+left(t,x[0])+'일 남음').join('<br>')||'없음')
 +R('학생',c.stu?'<span class="kz-adm-n">'+c.stu+'명</span> · '+G(c.grades)+(c.stu<c.min?' · 최저 인원까지 '+(c.min-c.stu)+'명':''):'등록 전')
 +R('가장 빠른 진도',c.courses.length?c.courses.map(k=>fast(k)).join('<br>'):'아직 없음')
 +R('계약',c.signed_on?D(c.signed_on)+' 계약':'서명한 계약서 받음'+warn('날짜 확인 필요'))
 +R('시스템 연동비',c.setup?W(c.setup)+' 입금 확인'+(c.setup_on?' ('+D(c.setup_on)+')':''):'입금 전')
 +R('서비스 시작',D(c.start)+(c.start_note?warn('날짜 확인 필요'):''))
 +R('월 이용료',W(c.base)+' (최저 '+c.min+'명)'+(c.start<=t?(c.bills?' · 청구 '+c.bills+'번':warn('청구 기록 없음')):''))
 +R('입학진단 분석지',c.diag?c.diag+'명':'없음')+R('2.0 선생님 계정',c.acct?c.acct+'개':'없음')
 +R('지정 학교',c.schools.length?c.schools.map(s=>E(s.s)+(s.n?' 내신 시험 '+s.n+'회':warn('내신 시험 자료 없음'))).join('<br>'):'적혀 있지 않음'+warn('확인 필요'))
 +R('소재지',E(c.addr||''))+'</tbody></table>'+(c.ac&&c.stu?'<div style="margin-top:12px;display:flex;gap:10px;flex-wrap:wrap"><button type="button" class="kz-btn kz-btn-primary kz-btn-sm" data-ac="'+c.ac+'" data-to="d" data-n="'+E(c.name)+'">원장 자료 ›</button><button type="button" class="kz-btn kz-btn-outline kz-btn-sm" data-ac="'+c.ac+'" data-to="t" data-n="'+E(c.name)+'">선생님 자료 ›</button>'+btn(c.ac,'',c.name)+'</div>':'')+'</div></section>';
(async()=>{let q;try{q=await rpc('gz2_hq_sites');}catch(e){q=null;}
 if(!q||!q.ok){$.innerHTML='<p class="kz-muted">'+E((q&&q.error)||'현황을 불러오지 못했습니다. 화면을 다시 열어 주십시오.')+'</p>';return;}
 const t=q.today,ms=q.sites[0]?q.sites[0].months:[];
 $.innerHTML='<section><div class="kz-adm-h"><h2>각 지점</h2><button type="button" class="kz-btn kz-btn-outline kz-btn-sm" id="st">원생통계</button></div><div class="kz-table-wrap"><table class="kz-table"><thead><tr><th>지점</th><th>재원</th><th>학년</th><th>담당 선생님</th>'+ms.map(m=>'<th>'+(+m.ym.slice(5))+'월</th>').join('')+'<th></th></tr></thead><tbody>'
 +q.sites.map(x=>'<tr><td class="kz-adm-n">송도 '+E(x.b)+'</td><td class="kz-adm-n">'+x.cur+'명</td><td>'+G(x.grades)+'</td><td>'+L(x.teachers)+'</td>'+x.months.map(m=>'<td class="kz-adm-m">신입 '+m.in+'명<br>퇴원 '+m.out+'명'+(m.grad?'<br>졸업 '+m.grad+'명':'')+(m.etc?'<br>떠난 날 모름 '+m.etc+'명':'')+'</td>').join('')+'<td>'+btn(1,x.b,'송도 '+x.b)+'</td></tr>').join('')+'</tbody></table></div></section>'
 +'<section><div class="kz-adm-h"><h2>b2b 진행 학원</h2></div><div class="kz-adm-two">'+q.b2b.map(c=>card(t,c)).join('')+'</div></section>'+q.b2b.map(c=>c.courses.map(k=>weeks(c,k)).join('')).join('');
 document.querySelectorAll('[data-ac]').forEach(b=>{b.onclick=()=>parent.postMessage({gmap2:'site',ac:+b.dataset.ac,br:b.dataset.br||'',name:b.dataset.n,to:b.dataset.to||''},'*');});
 document.getElementById('st').onclick=()=>{try{sessionStorage.setItem('gz_open_view','stat:all:'+q.ym+':1');}catch(_){}parent.postMessage({gmap2:'open',f:'gmap2_shell.html'},'*');};
})();'''
open(os.path.join(R,'admin_home.html'),'w',encoding='utf-8').write('<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>국존 MAP 2.0 · 관리자</title><style>'+TOK+PARTS+CSS+'</style></head><body class="kz-ui"><main class="kz-main" id="app"><p class="kz-muted">불러오는 중</p></main><script>'+JS+'</script></body></html>')
