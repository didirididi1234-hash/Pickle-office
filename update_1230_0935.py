# -*- coding: utf-8 -*-
"""피클 비서실 2026-12-30 (수) 09:35 갱신 — 09:00 쿠파스 1회차(1/4) 완료.

상품: 이지하임 6켤레 남녀공용 두꺼운 기모 방한 겨울 양말 세트 · 7,900원 · 로켓배송.
가격: 4UPrice(12-29 7,900원) · lowestprice.kr(12-29 7,900원) · 바닥가(12-29 7,900원) 3곳 일치.
스레드·인포크링크·인스타 릴스 세 채널 발행 완료. 인스타 게시물 119 → 120.
30일 조회수 129,451 · 조회한 사람 101,351 · 반응 1,106 · 순 팔로워 +6.
오늘 정기 16건 · 2건 완료 · 예정 14회차 · 쿠파스 1 / 4 · 다음 12:30.
익명화: 실명·도시명·매장명·이메일·블로그 URL·타인 핸들 없음('대표님'만).
"""
import re
import shutil
import esprima

P = 'index.html'
shutil.copyfile(P, 'po_index_20261230_0935_pre.bak')
s = open(P, encoding='utf-8').read()
orig = s


def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        raise SystemExit(f'expected {count} got {n} for: {old[:160]!r}')
    s = s.replace(old, new)


# 1. badge
rep('<span class="badge">2026-12-30 (수) · 08:30 기준 · 오늘 정기 16건 · 1건 완료 · 예정 15회차</span>',
    '<span class="badge">2026-12-30 (수) · 09:35 기준 · 오늘 정기 16건 · 2건 완료 · 예정 14회차</span>')

# 2. headline
rep('<h2>대표님, 08:00 티스토리 글 올렸어 — 2027년부터 이렇게 달라집니다, 월세 세액공제 1,400만 원·아동수당 10세 미만·연차 반일</h2>',
    '<h2>대표님, 09:00 쿠파스 1회차 나갔어 — 이지하임 기모 방한 양말 6켤레 7,900원, 세 채널 동시 발행ㅋㅋ</h2>')

# 3. new 09:35 paragraph before the 08:24 tistory paragraph
p0935 = ('      <p><b>09:35</b> <b>쿠파스 1회차 발행</b> — 09:00 회차도 세 채널에 올렸어. 상품은 '
         '<b>이지하임 6켤레 남녀공용 두꺼운 기모 방한 겨울 양말 세트</b>(<b>7,900원</b> · 로켓배송) — 6켤레 세트에 기모 안감 양말이야. '
         '가격은 4UPrice(12-29 갱신 7,900원·로켓배송)·lowestprice.kr(12-29 확인 7,900원)·바닥가(12-29 13:58 확인 7,900원) '
         '<b>3곳이 7,900원 일치</b>. 9:16 모션영상 7.60초(첫 프레임 ‘발 시려서 못 살겠다 이거 하나면 끝ㅋㅋ’·흰 바탕·검정 글씨 자막)로 '
         '스레드·인포크링크·인스타 릴스 세 채널에 같이 올렸어. 첫 댓글에 단축 링크와 공정위 문구, 인포크는 맨 위 카드 '
         '‘🧦 이지하임 기모 방한 양말 6켤레 세트 (7,900원)’·인스타 게시물은 <b>120개</b>가 됐어. 30일 지표는 '
         '<b>조회수 129,451·조회한 사람 101,351·반응 1,106·순 팔로워 +6</b>이야. 오늘 쿠파스 <b>1 / 4</b>, 다음은 12:30 2회차야.</p>\n')
anchor = '      <p>08:24 <b>티스토리 수익형 글 공개 발행</b>'
i = s.find(anchor)
if i < 0:
    raise SystemExit('08:24 paragraph not found')
s = s[:i] + p0935 + s[i:]

# 4. today paragraph
rep('지금은 <b>1건 완료 · 예정 15회차</b>야. 06:05 <b>아침 브리핑</b>으로 수요일 아침을 열었고, 08:24 <b>티스토리 수익형 글</b>을 공개 발행했어 — 이어서 09:00 쿠파스 1회차부터 22:20 밤 수다까지 차례로 돌아.',
    '지금은 <b>2건 완료 · 예정 14회차</b>야. 06:05 <b>아침 브리핑</b>으로 수요일 아침을 열었고, 08:24 <b>티스토리 수익형 글</b>을 공개 발행했어 — 09:35 <b>쿠파스 1회차</b>(이지하임 기모 방한 양말 · 7,900원)까지 나갔어. 이어서 10:00 예능부터 22:20 밤 수다까지 차례로 돌아.')

# 5. current status numbers
rep('인스타 게시물은 <b>119개</b>야. 스레드 30일 지표는 <b>조회수 131,183 · 조회한 사람 102,555 · 반응 1,192 · 순 팔로워 +6</b>이야.</p>',
    '인스타 게시물은 <b>120개</b>야. 스레드 30일 지표는 <b>조회수 129,451 · 조회한 사람 101,351 · 반응 1,106 · 순 팔로워 +6</b>이야.</p>')
rep('17:00 <b>13회차</b>는 빈 슬롯 확인을 먼저 해. 인스타 게시물은 <b>119개</b>야.</p>',
    '17:00 <b>13회차</b>는 빈 슬롯 확인을 먼저 해. 인스타 게시물은 <b>120개</b>야.</p>')

# 6. work tab header
rep('<h3>7개 파트 정기 루틴</h3><span>12-30 08:30 기준</span>',
    '<h3>7개 파트 정기 루틴</h3><span>12-30 09:35 기준</span>')

# 7. coupang card block edit (slice)
a = s.find('<div class="card part">\n      <div class="ph">\n        <div class="pico">🧵</div>')
b = s.find('<div class="card part">\n      <div class="ph">\n        <div class="pico">💬</div>')
if a < 0 or b < 0 or b <= a:
    raise SystemExit('coupang card block not found')
card = s[a:b]

old_state = '<div class="state">0 / 4 · 다음 09:00</div>'
new_state = '<div class="state">1 / 4 · 다음 12:30</div>'
if card.count(old_state) != 1:
    raise SystemExit('coupang state not found')
card = card.replace(old_state, new_state)

old_times = '<div class="times"><span class="t now">09:00</span><span class="t">12:30</span>'
new_times = '<div class="times"><span class="t done">09:00</span><span class="t now">12:30</span>'
if card.count(old_times) != 1:
    raise SystemExit('coupang times not found')
card = card.replace(old_times, new_times)

old_desc_tail = ('<b>09:00 1회차 상품부터 골라서 바로 올릴게</b> — 어제 네 축(하루박스 1+1 아동 자동차 겨울 장갑·블럭마트 파스텔 욕실의자·'
                 '곰돌이샵 곰돌이 부클 방한 슬리퍼·MDC 말랑베어 샴푸캡)과 겹치지 않는 새 상품으로 고를게. 인스타 게시물은 <b>119개</b>에서 시작해. '
                 '파트너스 상품검색 API가 막혀 있으면 오늘도 가격비교 교차 확인값만 쓸게.</div>')
new_desc_tail = ('<b>09:35 1회차는 이지하임 6켤레 남녀공용 두꺼운 기모 방한 겨울 양말 세트</b>(7,900원 · 로켓배송)를 발행 — '
                 '4UPrice(12-29)·lowestprice.kr(12-29)·바닥가(12-29 13:58) 3곳 7,900원 일치, 9:16 모션영상 7.60초'
                 '(첫 프레임 ‘발 시려서 못 살겠다 이거 하나면 끝ㅋㅋ’·흰 바탕·검정 글씨)로 세 채널에 같이 올렸어. '
                 '첫 댓글 단축 링크·공정위 문구·쿠팡 카드 확인, 인포크 맨 위 카드 ‘🧦 이지하임 기모 방한 양말 6켤레 세트 (7,900원)’, '
                 '인스타 게시물은 <b>120개</b>. 다음은 <b>12:30 2회차</b>야.</div>')
if card.count(old_desc_tail) != 1:
    raise SystemExit('coupang desc tail not found')
card = card.replace(old_desc_tail, new_desc_tail)

if card.count('<div class="bar"><i style="width:0%"></i></div>') != 1:
    raise SystemExit('coupang bar not found')
card = card.replace('<div class="bar"><i style="width:0%"></i></div>', '<div class="bar"><i style="width:25%"></i></div>')
if card.count('<div class="barlab"><span>오늘 0 / 4 완료 · 다음 09:00</span>') != 1:
    raise SystemExit('coupang barlab not found')
card = card.replace('<div class="barlab"><span>오늘 0 / 4 완료 · 다음 09:00</span>',
                    '<div class="barlab"><span>오늘 1 / 4 완료 · 다음 12:30</span>')
s = s[:a] + card + s[b:]

# 8. dayhead
rep('<div class="dayhead"><h3>2026년 12월 30일 수요일</h3><span>1건 완료 · 08:30 기준 · 예정 15회차</span></div>',
    '<div class="dayhead"><h3>2026년 12월 30일 수요일</h3><span>2건 완료 · 09:35 기준 · 예정 14회차</span></div>')

# 9. timeline: demote 08:24 hot, append 09:00 hot event
rep('<div class="ev hot"><time>08:24</time>', '<div class="ev"><time>08:24</time>')
ev0900 = ('      <div class="ev hot"><time>09:00</time><span class="dot"></span><div class="body">'
          '<b>🧵 쿠파스 1회차 완료 — 이지하임 기모 방한 양말 6켤레 세트 7,900원</b><span>'
          '이지하임 6켤레 남녀공용 두꺼운 기모 방한 겨울 양말 세트(7,900원 · 로켓배송) — 4UPrice(12-29)·lowestprice.kr(12-29)·바닥가(12-29 13:58) 3곳 7,900원 일치. '
          '9:16 모션영상 7.60초(첫 프레임 ‘발 시려서 못 살겠다 이거 하나면 끝ㅋㅋ’·흰 바탕·검정 글씨) + 대표 이미지로 스레드 동시 첨부(오디오 ‘재생 중’), '
          '첫 댓글 단축 링크·공정위 문구·쿠팡 카드 ‘이지하임 6켤레 남녀공용 두꺼운 기모 방한 겨울 양말 세트 - 양말 | 쿠팡’, '
          '인포크 공개페이지 맨 위 카드 ‘🧦 이지하임 기모 방한 양말 6켤레 세트 (7,900원)’, 인스타 릴스 1회 통과·프로필 게시물 119 → 120 · 그리드 첫 칸 후킹 프레임, '
          '30일 조회수 129,451·조회한 사람 101,351·반응 1,106·순 팔로워 +6. 오늘 쿠파스 1 / 4 · 다음 12:30.</span></div></div>')
marker = '\n    </div>\n\n\n    <div class="sechead"><h3>오늘 예정 루틴</h3>'
j = s.find(marker)
if j < 0:
    raise SystemExit('timeline close not found')
s = s[:j] + '\n' + ev0900 + s[j:]

# 10. planned heading + remove 09:00 planned row
rep('<div class="sechead"><h3>오늘 예정 루틴</h3><span>15회차 남음 · 09:00 쿠파스 1회차부터 · 22:20 마감</span></div>',
    '<div class="sechead"><h3>오늘 예정 루틴</h3><span>14회차 남음 · 10:00 예능·연예 10편부터 · 22:20 마감</span></div>')
rep('      <div class="ev"><time>09:00</time><span class="dot"></span><div class="body"><b>쿠파스 1회차 — 예정</b><span>상품 선정부터 · 어제 네 축(하루박스 아동 자동차 겨울 장갑·블럭마트 파스텔 욕실의자·곰돌이샵 곰돌이 부클 슬리퍼·MDC 말랑베어 샴푸캡)과 겹치지 않는 새 상품 · 인스타 게시물 119→120</span></div></div>\n', '')

# 11. JS: command sub tail
rep("지금은 1건 완료·예정 15회차예요.',",
    "09:35 쿠파스 1회차(이지하임 기모 방한 양말 · 7,900원 · 로켓배송, 3채널, 모션영상 7.60초, 인스타 게시물 119→120, "
    "30일 조회수 129,451·조회한 사람 101,351·반응 1,106·순 팔로워 +6)도 달아 오늘 쿠파스 1/4이에요. 지금은 2건 완료·예정 14회차예요.',")

# 12. JS: command item 09:00
rep("        ['09:00','쿠파스 1회차 — 예정, 어제 네 상품(하루박스 겨울 장갑·블럭마트 욕실의자·곰돌이 부클 슬리퍼·말랑베어 샴푸캡)과 겹치지 않는 새 상품, 인스타 게시물 119→120'],",
    "        ['09:35','쿠파스 1회차 완료 — 이지하임 6켤레 기모 방한 겨울 양말 7,900원(로켓배송), 3채널, 모션영상 7.60초, 인스타 게시물 119→120'],\n"
    "        ['09:00','쿠파스 1회차 완료(09:35) — 이지하임 기모 방한 양말 7,900원(로켓배송), 3채널, 오늘 쿠파스 1/4'],")

# 13. JS: coupang part tags
rep("tags: [['g','@goat__gogo'],['','오늘 0/4 · 다음 09:00']],",
    "tags: [['g','@goat__gogo'],['','오늘 1/4 · 다음 12:30']],")

# 14. JS: coupang part sub
rep('아직 시작 전이라 09:00 1회차 상품부터 골라서 올릴게요.',
    '09:35 1회차로 이지하임 기모 방한 양말(7,900원 · 로켓배송)을 세 채널에 발행했어요.')
rep('인스타 게시물은 119개에서 시작해요.',
    '인스타 게시물은 120개가 됐어요(30일 조회수 129,451·조회한 사람 101,351·반응 1,106·순 팔로워 +6).')

# 15. JS: coupang part items 09:00
rep("        ['09:00','1회차 — 예정, 상품 선정부터'],",
    "        ['09:35','1회차 완료 — 이지하임 기모 방한 양말 7,900원(로켓배송), 3채널, 모션영상 7.60초, 인스타 119→120'],\n"
    "        ['09:00','1회차 완료(09:35) — 이지하임 기모 방한 양말 7,900원(로켓배송), 3채널, 오늘 쿠파스 1/4'],")

assert s != orig
open(P, 'w', encoding='utf-8').write(s)
print('changed chars:', len(s) - len(orig))

scripts = re.findall(r'<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>', s, re.S)
ok = 0
for sc in scripts:
    if sc.strip():
        esprima.parseScript(sc)
        ok += 1
print('inline scripts parsed:', ok, '/', len(scripts))

bad = []
for pat in ['김선복', '선복 님', '선복', '화성', '청주', '금천광장', '피자헛', '피신부부', 'ppuneeppunee', 'didirididi', 'storystory',
            'mukdidi79', 'kimsb2974', 'yangjuni', '010-9367', '9367-2974', '박찬웅']:
    if pat in s:
        bad.append(pat)
print('anonymization hits:', bad)

checks = ['09:35 기준', '2건 완료', '예정 14회차', '1 / 4 · 다음 12:30', '오늘 1 / 4 완료 · 다음 12:30', 'width:25%',
          'ev hot"><time>09:00', 'ev"><time>08:24', '14회차 남음 · 10:00 예능·연예 10편부터', '12-30 09:35 기준',
          '이지하임', '7,900원', '129,451', '101,351', '1,106', '120개', '119 → 120',
          '1건 완료', '예정 15회차', '0 / 4 · 다음 09:00', 'width:0%', '쿠파스 1회차 — 예정']
for kw in checks:
    print(kw, s.count(kw))
