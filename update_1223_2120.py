# -*- coding: utf-8 -*-
"""피클 비서실 2026-12-23 (수) 21:20 갱신 — 21:00 쿠파스 4회차(체리닷컴 디폼블럭 브라운 카피바라) 완료.

(공개 페이지 익명화 원칙: 실명·도시·매장·이메일·티스토리·타인 핸들 없음, '대표님'만)

집계: 오늘 정기 16건 기준.
- 21:00 쿠파스 4회차: 체리닷컴 귀여운 동물 친구들 디폼블럭 나노블록 모음 대형, 브라운 카피바라 — 23,500원 · 로켓배송.
  스레드·인포크링크·인스타 릴스 세 채널, 모션영상 7.60초(첫 프레임 "5천 조각 쌓아서 / 카피바라 만듦ㅋㅋ").
  단축 링크 link.coupang.com/a/jIuS99Eb80.
- 14건 완료 · 예정 2회차 (19:30 OGQ 제작 2회차 선택 대기, 22:20 밤 수다 3회차).
"""
import re
import shutil
import esprima

P = 'index.html'
shutil.copyfile(P, 'po_index_20261223_2120_pre.bak')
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
rep('<span class="badge">2026-12-23 (수) · 20:12 기준 · 오늘 정기 16건 · 13건 완료 · 예정 3회차</span>',
    '<span class="badge">2026-12-23 (수) · 21:20 기준 · 오늘 정기 16건 · 14건 완료 · 예정 2회차</span>')

# 2. headline
rep_line('      <h2>대표님, 20:00 개인 계정 댓글 3회차까지 나갔어',
         '      <h2>대표님, 21:00 쿠파스 4회차까지 나갔어 — 카피바라 디폼블럭 23,500원ㅋ</h2>')

# 3. office summary count sentence
rep('까지 — 지금은 <b>13건 완료 · 예정 3회차</b>야.',
    '까지 — 지금은 <b>14건 완료 · 예정 2회차</b>야.')
rep('18:00 <b>쿠파스 3회차</b>는 <b>에스위두 무타공 수납형 강력접착 드라이기 거치대, 그레이</b>(12,980원·로켓배송)로 스레드·인포크링크·인스타 릴스 세 채널에 올려 <b>쿠파스 3 / 4</b>가 됐어.',
    '18:00 <b>쿠파스 3회차</b>는 <b>에스위두 무타공 수납형 강력접착 드라이기 거치대, 그레이</b>(12,980원·로켓배송), 21:00 <b>쿠파스 4회차</b>는 <b>체리닷컴 귀여운 동물 친구들 디폼블럭 나노블록 모음 대형, 브라운 카피바라</b>(23,500원·로켓배송)로 스레드·인포크링크·인스타 릴스 세 채널에 올려 <b>쿠파스 4 / 4 · 오늘 마감</b>이 됐어.')
rep('다음 정기 회차는 <b>21:00 쿠파스 4회차</b>야. 19:30 <b>OGQ 스티커 제작 2회차</b>는 후보를 보내고 선택을 기다리는 중이야.',
    '다음 정기 회차는 <b>22:20 밤 일상 수다 3회차</b>야. 19:30 <b>OGQ 스티커 제작 2회차</b>는 후보를 보내고 선택을 기다리는 중이야.')
rep('18:00 <b>쿠파스 3회차</b>는 <b>에스위두 무타공 수납형 강력접착 드라이기 거치대</b>로 세 채널에 올렸어.</p>',
    '18:00 <b>쿠파스 3회차</b>는 <b>에스위두 무타공 수납형 강력접착 드라이기 거치대</b>, 21:00 <b>쿠파스 4회차</b>는 <b>체리닷컴 디폼블럭 브라운 카피바라</b>로 세 채널에 올렸어.</p>')

# 4. add 21:00 paragraph after the 20:00 paragraph
anchor20 = '다음 정기 루틴은 21:00 쿠파스 4회차</b>야.</p>'
pg2100 = ('      <p>21:00 <b>쿠파스 4회차</b> — <b>체리닷컴 귀여운 동물 친구들 디폼블럭 나노블록 모음 대형, 브라운 카피바라</b> <b>23,500원 · 로켓배송</b>. '
          '머리 위에 주황 열매를 올린 브라운 카피바라를 만드는 대형 디폼블럭이야(5,000피스 · 완성 사이즈 350×180×200mm). '
          '곰돌이·거위·너구리·호랑이·고양이·구미호·판다·토끼 등 10종 옵션이 있고 옵션별 가격이 달라. '
          '가격은 4UPrice 12-21·딸칵·최저가·굿Buy 12-22·타이밍에서 23,500원으로 교차 확인했고, 오늘 쿠팡 PDP는 첫 시도부터 막혀 정가·상품평 수·도착일은 뺐어. '
          '9:16 모션영상 7.60초(첫 프레임 “5천 조각 쌓아서 / 카피바라 만듦ㅋㅋ”, 흰 바탕·검정 글씨) + 제품 이미지로 '
          '스레드 https://www.threads.com/@goat__gogo/post/DhSmjUzE6Ta · 인포크링크 맨 위 🐹 카드(https://link.inpock.com/goat__gogo) · '
          '인스타 릴스 https://www.instagram.com/goat__gogo/reel/DhSm9cVh9mM/ (프로필 94→95) 세 채널에 올렸어. '
          '단축 링크는 link.coupang.com/a/jIuS99Eb80, 첫 댓글에 가격·특징·링크·공정위 문구와 쿠팡 카드까지 확인했어. '
          '게시 후 오디오 토글이 꺼져 있어 다시 재생 중으로 돌려놨어. 프로필 30일 지표는 조회수 <b>118,077</b>·조회한 사람 <b>91,322</b>·반응 <b>1,203</b>·순 팔로워 <b>+11</b>이야. '
          '<b>이걸로 쿠파스 4 / 4 완료 · 오늘 쿠파스 마감 — 다음 정기 루틴은 22:20 밤 일상 수다 3회차</b>야.</p>')
insert_after_line(anchor20, pg2100)

# 5. work tab header
rep('<div class="sechead"><h3>7개 파트 정기 루틴</h3><span>12-23 20:12 기준</span></div>',
    '<div class="sechead"><h3>7개 파트 정기 루틴</h3><span>12-23 21:20 기준</span></div>')

# 6. coupang part card
rep('        <div class="state">3 / 4 · 다음 21:00</div>', '        <div class="state">4 / 4 · 오늘 마감</div>')
rep('<div class="times"><span class="t done">09:00</span><span class="t done">12:30</span><span class="t done">18:00</span><span class="t now">21:00</span></div>',
    '<div class="times"><span class="t done">09:00</span><span class="t done">12:30</span><span class="t done">18:00</span><span class="t done">21:00</span></div>')
rep('<b>09:00 1회차는 위드올리비아 겨울 코듀로이 방한 귀달이모자 19,600원·로켓배송, 12:30 2회차는 쉿크릿 귓속말 이미지 게임 10,840원·로켓배송, 18:00 3회차는 에스위두 무타공 수납형 강력접착 드라이기 거치대 12,980원·로켓배송으로 완료</b> — 겨울 방한 패션·연말 술자리 이미지 게임·욕실 정리 꿀템 축. <b>21:00 4회차</b>는 앞선 회차와 겹치지 않는 새 상품으로 골라 올릴게.',
    '<b>09:00 1회차는 위드올리비아 겨울 코듀로이 방한 귀달이모자 19,600원·로켓배송, 12:30 2회차는 쉿크릿 귓속말 이미지 게임 10,840원·로켓배송, 18:00 3회차는 에스위두 무타공 수납형 강력접착 드라이기 거치대 12,980원·로켓배송, 21:00 4회차는 체리닷컴 귀여운 동물 친구들 디폼블럭 브라운 카피바라 23,500원·로켓배송으로 완료 — 오늘 4 / 4 마감</b> — 겨울 방한 패션·연말 술자리 이미지 게임·욕실 정리 꿀템·귀여운 만들기 키트 축.')
rep('      <div class="bar"><i style="width:75%"></i></div>\n      <div class="barlab"><span>오늘 3 / 4 완료 · 다음 21:00</span><span>09:00 · 12:30 · 18:00 · 21:00</span></div>',
    '      <div class="bar"><i style="width:100%"></i></div>\n      <div class="barlab"><span>오늘 4 / 4 완료 · 오늘 마감</span><span>09:00 · 12:30 · 18:00 · 21:00</span></div>')

# 7. dayhead
rep('<div class="dayhead"><h3>2026년 12월 23일 수요일</h3><span>13건 완료 · 20:12 기준 · 예정 3회차</span></div>',
    '<div class="dayhead"><h3>2026년 12월 23일 수요일</h3><span>14건 완료 · 21:20 기준 · 예정 2회차</span></div>')

# 8. planned section: header + remove planned 21:00 line
rep('<div class="sechead"><h3>오늘 예정 루틴</h3><span>3회차 남음 · 19:30 OGQ 제작 2회차(선택 대기)부터 · 22:20 마감</span></div>',
    '<div class="sechead"><h3>오늘 예정 루틴</h3><span>2회차 남음 · 19:30 OGQ 제작 2회차(선택 대기)부터 · 22:20 마감</span></div>')
remove_line('      <div class="ev"><time>21:00</time><span class="dot"></span><div class="body"><b>쿠파스 4회차 — 예정</b>')

# 9. timeline: demote 20:00, add 21:00 completed after it
rep('      <div class="ev hot"><time>20:00</time>', '      <div class="ev"><time>20:00</time>')
ev2100 = ('      <div class="ev hot"><time>21:00</time><span class="dot"></span><div class="body">'
          '<b>🧵 쿠파스 4회차 — 체리닷컴 귀여운 동물 친구들 디폼블럭 나노블록 모음 대형, 브라운 카피바라 (23,500원 · 로켓배송)</b><span>'
          '스레드 https://www.threads.com/@goat__gogo/post/DhSmjUzE6Ta · 인스타 릴스 https://www.instagram.com/goat__gogo/reel/DhSm9cVh9mM/ (프로필 94→95) · '
          '인포크링크 맨 위 🐹 카드 · 단축링크 link.coupang.com/a/jIuS99Eb80 · '
          '4UPrice 12-21·딸칵·최저가·굿Buy 12-22·타이밍 교차 확인 23,500원·로켓배송 · '
          '5,000피스·완성 350×180×200mm·10종 옵션(브라운 카피바라) · '
          '모션영상 7.60초·첫 프레임 “5천 조각 쌓아서 카피바라 만듦ㅋㅋ” · 첫 댓글 쿠팡 카드 · '
          '스레드 30일 조회수 118,077·조회한 사람 91,322·반응 1,203·순 팔로워 +11.</span></div></div>')
m = re.search(r'      <div class="ev"><time>20:00</time>.*?</div></div>\n', s)
if not m:
    raise SystemExit('20:00 timeline event not found')
s = s[:m.end()] + ev2100 + '\n' + s[m.end():]

# 10. JS: command sub
rep('완료 — 지금은 13건 완료에 예정 3회차예요. 다음은 21:00 쿠파스 4회차예요.',
    '완료, 21:00 쿠파스 4회차(체리닷컴 귀여운 동물 친구들 디폼블럭 나노블록 모음 대형, 브라운 카피바라 — 23,500원·로켓배송, 스레드·인포크링크·인스타 릴스 3채널, 모션영상 7.60초, 30일 조회수 118,077·조회한 사람 91,322·반응 1,203·순 팔로워 +11) 완료 — 지금은 14건 완료에 예정 2회차예요. 다음은 22:20 밤 일상 수다 3회차예요.')

# 11. JS: command work items
rep("        ['21:00','쿠파스 4회차 — 예정'],",
    "        ['21:00','쿠파스 4회차 완료 — 체리닷컴 귀여운 동물 친구들 디폼블럭 나노블록 모음 대형, 브라운 카피바라 23,500원·로켓배송, 스레드·인포크·인스타 3채널, 모션영상 7.60초, 30일 조회수 118,077·조회한 사람 91,322·반응 1,203·순 팔로워 +11'],")

# 12. JS: coupang part tags
rep("      name: '쿠파스 파트', tags: [['g','@goat__gogo'],['','오늘 3/4 · 다음 21:00']],",
    "      name: '쿠파스 파트', tags: [['g','@goat__gogo'],['','오늘 4/4 · 오늘 마감']],")

# 13. JS: coupang part sub
rep('18:00 3회차는 에스위두 무타공 수납형 강력접착 드라이기 거치대(12,980원·로켓배송)를 스레드·인포크링크·인스타 릴스에 올렸어요. 다음 21:00 4회차는 앞선 회차와 겹치지 않는 새 상품으로 갈게요.',
    '18:00 3회차는 에스위두 무타공 수납형 강력접착 드라이기 거치대(12,980원·로켓배송), 21:00 4회차는 체리닷컴 귀여운 동물 친구들 디폼블럭 나노블록 모음 대형, 브라운 카피바라(23,500원·로켓배송)를 스레드·인포크링크·인스타 릴스에 올렸어요. 오늘 4 / 4 마감이에요.')

# 14. JS: coupang part items
rep("        ['21:00','4회차 — 예정, 오늘 마지막 회차'],",
    "        ['21:00','4회차 완료 — 체리닷컴 귀여운 동물 친구들 디폼블럭 나노블록 모음 대형, 브라운 카피바라 23,500원·로켓배송, 3채널, 모션영상 7.60초'],")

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

for kw in ['20:12 기준', '13건 완료', '예정 3회차', '21:20 기준', '14건 완료', '예정 2회차',
           '3 / 4 · 다음 21:00', '4 / 4 · 오늘 마감', '오늘 3/4 · 다음 21:00', '오늘 4/4 · 오늘 마감',
           'width:75%', 'width:100%', '3회차 남음', '2회차 남음', '쿠파스 4회차 — 예정',
           '13건 완료에 예정 3회차', '14건 완료에 예정 2회차', '4회차 — 예정',
           '김선복', '선복', '화성', '청주', '피자헛', '피신부부',
           'ppuneeppunee', 'tistory', 'didirididi', 'kimsb2974', '찬웅']:
    c = s.count(kw)
    if c:
        print('KW', kw, c)
