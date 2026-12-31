# 「관리자」 탭에서 b2b 학원에 들어가면 열리는 화면(site_home.html). 원장 탭 = 원장 자료, 선생님 탭 = 선생님 자료. 국존 2026-12-31 17:32
import os,re
H=os.path.dirname(os.path.abspath(__file__));A=open(os.path.join(H,'build_admin.py'),encoding='utf-8').read()
G={'__file__':os.path.join(H,'build_admin.py')};exec(A,G)
J=G['JS'];HEAD=J[:J.index('const card=(t,c)=>')]
JS=HEAD+r'''
const V=(window.__SITE&&window.__SITE.v)||'d';
const TB=(h,b)=>'<div class="kz-table-wrap"><table class="kz-table"><thead><tr>'+h.map(x=>'<th>'+x+'</th>').join('')+'</tr></thead><tbody>'+b.join('')+'</tbody></table></div>';
const TD=a=>'<tr>'+a.map(x=>'<td>'+(x==null?'':x)+'</td>').join('')+'</tr>';
const H2=(t,s)=>'<div class="kz-adm-h"><h2>'+t+'</h2>'+(s||'')+'</div>';
const GO=(l,view,f)=>'<button type="button" class="kz-btn kz-btn-outline" data-v="'+view+'" data-f="'+(f||'gmap2_shell.html')+'">'+l+'</button>';
const W1=s=>s.w.length?s.w[s.w.length-1]:null;
function stu(q,L,T){return TB(['학생','수업 요일'].concat(T?['담당']:[],['학교','진도','주마다 끝까지 본 강의','마지막으로 본 날']),L.map(s=>TD(['<span class="kz-adm-n">'+E(s.name)+'</span>'+(s.name2&&s.name2!==s.name?warn('2.0에는 '+E(s.name2)):''),E(s.days)].concat(T?[E(T[s.staff]||'')]:[],[E(s.school)+' '+E(s.grade),W1(s)?'<span class="kz-adm-n">'+W1(s)[0]+'주</span>':'본 강의 없음',s.w.map(x=>x[0]+'주 '+x[1]+'/'+x[2]).join(' · '),D(s.last)]))));}
function links(a){return '<section>'+H2('열어 볼 화면')+'<div style="display:flex;gap:10px;flex-wrap:wrap">'+a.join('')+'</div></section>';}
(async()=>{let q;try{q=await rpc('gz2_site_home');}catch(e){q=null;}
 if(!q||!q.ok){$.innerHTML='<p class="kz-muted">'+E((q&&q.error)||'자료를 불러오지 못했습니다. 화면을 다시 열어 주십시오.')+'</p>';return;}
 const c=q.site||{},t=q.today,T={};q.staff.forEach(s=>T[s.seq]=s.name+(s.role.indexOf('원장')===0?' 원장':''));
 const tch=q.staff.filter(s=>s.n>0),boss=q.staff.filter(s=>s.role==='원장')[0],asof='1.5 사이트에서 '+D(q.asof)+'까지 본 강의로 셌습니다.',no2=q.only2.length?'<p style="margin:10px 0 0">1.5 수강생 목록에 없는 2.0 학생: <b>'+q.only2.map(E).join(' · ')+'</b>'+warn('확인 필요')+'</p>':'';
 if(V==='t'){
  $.innerHTML='<p style="margin:0">'+asof+'</p>'+tch.map(s=>'<section>'+H2(E(T[s.seq])+' · 학생 '+s.n+'명')+stu(q,q.students.filter(x=>x.staff===s.seq))+'</section>').join('')+(no2?'<section>'+no2+'</section>':'')
   +links([GO('전체 시간표','week:0'),GO('학생 명단','roster'),GO('과제 전체판','board'),GO('상담 노트','cns'),GO('수업준비','tab:3'),GO('코칭 카드','tab:4p')]);
 }else{
  const sum=q.orders.reduce((a,o)=>a+ +o.amount,0);
  $.innerHTML='<div class="kz-adm-two"><section class="kz-card"><div class="kz-card-head"><h3 class="kz-card-title">계약</h3></div><div class="kz-card-body"><table class="kz-table kz-adm-kv"><tbody>'
   +R('원장',boss?E(boss.name)+' · 1.5 계정 '+D(boss.joined)+' 등록':'')+R('계약',c.signed_on?D(c.signed_on)+' 계약':'')+R('시스템 연동비',W(c.setup)+' 입금 확인')+R('서비스 시작',D(c.start))+R('월 이용료',W(c.base)+' (최저 '+c.min+'명)'+(c.bills?' · 청구 '+c.bills+'번':warn('청구 기록 없음')))+R('지정 학교',(c.schools||[]).map(s=>E(s.s)).join(' · '))+R('소재지',E(c.addr||''))
   +'</tbody></table></div></section><section class="kz-card"><div class="kz-card-head"><h3 class="kz-card-title">선생님과 학생</h3></div><div class="kz-card-body"><table class="kz-table kz-adm-kv"><tbody>'
   +tch.map(s=>R(E(T[s.seq]),'<span class="kz-adm-n">'+s.n+'명</span> · '+q.students.filter(x=>x.staff===s.seq).map(x=>E(x.name)).join(' · '))).join('')+R('가장 빠른 진도',(c.courses||[]).map(k=>fast(k)).join('<br>'))+R('입학진단 분석지',c.diag?c.diag+'명':'없음')+R('2.0 선생님 계정',c.acct?c.acct+'개':'없음')
   +'</tbody></table></div></section></div>'
   +'<section>'+H2('1.5 주문내역 · '+W(sum))+TB(['주문한 날','내용','금액','결제','입금한 날'],q.orders.map(o=>TD([D(o.ordered_on),E(o.items),'<span class="kz-adm-n">'+W(o.amount)+'</span>',E(o.method),D(o.paid_on)])))+'</section>'
   +'<section>'+H2('학생별 진도')+'<p style="margin:0 0 12px">'+asof+'</p>'+stu(q,q.students,T)+no2+'</section>'
   +links([GO('학생 명단','roster'),GO('원생통계','stat:all:'+t.slice(0,7)+':1'),GO('리포트 확인','rpt:w'),GO('전송 관리','','parent_tab.html'),GO('공지 · 알림장','ntc'),GO('상담 노트','cns'),GO('전체 시간표','week:0')])
   +(c.courses||[]).map(k=>weeks(c,k)).join('');
 }
 document.querySelectorAll('[data-f]').forEach(b=>{b.onclick=()=>{try{if(b.dataset.v)sessionStorage.setItem('gz_open_view',b.dataset.v);}catch(_){}parent.postMessage({gmap2:'open',f:b.dataset.f},'*');};});
})();'''
open(os.path.join(G['R'],'site_home.html'),'w',encoding='utf-8').write('<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>국존 MAP 2.0 · 학원 자료</title><style>'+G['TOK']+G['PARTS']+G['CSS']+'</style></head><body class="kz-ui"><main class="kz-main" id="app"><p class="kz-muted">불러오는 중</p></main><script>'+JS+'</script></body></html>')
