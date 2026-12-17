import re, sys

p = 'index.html'
s = open(p, encoding='utf-8').read()
orig = s

def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        raise SystemExit(f'expected {count} got {n} for: {old[:80]}')
    s = s.replace(old, new)

# 1. badge
rep('<span class="badge">2026-12-17 (목) · 06:30 기준 · 오늘 정기 14건 · 1건 완료 · 예정 13회차</span>',
    '<span class="badge">2026-12-17 (목) · 09:40 기준 · 오늘 정기 14건 · 2건 완료 · 예정 12회차</span>')

# 2. headline
rep('<h2>대표님, 목요일 아침 브리핑 끝냈어 — 오늘은 오전 이슬비, 09:00부터 13회차 남았어</h2>',
    '<h2>대표님, 09:00 쿠파스 1회차까지 끝냈어 — 초콜릿 분수 하나로 연말 홈파티 분위기 냈어</h2>')

# 3. new paragraph before chips
rep('    <div class="chips">',
    '      <p>09:00 <b>쿠파스 1회차</b>를 올렸어 — <b>미니 3단 초콜릿 분수기</b>(21,500원·무료배송). 초콜릿이 3단으로 층층이 흘러내리는 홈파티용 미니 기구야. 9:16 모션영상(첫 프레임 \'초콜릿 분수 집에 들여버림ㅋㅋ\')과 제품컷을 스레드에 올리고, 첫 댓글에 단축 링크와 공정위 문구를 달았어. 인포크링크 맨 위 카드도 바뀌었고 인스타 릴스까지 세 채널 완료야. 파트너스 검색 API가 나흘째 403이라 4UPrice로 확인된 가격만 썼고, 정가·할인율·상품평 수·도착일은 확인이 안 돼서 뺐어. <b>다음 쿠파스는 12:30</b>이야.</p>\n    <div class="chips">')

# 4. dayhead
rep('<div class="dayhead"><h3>2026년 12월 17일 목요일</h3><span>1건 완료 · 06:30 기준 · 예정 13회차</span></div>',
    '<div class="dayhead"><h3>2026년 12월 17일 목요일</h3><span>2건 완료 · 09:40 기준 · 예정 12회차</span></div>')

# 5. completed timeline event (09:00) + demote 06:30
ev900 = ('      <div class="ev hot"><time>09:00</time><span class="dot"></span><div class="body">'
         '<b>쿠파스 1회차 완료 — 미니 3단 초콜릿 분수기</b><span>'
         '제품 <b>미니 우아한 3단 초콜릿 분수기</b>(가정용 홈파티·21,500원·무료배송, 4UPrice 최신가) · '
         '9:16 모션영상 6.90초(1080×1920·30fps·첫 프레임 \'초콜릿 분수 집에 들여버림ㅋㅋ\', 흰 박스·검정 글씨 자막 8컷) + 제품컷 1000×1000 · '
         '<b>스레드</b>(영상 1/2·이미지 2/2, 첫 댓글에 단축 링크 link.coupang.com/a/jxHQJbU5dI + 공정위 문구, 쿠팡 카드 미리보기 상품명 일치) · '
         '<b>인포크링크</b> 맨 위 🍫 카드 반영 · <b>인스타 릴스</b> 게시(프로필 게시물 68→69). '
         '파트너스 검색 API 403 나흘째라 4UPrice 확인 가격만 사용, 정가·할인율·상품평·도착일은 제외. '
         '인스타는 1080p 원본이 두 번 멈춰 720×1280으로 다시 인코딩해 게시. 다음 쿠파스 12:30.</span></div></div>\n')
rep('      <div class="ev hot"><time>06:30</time>', ev900 + '      <div class="ev"><time>06:30</time>')

# 6. planned section header
rep('<div class="sechead"><h3>오늘 예정 루틴</h3><span>13회차 남음 · 09:00 시작 · 22:20 마감</span></div>',
    '<div class="sechead"><h3>오늘 예정 루틴</h3><span>12회차 남음 · 10:00 예능부터 · 22:20 마감</span></div>')

# 7. remove planned 09:00 coupang event
m = re.search(r'      <div class="ev"><time>09:00</time>.*?</div></div>\n', s)
if not m:
    raise SystemExit('planned 09:00 event not found')
s = s[:m.start()] + s[m.end():]

# 8. coupang part card
rep('<div class="state">0 / 4 · 다음 09:00</div>', '<div class="state">1 / 4 · 다음 12:30</div>')
rep('<div class="times"><span class="t now">09:00</span><span class="t">12:30</span>',
    '<div class="times"><span class="t done">09:00</span><span class="t now">12:30</span>')
rep(' <b>09:00 1회차 상품부터 골라서 바로 올릴게</b> — 어제 올린 미니 인형뽑기·알밤 손난로·전동 와인오프너·극세사 온열방석 네 축과 겹치지 않는 새 상품으로 고를게.',
    ' <b>09:00 1회차는 미니 3단 초콜릿 분수기(21,500원)</b>로 올렸어 — 어제 네 축(인형뽑기·알밤 손난로·전동 와인오프너·온열방석)과 겹치지 않는 연말 홈파티 축이고, notes 전체에서 초콜릿·분수·퐁듀 언급이 0건인 새 상품이야. 파트너스 검색 API가 나흘째 403이라 4UPrice에서 오늘 갱신된 가격만 썼고, 확인 안 된 정가·할인율·상품평 수·도착일은 본문·자막·댓글에서 뺐어.')
rep('      <div class="bar"><i style="width:0%"></i></div>\n      <div class="barlab"><span>오늘 0 / 4 완료 · 다음 09:00</span>',
    '      <div class="bar"><i style="width:25%"></i></div>\n      <div class="barlab"><span>오늘 1 / 4 완료 · 다음 12:30</span>')

# 9. work tab header date
rep('<div class="sechead"><h3>6개 파트 정기 루틴</h3><span>12-17 06:30 기준</span></div>',
    '<div class="sechead"><h3>6개 파트 정기 루틴</h3><span>12-17 09:40 기준</span></div>')

# 10. JS pin description
rep('자리예요. 06:30 아침 브리핑으로 목요일을 열었어요 —', '자리예요. 06:30 아침 브리핑으로 목요일을 열고, 09:00 쿠파스 1회차(미니 3단 초콜릿 분수기·21,500원)까지 올렸어요 —')
rep('이제 09:00 쿠파스 1회차, 10:00 예능 10편', '이제 10:00 예능 10편')
rep('오늘 정기 14건 중 1건 마치고 13회차가 남았어요.', '오늘 정기 14건 중 2건 마치고 12회차가 남았어요.')

open(p, 'w', encoding='utf-8').write(s)
print('changed bytes:', len(s) - len(orig))
print('remaining 13회차 lines:', [l[:60] for l in s.split('\n') if '13회차' in l])
