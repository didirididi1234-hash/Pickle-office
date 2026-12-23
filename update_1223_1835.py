# -*- coding: utf-8 -*-
"""피클 비서실 2026-12-23 (수) 18:35 갱신 — 18:00 쿠파스 3회차(에스위두 무타공 수납형 강력접착 드라이기 거치대) 완료.

(공개 페이지 익명화 원칙: 실명·도시·매장·이메일·티스토리·타인 핸들 없음, '대표님'만)

집계: 오늘 정기 16건 기준.
- 18:00 쿠파스 3회차: 에스위두 무타공 수납형 강력접착 드라이기 거치대, 그레이 — 12,980원 · 로켓배송.
  스레드·인포크링크·인스타 릴스 세 채널, 모션영상 7.60초(첫 프레임 "욕실에 이거 붙였더니 / 드라이기 자리 생김ㅋㅋ").
  단축 링크 link.coupang.com/a/jIikckQFTo.
- 12건 완료 · 예정 4회차 (19:30 OGQ 제작 2회차, 20:00 개인 댓글 3회차, 21:00 쿠파스 4회차, 22:20 밤 수다 3회차).
"""
import re
import shutil
import esprima

P = 'index.html'
shutil.copyfile(P, 'po_index_20261223_1835_pre.bak')
s = open(P, encoding='utf-8').read()
orig = s


def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        raise SystemExit(f'expected {count} got {n} for: {old[:180]!r}')
    s = s.replace(old, new)


def rep_line(anchor, newline):
    global s
    lines = s.split('\n')
    idx = [i for i, l in enumerate(lines) if anchor in l]
    if len(idx) != 1:
        raise SystemExit(f'line anchor {anchor[:120]!r} matched {len(idx)} lines')
    lines[idx[0]] = newline
    s = '\n'.join(lines)


def insert_after_line(anchor, newline):
    global s
    lines = s.split('\n')
    idx = [i for i, l in enumerate(lines) if anchor in l]
    if len(idx) != 1:
        raise SystemExit(f'insert anchor {anchor[:120]!r} matched {len(idx)} lines')
    lines.insert(idx[0] + 1, newline)
    s = '\n'.join(lines)


def remove_line(anchor):
    global s
    lines = s.split('\n')
    idx = [i for i, l in enumerate(lines) if anchor in l]
    if len(idx) != 1:
        raise SystemExit(f'remove anchor {anchor[:120]!r} matched {len(idx)} lines')
    del lines[idx[0]]
    s = '\n'.join(lines)


# 1. badge
rep('<span class="badge">2026-12-23 (수) · 17:15 기준 · 오늘 정기 16건 · 11건 완료 · 예정 5회차</span>',
    '<span class="badge">2026-12-23 (수) · 18:35 기준 · 오늘 정기 16건 · 12건 완료 · 예정 4회차</span>')

# 2. headline
rep_line('      <h2>대표님, 17:00 미리캔버스 6회차까지 나갔어',
         '      <h2>대표님, 18:00 쿠파스 3회차까지 나갔어 — 욕실 드라이기 거치대 12,980원ㅋ</h2>')

# 3. office summary count sentence
rep('지금은 <b>11건 완료 · 예정 5회차</b>야. 17:00 <b>미리캔버스 디자인허브 6회차</b>는',
    '지금은 <b>12건 완료 · 예정 4회차</b>야. 18:00 <b>쿠파스 3회차</b>는 <b>에스위두 무타공 수납형 강력접착 드라이기 거치대, 그레이</b>(12,980원·로켓배송)로 스레드·인포크링크·인스타 릴스 세 채널에 올려 <b>쿠파스 3 / 4</b>가 됐어. 17:00 <b>미리캔버스 디자인허브 6회차</b>는')
rep('심사 제출해 <b>심사 대기 18건(18/20)</b>이 됐고, 다음 정기 회차는 18:00 쿠파스 3회차야. 16:30',
    '심사 제출해 <b>심사 대기 18건(18/20)</b>이 됐어. 다음 정기 회차는 <b>21:00 쿠파스 4회차</b>야. 16:30')
rep('09:00 <b>쿠파스 1회차</b>는 <b>위드올리비아 겨울 코듀로이 방한 귀달이모자</b>, 12:30 <b>쿠파스 2회차</b>는 <b>쉿크릿 귓속말 이미지 게임</b>으로 세 채널에 올렸어.</p>',
    '09:00 <b>쿠파스 1회차</b>는 <b>위드올리비아 겨울 코듀로이 방한 귀달이모자</b>, 12:30 <b>쿠파스 2회차</b>는 <b>쉿크릿 귓속말 이미지 게임</b>, 18:00 <b>쿠파스 3회차</b>는 <b>에스위두 무타공 수납형 강력접착 드라이기 거치대</b>로 세 채널에 올렸어.</p>')

# 4. 17:00 paragraph tail → next routine is 21:00, then add 18:00 paragraph after it
rep('다음 정기 루틴은 <b>18:00 쿠파스 3회차</b>야.</p>', '다음 정기 루틴은 <b>21:00 쿠파스 4회차</b>야.</p>')
pg1800 = ('      <p>18:00 <b>쿠파스 3회차</b> — <b>에스위두 무타공 수납형 강력접착 드라이기 거치대, 그레이</b> <b>12,980원 · 로켓배송</b>. '
          '못 안 뚫고 벽에 붙이는 무타공(강력접착) 거치대에 위쪽 수납칸까지 있어서 빗·가위 같은 작은 소품을 같이 꽂아두는 물건이야(그레이 · 140×96×135mm). '
          '가격은 4UPrice 12-23·로우차트 12-21·셰어인포 12-21·다나와 12-22·딸칵에서 12,980원으로 교차 확인했고, 오늘 쿠팡 PDP는 첫 시도부터 막혀 정가·상품평 수·도착일은 뺐어. '
          '9:16 모션영상 7.60초(첫 프레임 “욕실에 이거 붙였더니 / 드라이기 자리 생김ㅋㅋ”, 흰 바탕·검정 글씨) + 제품 이미지로 '
          '스레드 https://www.threads.com/@goat__gogo/post/DhSSeyhFrlF · 인포크링크 맨 위 💨 카드(https://link.inpock.com/goat__gogo) · '
          '인스타 릴스 https://www.instagram.com/goat__gogo/reel/DhSS8HAhENj/ (프로필 93→94) 세 채널에 올렸어. '
          '단축 링크는 link.coupang.com/a/jIikckQFTo, 첫 댓글에 가격·특징·링크·공정위 문구와 쿠팡 카드까지 확인했어. '
          '게시 후 오디오 토글이 꺼져 있어 다시 재생 중으로 돌려놨어. 프로필 30일 지표는 조회수 <b>118,077</b>·조회한 사람 <b>91,322</b>·반응 <b>1,203</b>·순 팔로워 <b>+11</b>이야. '
          '<b>이걸로 쿠파스 3 / 4 완료 — 다음 정기 루틴은 19:30 OGQ 스티커 제작 2회차</b>야.</p>')
insert_after_line('다음 정기 루틴은 <b>21:00 쿠파스 4회차</b>야.</p>', pg1800)

# 5. work tab header
rep('<div class="sechead"><h3>7개 파트 정기 루틴</h3><span>12-23 17:15 기준</span></div>',
    '<div class="sechead"><h3>7개 파트 정기 루틴</h3><span>12-23 18:35 기준</span></div>')

# 6. coupang part card
rep('        <div class="state">2 / 4 · 다음 18:00</div>', '        <div class="state">3 / 4 · 다음 21:00</div>')
rep('<div class="times"><span class="t done">09:00</span><span class="t done">12:30</span><span class="t now">18:00</span><span class="t">21:00</span></div>',
    '<div class="times"><span class="t done">09:00</span><span class="t done">12:30</span><span class="t done">18:00</span><span class="t now">21:00</span></div>')
rep_line('      <div class="desc">오늘은 09:00·12:30·18:00·21:00 네 회차 — 클릭을 부르는 상품을 골라 9:16 세로형 모션영상',
         '      <div class="desc">오늘은 09:00·12:30·18:00·21:00 네 회차 — 클릭을 부르는 상품을 골라 9:16 세로형 모션영상(첫 프레임 후킹 썸네일, 흰 바탕·검정 글씨 자막)과 이미지를 만들고 스레드·인포크링크·인스타 릴스 세 채널에 같이 올려. 링크와 공정위 문구는 첫 댓글. <b>09:00 1회차는 위드올리비아 겨울 코듀로이 방한 귀달이모자 19,600원·로켓배송, 12:30 2회차는 쉿크릿 귓속말 이미지 게임 10,840원·로켓배송, 18:00 3회차는 에스위두 무타공 수납형 강력접착 드라이기 거치대 12,980원·로켓배송으로 완료</b> — 겨울 방한 패션·연말 술자리 이미지 게임·욕실 정리 꿀템 축. <b>21:00 4회차</b>는 앞선 회차와 겹치지 않는 새 상품으로 골라 올릴게. 파트너스 상품검색 API가 막혀 있으면 오늘도 가격비교 교차 확인값만 쓸게.</div>')
rep('      <div class="bar"><i style="width:50%"></i></div>\n      <div class="barlab"><span>오늘 2 / 4 완료 · 다음 18:00</span><span>09:00 · 12:30 · 18:00 · 21:00</span></div>',
    '      <div class="bar"><i style="width:75%"></i></div>\n      <div class="barlab"><span>오늘 3 / 4 완료 · 다음 21:00</span><span>09:00 · 12:30 · 18:00 · 21:00</span></div>')

# 7. dayhead
rep('<div class="dayhead"><h3>2026년 12월 23일 수요일</h3><span>11건 완료 · 17:15 기준 · 예정 5회차</span></div>',
    '<div class="dayhead"><h3>2026년 12월 23일 수요일</h3><span>12건 완료 · 18:35 기준 · 예정 4회차</span></div>')

# 8. planned section: header + remove planned 18:00 line
rep('<div class="sechead"><h3>오늘 예정 루틴</h3><span>5회차 남음 · 18:00 쿠파스 3회차부터 · 22:20 마감</span></div>',
    '<div class="sechead"><h3>오늘 예정 루틴</h3><span>4회차 남음 · 19:30 OGQ 제작 2회차부터 · 22:20 마감</span></div>')
remove_line('      <div class="ev"><time>18:00</time><span class="dot"></span><div class="body"><b>쿠파스 3회차 — 예정</b>')

# 9. timeline: demote 17:00, add 18:00 completed after it
rep('      <div class="ev hot"><time>17:00</time>', '      <div class="ev"><time>17:00</time>')
ev1800 = ('      <div class="ev hot"><time>18:00</time><span class="dot"></span><div class="body">'
          '<b>🧵 쿠파스 3회차 — 에스위두 무타공 수납형 강력접착 드라이기 거치대 (12,980원 · 로켓배송)</b><span>'
          '스레드 https://www.threads.com/@goat__gogo/post/DhSSeyhFrlF · 인스타 릴스 https://www.instagram.com/goat__gogo/reel/DhSS8HAhENj/ (프로필 93→94) · '
          '인포크링크 맨 위 💨 카드 · 단축링크 link.coupang.com/a/jIikckQFTo · '
          '4UPrice 12-23·로우차트 12-21·셰어인포 12-21·다나와 12-22 교차 확인 12,980원·로켓배송 · '
          '못 안 뚫고 붙이는 무타공(강력접착)·위쪽 수납칸·140×96×135mm·그레이 · '
          '모션영상 7.60초·첫 프레임 “욕실에 이거 붙였더니 드라이기 자리 생김ㅋㅋ” · 첫 댓글 쿠팡 카드 · '
          '스레드 30일 조회수 118,077·조회한 사람 91,322·반응 1,203·순 팔로워 +11.</span></div></div>')
m = re.search(r'      <div class="ev"><time>17:00</time>.*?</div></div>\n', s)
if not m:
    raise SystemExit('17:00 timeline event not found')
s = s[:m.end()] + ev1800 + '\n' + s[m.end():]

# 10. JS: command sub
rep('완료 — 지금은 11건 완료에 예정 5회차예요. 다음은 18:00 쿠파스 3회차예요.',
    '완료, 18:00 쿠파스 3회차(에스위두 무타공 수납형 강력접착 드라이기 거치대, 그레이 — 12,980원·로켓배송, 스레드·인포크링크·인스타 릴스 3채널, 모션영상 7.60초, 30일 조회수 118,077·조회한 사람 91,322·반응 1,203·순 팔로워 +11) 완료 — 지금은 12건 완료에 예정 4회차예요. 다음은 21:00 쿠파스 4회차예요.')

# 11. JS: work items
rep("        ['18:00','쿠파스 3회차 — 예정'],",
    "        ['18:00','쿠파스 3회차 완료 — 에스위두 무타공 수납형 강력접착 드라이기 거치대, 그레이 12,980원·로켓배송, 스레드·인포크·인스타 3채널, 모션영상 7.60초, 30일 조회수 118,077·조회한 사람 91,322·반응 1,203·순 팔로워 +11'],")

# 12. JS: coupang part
rep("      name: '쿠파스 파트', tags: [['g','@goat__gogo'],['','오늘 2/4 · 다음 18:00']],",
    "      name: '쿠파스 파트', tags: [['g','@goat__gogo'],['','오늘 3/4 · 다음 21:00']],")
rep('12:30 2회차는 쉿크릿 귓속말 이미지 게임(10,840원·로켓배송)을 스레드·인포크링크·인스타 릴스에 올렸어요. 다음 18:00 3회차는 앞선 회차와 겹치지 않는 새 상품으로 갈게요.',
    '12:30 2회차는 쉿크릿 귓속말 이미지 게임(10,840원·로켓배송), 18:00 3회차는 에스위두 무타공 수납형 강력접착 드라이기 거치대(12,980원·로켓배송)를 스레드·인포크링크·인스타 릴스에 올렸어요. 다음 21:00 4회차는 앞선 회차와 겹치지 않는 새 상품으로 갈게요.')
rep("        ['18:00','3회차 — 예정, 세 채널 동시 발행'],",
    "        ['18:00','3회차 완료 — 에스위두 무타공 수납형 강력접착 드라이기 거치대, 그레이 12,980원·로켓배송, 3채널, 모션영상 7.60초'],")

assert s != orig
open(P, 'w', encoding='utf-8').write(s)
print('changed bytes:', len(s) - len(orig))

# esprima syntax check on every inline script
scripts = re.findall(r'<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>', s, re.S)
ok = 0
for sc in scripts:
    if sc.strip():
        esprima.parseScript(sc)
        ok += 1
print('inline scripts parsed:', ok, '/', len(scripts))

for kw in ['17:15 기준', '11건 완료', '예정 5회차', '18:35 기준', '12건 완료', '예정 4회차',
           '2 / 4 · 다음 18:00', '3 / 4 · 다음 21:00', '오늘 2/4 · 다음 18:00', '오늘 3/4 · 다음 21:00',
           'width:50%', 'width:75%', '5회차 남음', '4회차 남음', '쿠파스 3회차 — 예정',
           '11건 완료에 예정 5회차', '12건 완료에 예정 4회차',
           '김선복', '선복', '화성', '청주', '피자헛', '피신부부',
           'ppuneeppunee', 'tistory', 'didirididi', 'kimsb2974', '찬웅']:
    c = s.count(kw)
    if c:
        print('KW', kw, c)
