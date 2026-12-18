import re, sys

p = 'index.html'
s = open(p, encoding='utf-8').read()
orig = s

def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        raise SystemExit(f'expected {count} got {n} for: {old[:90]}')
    s = s.replace(old, new)

# 1. badge
rep('<span class="badge">2026-12-18 (금) · 10:00 기준 · 오늘 정기 14건 · 3건 완료 · 예정 11회차</span>',
    '<span class="badge">2026-12-18 (금) · 10:45 기준 · 오늘 정기 14건 · 4건 완료 · 예정 10회차</span>')

# 2. headline
rep('<h2>대표님, 10:00 예능 10편까지 나갔어 — 미스터트롯4 첫방 10.6%부터 오늘 밤 KBS 가요대축제까지</h2>',
    '<h2>대표님, 10:40 오전 수다까지 나갔어 — 뇌는 비번은 까먹고 흑역사는 4K로 재생한다잖아</h2>')

# 3. count line
rep('까지 — 지금은 <b>3건 완료 · 예정 11회차</b>야. 다음은 10:40 오전 수다, 그다음 12:30 쿠파스 2회차로 이어서 갈게.</p>',
    '까지 — 지금은 <b>4건 완료 · 예정 10회차</b>야. 다음은 11:20 개인 계정 댓글 1회차 5곳, 그다음 12:30 쿠파스 2회차로 이어서 갈게.</p>')

# 4. variety paragraph ending + new 10:40 paragraph after it
rep('<b>이걸로 오늘 3건 완료 — 다음은 10:40 오전 수다</b>야.</p>',
    '<b>다음은 11:20 개인 계정 댓글 1회차</b>야.</p>\n'
    '      <p>10:40 <b>오전 일상 수다 1회차</b>도 올렸어 — “사람 뇌는 진짜 이상함 / 어제 바꾼 비번은 바로 까먹으면서 / 10년 전 흑역사는 4K 화질로 재생됨”, 3줄 초단문 반말 드립이야. 링크·광고·시각 표현 없이 그대로 세 줄만 올라갔고, 지금은 답글 0이야. <b>오늘 수다는 1 / 3, 다음은 15:20</b>이고, 프로필 30일 지표는 조회수 <b>107,027</b>·조회한 사람 <b>83,499</b>·반응 <b>1,062</b>·순 팔로워 <b>+11</b>이야.</p>')

# OGQ paragraph: stale "10:40부터"
rep('일상 수다는 자리 잡은 <b>1~3줄 초단문 드립</b>으로 오늘도 10:40부터 시간 맞춰 쭉 돌릴게.',
    '일상 수다는 자리 잡은 <b>1~3줄 초단문 드립</b>으로 10:40 1회차도 3줄로 나갔고, 15:20·22:20도 시간 맞춰 쭉 돌릴게.')

# 5. dayhead
rep('<div class="dayhead"><h3>2026년 12월 18일 금요일</h3><span>3건 완료 · 10:00 기준 · 예정 11회차</span></div>',
    '<div class="dayhead"><h3>2026년 12월 18일 금요일</h3><span>4건 완료 · 10:45 기준 · 예정 10회차</span></div>')

# 6. timeline: insert 10:40 event and make 10:00 normal
ev1040 = ('      <div class="ev hot"><time>10:40</time><span class="dot"></span><div class="body">'
          '<b>스레드 오전 일상 수다 1회차 발행 완료 — “뇌는 비번은 까먹고 흑역사는 4K”</b><span>'
          '“사람 뇌는 진짜 이상함 / 어제 바꾼 비번은 바로 까먹으면서 / 10년 전 흑역사는 4K 화질로 재생됨” 3줄 초단문 반말 드립 · 링크·광고·시각 표현·사적 정보 없음, 줄바꿈 그대로 · '
          '스레드 https://www.threads.com/@goat__gogo/post/DhEmjz2E8dq 게시물 페이지 3줄 노출·답글 0 확인 · '
          '프로필 30일 조회수 107,027·조회한 사람 83,499·반응 1,062·순 팔로워 +11. '
          '오늘 수다 1 / 3, 다음은 15:20.</span></div></div>\n')
rep('      <div class="ev hot"><time>10:00</time>', ev1040 + '      <div class="ev"><time>10:00</time>')

# 7. planned header + remove planned 10:40
rep('<div class="sechead"><h3>오늘 예정 루틴</h3><span>11회차 남음 · 10:40 오전 수다부터 · 22:20 마감</span></div>',
    '<div class="sechead"><h3>오늘 예정 루틴</h3><span>10회차 남음 · 11:20 개인 댓글부터 · 22:20 마감</span></div>')
rep('      <div class="ev"><time>10:40</time><span class="dot"></span><div class="body"><b>스레드 오전 일상 수다 1회차 — 예정</b><span>1~3줄 초단문 드립 · 광고·링크 없이 · 정해진 시각은 본문에 쓰지 않기</span></div></div>\n', '')

# 8. threads part card
rep('<div class="state">0 / 3 · 다음 10:40</div>', '<div class="state">1 / 3 · 다음 15:20</div>')
rep('<div class="times"><span class="t now">10:40</span><span class="t">15:20</span><span class="t">22:20</span></div>',
    '<div class="times"><span class="t done">10:40 완료</span><span class="t now">15:20</span><span class="t">22:20</span></div>')
rep('어제 쓴 치약·오타·횡단보도 축은 피해서 갈게. 달린 답글은 놓치지 않고 한 건씩 챙겨.</div>',
    '10:40 1회차는 “사람 뇌는 진짜 이상함 / 어제 바꾼 비번은 바로 까먹으면서 / 10년 전 흑역사는 4K 화질로 재생됨” 3줄로 나갔어. 달린 답글은 놓치지 않고 한 건씩 챙겨.</div>')
rep('      <div class="bar"><i style="width:0%"></i></div>\n      <div class="barlab"><span>오늘 0 / 3 완료 · 다음 10:40</span>',
    '      <div class="bar"><i style="width:33%"></i></div>\n      <div class="barlab"><span>오늘 1 / 3 완료 · 다음 15:20</span>')

# 9. work tab header
rep('<div class="sechead"><h3>6개 파트 정기 루틴</h3><span>12-18 10:00 기준</span></div>',
    '<div class="sechead"><h3>6개 파트 정기 루틴</h3><span>12-18 10:45 기준</span></div>')

# 10. JS: command sub
rep('도 보냈고, 이제 10:40 오전 수다, 11:20 개인 계정 5곳',
    '도 보냈고, 10:40 오전 수다 1회차(“사람 뇌는 진짜 이상함 / 어제 바꾼 비번은 바로 까먹으면서 / 10년 전 흑역사는 4K 화질로 재생됨” 3줄)까지 올렸어요. 이제 11:20 개인 계정 5곳')
rep('10:00 예능·연예 주절주절 10편까지 3건을 마치고, 지금은 예정 11회차예요.',
    '10:00 예능·연예 주절주절 10편, 10:40 스레드 오전 수다 1회차(수다 1/3·다음 15:20, 프로필 30일 조회수 107,027·조회한 사람 83,499·반응 1,062·순 팔로워 +11)까지 4건을 마치고, 지금은 예정 10회차예요.')

# 11. JS: command items
rep("        ['10:40','스레드 오전 일상 수다 1회차 — 예정, 1~3줄 초단문 드립'],",
    "        ['10:40','스레드 오전 일상 수다 1회차 완료 — 3줄 드립(뇌는 비번은 까먹고 흑역사는 4K), 답글 0, 수다 1/3·다음 15:20, 30일 조회수 107,027·조회한 사람 83,499·반응 1,062·순 팔로워 +11'],")

# 12. JS: chat pin
rep("name: '스레드수다 파트', tags: [['g','오늘 0/3 · 다음 10:40']],",
    "name: '스레드수다 파트', tags: [['g','오늘 1/3 · 다음 15:20']],")
rep("어제 쓴 치약·오타·횡단보도 축은 피해서 갈게요.',",
    "10:40 1회차는 “사람 뇌는 진짜 이상함 / 어제 바꾼 비번은 바로 까먹으면서 / 10년 전 흑역사는 4K 화질로 재생됨” 3줄로 올렸고 답글은 아직 0이에요.',")
rep("        ['10:40','1회차 — 예정, 1~3줄 초단문 드립'],",
    "        ['10:40','1회차 완료 — 3줄 드립(뇌는 비번은 까먹고 흑역사는 4K), 답글 0'],")

open(p, 'w', encoding='utf-8').write(s)
print('changed bytes:', len(s) - len(orig))
for kw in ('09:30', '11회차', '3건 완료', '10:00 기준', '0 / 3', '0/3', '10:40 오전 수다 — 예정', '다음 10:40'):
    hits = [l[:100] for l in s.split('\n') if kw in l]
    print(f'{kw!r}: {len(hits)}', hits[:4])
