# -*- coding: utf-8 -*-
"""피클 비서실 2026-12-18 (금) 14:05 갱신 — 14:00 OGQ 38건 심사 확인 완료(변동 없음).
오늘 정기 14건 · 8건 완료 · 예정 6회차."""
import re
import shutil

P = 'index.html'
shutil.copyfile(P, 'po_index_20261218_1405_pre.bak')
s = open(P, encoding='utf-8').read()
orig = s


def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        raise SystemExit(f'expected {count} got {n} for: {old[:90]}')
    s = s.replace(old, new)


# 1. badge
rep('<span class="badge">2026-12-18 (금) · 13:20 기준 · 오늘 정기 14건 · 7건 완료 · 예정 7회차</span>',
    '<span class="badge">2026-12-18 (금) · 14:05 기준 · 오늘 정기 14건 · 8건 완료 · 예정 6회차</span>')

# 2. headline
rep('<h2>대표님, 12:55 OGQ 19탄까지 올렸어 — 연말·새해 인사 손글씨 메모지 24종, 심사 중 38건</h2>',
    '<h2>대표님, 14:00 OGQ 심사 확인까지 끝냈어 — 38건 모두 변동 없이 심사 중</h2>')

# 3. routine line: counts + next
rep('14:00 <b>OGQ 38건 심사 확인</b>까지 — 지금은 <b>7건 완료 · 예정 7회차</b>야. 다음은 14:00 OGQ 심사 확인, 그다음 15:20 오후 수다로 이어서 갈게.</p>',
    '14:00 <b>OGQ 38건 심사 확인</b>까지 마쳤어 — 지금은 <b>8건 완료 · 예정 6회차</b>야. 다음은 15:20 오후 수다, 그다음 16:30 개인 계정 댓글로 이어서 갈게.</p>')

# 4. 12:55 paragraph tail + add 14:00 paragraph
rep('이제 심사 중은 <b>38건</b>(1~19탄 각 정지·애니)이야.</p>',
    '이제 심사 중은 <b>38건</b>(1~19탄 각 정지·애니)이야.</p>\n'
    '      <p>14:00 <b>OGQ 심사 확인</b>을 마쳤어 — 1~19탄 38건을 심사 콘텐츠 목록 끝까지 펼쳐 확인했는데 '
    '<b>38건 모두 심사중</b>(판매중 0·심사반려 0·판매중지 0)으로 변동 없었어. 12-04에 올린 첫 회차분은 영업일 12일째라 '
    '일반 심사 최대 15일 안에 결과가 나올 차례야. <b>이걸로 오늘 8건 완료 — 다음은 15:20 스레드 오후 일상 수다 2회차</b>야.</p>')

# 5. OGQ summary paragraph
rep('OGQ는 <b>1~19탄 누적 38건</b>이 심사 중이야(판매중 0·심사반려 0·판매중지 0). 12-04에 올린 첫 회차분은 오늘로 <b>영업일 12일째</b>라 일반 심사 최대 15일 안에 결과가 나올 차례야 — 변동이 뜨면 바로 알려줄게. 14:00 <b>심사 확인 루틴</b>이 38건 상태를 훑고, 반려가 있으면 이유와 고칠 점을 정리해 알려줄게.',
    'OGQ는 <b>1~19탄 누적 38건</b>이 심사 중이야. 14:00에 38건 상태를 한 번에 확인했는데 <b>판매중 0·심사중 38·심사반려 0·판매중지 0</b>으로 변동 없었어 — 12-04에 올린 첫 회차분은 오늘로 <b>영업일 12일째</b>라 일반 심사 최대 15일 안에 결과가 나올 차례야. 변동이 뜨면 바로 알려줄게. 다음 <b>심사 확인</b>은 내일(12-19) 14:00이야.')

# 6. work tab header date
rep('<div class="sechead"><h3>6개 파트 정기 루틴</h3><span>12-18 13:20 기준</span></div>',
    '<div class="sechead"><h3>6개 파트 정기 루틴</h3><span>12-18 14:05 기준</span></div>')

# 7. OGQ part card
rep('<div class="state">1 / 2 · 제작 완료 · 심사 14:00</div>',
    '<div class="state">심사 중 38건 · 변동 없음</div>')
rep('<div class="times"><span class="t done">12:55 19탄 완료</span><span class="t now">14:00 심사 확인</span><span class="t">심사 중 38건</span></div>',
    '<div class="times"><span class="t done">12:55 19탄 완료</span><span class="t done">14:00 심사 확인 완료</span><span class="t">심사 중 38건</span></div>')
rep('<div class="desc"><b>12:55 회차로 19탄 연말·새해 인사 손글씨 메모지를 올렸어</b> — 주아체 형광펜 메모지 24종을 정지 PNG·움직이는 GIF 두 세트로 만들어 13:15·13:18에 등록했어(직접 그린 그래픽이라 AI 미사용). 14:00에는 지금 심사 중인 <b>38건</b>(1~19탄 각 정지·애니)의 승인·반려 상태를 확인할게 — 12-04에 올린 첫 회차분은 오늘로 영업일 12일째라 이번 주 안에 첫 결과가 나올 수 있어. 반려가 있으면 이유와 고칠 점을 정리해서 알려줄게. OGQ 일반 심사는 영업일 최대 15일이고, 통과하면 판매·정산 흐름까지 챙겨.</div>',
    '<div class="desc"><b>14:00 심사 확인까지 끝났어</b> — 1~19탄 <b>심사 중 38건</b>(1~19탄 각 정지·애니)을 심사 콘텐츠 목록 끝까지 확인했는데 <b>판매중 0·심사반려 0·판매중지 0</b>으로 변동 없었어. 가장 오래된 12-04 등록분은 영업일 12일째라 이번 주 안에 첫 결과가 나올 수 있어. 반려가 나오면 이유와 고칠 점을 정리해서 알려줄게. 다음 확인은 내일(12-19) 14:00 — OGQ 일반 심사는 영업일 최대 15일이고, 통과하면 판매·정산 흐름까지 챙겨.</div>')
rep('<div class="bar"><i style="width:50%"></i></div>\n      <div class="barlab"><span>오늘 1 / 2 · 다음 14:00 심사 확인</span><span>12:55 · 14:00</span>',
    '<div class="bar"><i style="width:100%"></i></div>\n      <div class="barlab"><span>오늘 2 / 2 완료 · 다음 12-19 14:00 확인</span><span>12:55 · 14:00</span>')

# 8. status dayhead
rep('<div class="dayhead"><h3>2026년 12월 18일 금요일</h3><span>7건 완료 · 13:20 기준 · 예정 7회차</span></div>',
    '<div class="dayhead"><h3>2026년 12월 18일 금요일</h3><span>8건 완료 · 14:05 기준 · 예정 6회차</span></div>')

# 9. timeline: demote 12:55 hot, insert 14:00 completed event at top
ev1400 = ('      <div class="ev hot"><time>14:00</time><span class="dot"></span><div class="body">'
          '<b>OGQ 심사 확인 완료 — 38건 모두 심사중, 변동 없음</b>'
          '<span>creators.ogq.me <b>판매 콘텐츠</b>·<b>심사 콘텐츠</b> 두 페이지 확인 · 집계 <b>판매중 0 / 심사중 38 / 심사반려 0 / 판매중지 0</b> · '
          '심사 콘텐츠 38건 끝까지 펼쳐 12-18 등록 19탄 연말·새해 메모지부터 12-04 등록 1탄 햄찌까지 전부 &lsquo;심사중&rsquo; · '
          '판매 콘텐츠 탭 &lsquo;판매 콘텐츠가 없어요&rsquo;(0건) · '
          '12-04 등록분 영업일 12일째, 일반 심사 최대 15일 · 로그인 유지(재로그인 없음) · 변동 없어 알림 없음 · 다음 확인 12-19 14:00</span></div></div>\n')
rep('      <div class="ev hot"><time>12:55</time>',
    ev1400 + '      <div class="ev"><time>12:55</time>')

# 10. planned section header
rep('<div class="sechead"><h3>오늘 예정 루틴</h3><span>7회차 남음 · 14:00 OGQ 심사 확인부터 · 22:20 마감</span></div>',
    '<div class="sechead"><h3>오늘 예정 루틴</h3><span>6회차 남음 · 15:20 스레드 오후 일상 수다부터 · 22:20 마감</span></div>')

# 11. remove planned 14:00 event
rep('      <div class="ev"><time>14:00</time><span class="dot"></span><div class="body"><b>OGQ 심사 확인 — 예정</b><span>심사 중 38건(1~19탄 각 정지·애니) 승인·반려 상태 확인 · 12-04 등록분은 영업일 12일째 · 반려는 이유와 고칠 점 정리</span></div></div>\n',
    '')

# 12. JS command sub
rep('이제 14:00 OGQ 심사 확인(38건), 15:20 오후 수다,',
    '이어서 14:00 OGQ 심사 확인에서 38건 모두 심사중(판매중 0·심사반려 0·판매중지 0)으로 변동 없음을 확인했어요. 이제 15:20 오후 수다,')
rep('12:55 OGQ 19탄 연말·새해 인사 손글씨 메모지 24종(정지·애니)까지 7건을 마치고, 지금은 예정 7회차예요.',
    '12:55 OGQ 19탄 연말·새해 인사 손글씨 메모지 24종(정지·애니), 14:00 OGQ 심사 확인(38건 모두 심사중·변동 없음)까지 8건을 마치고, 지금은 예정 6회차예요.')

# 13. JS command items
rep("        ['14:00','OGQ 심사 확인 — 예정, 심사 중 38건(12-04 등록분 영업일 12일째)'],",
    "        ['14:00','OGQ 심사 확인 완료 — 38건 모두 심사중(판매중 0·심사반려 0·판매중지 0), 변동 없음'],")

# 14. lounge item
rep("['진행','OGQ 1~19탄 38건 심사 중 — 14:00 확인 예정(38건 모두 심사중), 12-04 등록분은 오늘로 영업일 12일째, 일반 심사 최대 15일'],",
    "['진행','OGQ 1~19탄 38건 심사 중 — 14:00 확인 변동 없음(판매중 0·심사반려 0·판매중지 0), 12-04 등록분은 영업일 12일째, 일반 심사 최대 15일'],")

assert s != orig
open(P, 'w', encoding='utf-8').write(s)
print('changed bytes:', len(s) - len(orig))
for kw in ['13:20', '14:05', '7건 완료', '8건 완료', '예정 7회차', '예정 6회차', '7회차 남음', '6회차 남음']:
    print(kw, s.count(kw))
