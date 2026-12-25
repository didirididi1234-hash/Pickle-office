# -*- coding: utf-8 -*-
"""피클 비서실 2026-12-25 (금) 15:25 갱신 — 15:20 스레드 일상 수다 2/3 발행 완료.
오늘 정기 16건 · 8건 완료 · 예정 8회차. 다음 16:30 스레드 개인 계정 댓글 2회차.
익명화: 실명·도시명·매장명·이메일·티스토리 URL 없음('대표님'만)."""
import re
import shutil
import esprima

P = 'index.html'
shutil.copyfile(P, 'po_index_20261225_1525_pre.bak')
s = open(P, encoding='utf-8').read()
orig = s


def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        raise SystemExit(f'expected {count} got {n} for: {old[:160]!r}')
    s = s.replace(old, new)


# 1. badge
rep('<span class="badge">2026-12-25 (금) · 14:59 기준 · 오늘 정기 16건 · 7건 완료 · 예정 9회차</span>',
    '<span class="badge">2026-12-25 (금) · 15:25 기준 · 오늘 정기 16건 · 8건 완료 · 예정 8회차</span>')

# 2. headline
rep('<h2>대표님, OGQ 3탄 개구리 2건 흰 테두리 수정·재제출까지 마쳤어 — 심사 중 76건·심사반려 0건</h2>',
    '<h2>대표님, 15:20 스레드 일상 수다 2회차 올렸어 — 샤워하다 린스인지 헷갈리면 그날 컨디션 끝</h2>')

# 3. office summary: count sentence + next routine
rep('까지 — 지금은 <b>7건 완료 · 예정 9회차</b>야. 다음은 15:20 스레드 오후 일상 수다 2회차야. ',
    '까지 — 지금은 <b>8건 완료 · 예정 8회차</b>야. 다음은 16:30 스레드 개인 계정 댓글 2회차야. ')

# 3b. append 15:20 completed paragraph right after the 14:59 paragraph
p1459_end = ('새 심사 ID <b>1798178165570687</b>(정지) · <b>1798178326197895</b>(애니)로 다시 심사 중이고 '
             '기존 제목·설명·태그·AI 생성 표기는 그대로야. <b>판매중 0 · 심사 중 76건 · 심사반려 0건 · 판매중지 0</b>으로 돌아왔어.</p>\n')
p1520 = ('      <p>15:20 <b>스레드 일상 수다 2회차</b>를 올렸어 — ‘샤워할 때 눈 감고 짠 게 / 거품 안 나서 찝찝하면 백퍼 린스임 / '
         '그날 하루 컨디션 거기서 끝남’ 3줄 초단문 반말 드립이야. ‘게시 중...’ 표시 뒤 정상 게시됐고 게시물 페이지에서 3줄 그대로 노출·'
         '‘아직 답글이 없습니다’, 프로필 최상단 ‘1분’ 노출까지 확인했어. 스레드 30일 조회수 <b>129,302</b>·조회한 사람 <b>101,898</b>·'
         '반응 <b>1,254</b>·순 팔로워 <b>+11</b>. <b>이걸로 오늘 8건 완료 — 다음은 16:30 스레드 개인 계정 댓글 2회차</b>야.</p>\n')
rep(p1459_end, p1459_end + p1520)

# 4. work tab header
rep('<div class="sechead"><h3>7개 파트 정기 루틴</h3><span>12-25 14:59 기준</span></div>',
    '<div class="sechead"><h3>7개 파트 정기 루틴</h3><span>12-25 15:25 기준</span></div>')

# 5. 스레드 수다 part card (work tab)
rep('<div class="state">1 / 3 · 다음 15:20</div>', '<div class="state">2 / 3 · 다음 22:20</div>')
rep('<div class="times"><span class="t done">10:40</span><span class="t now">15:20</span><span class="t">22:20</span></div>',
    '<div class="times"><span class="t done">10:40</span><span class="t done">15:20</span><span class="t now">22:20</span></div>')
new_desc = ('      <div class="desc">오늘 10:40·15:20·22:20 세 회차 — 광고·링크 없이 일상 수다만, 정해진 시각은 본문에 쓰지 않고 옆 친구랑 얘기하듯 반말로. '
            '자리 잡은 <b>1~3줄 초단문 드립 스타일 그대로</b> — 길게 늘어놓지 않고 짧게 툭 던지는 방식. '
            '<b>10:40 1회차는 ‘산타가 굴뚝 없는 우리 집에 못 오는 이유 / 방금 진짜 알아냈음 / 현관문 비번을 안 알려줬기 때문임’, '
            '15:20 2회차는 ‘샤워할 때 눈 감고 짠 게 / 거품 안 나서 찝찝하면 백퍼 린스임 / 그날 하루 컨디션 거기서 끝남’ 3줄 드립으로 올렸어</b> — '
            '게시물 페이지 3줄 노출·답글 0. 다음 22:20 3회차는 최근 축(오늘 ‘산타·현관문 비번’, ‘샤워·샴푸·린스 헷갈림’, 어제 ‘택배 박스·장 보기·이어폰 줄 매듭’)과 '
            '겹치지 않는 새 소재로 갈게. 달린 답글은 놓치지 않고 한 건씩 챙겨.</div>\n')
m = re.search(r'^      <div class="desc">오늘 10:40·15:20·22:20 세 회차.*\n', s, re.M)
if not m:
    raise SystemExit('chat desc not found')
s = s[:m.start()] + new_desc + s[m.end():]
rep('      <div class="bar"><i style="width:33%"></i></div>\n'
    '      <div class="barlab"><span>오늘 1 / 3 완료 · 다음 15:20</span><span>10:40 · 15:20 · 22:20</span></div>',
    '      <div class="bar"><i style="width:67%"></i></div>\n'
    '      <div class="barlab"><span>오늘 2 / 3 완료 · 다음 22:20</span><span>10:40 · 15:20 · 22:20</span></div>')

# 6. dayhead
rep('<div class="dayhead"><h3>2026년 12월 25일 금요일</h3><span>7건 완료 · 14:59 기준 · 예정 9회차</span></div>',
    '<div class="dayhead"><h3>2026년 12월 25일 금요일</h3><span>8건 완료 · 15:25 기준 · 예정 8회차</span></div>')

# 7. timeline: demote 14:59 hot, append 15:20 completed hot right after it
rep('<div class="ev hot"><time>14:59</time>', '<div class="ev"><time>14:59</time>')
ev1520 = ('      <div class="ev hot"><time>15:20</time><span class="dot"></span><div class="body">'
          '<b>💬 스레드 오후 일상 수다 2회차 발행 완료</b><span>'
          '‘샤워할 때 눈 감고 짠 게 / 거품 안 나서 찝찝하면 백퍼 린스임 / 그날 하루 컨디션 거기서 끝남’ 3줄 초단문 반말 드립(브리프 그대로, 시각·링크·광고·사적 정보 없음) · '
          '‘게시 중...’ 표시 뒤 정상 게시(‘게시되었습니다’ 토스트는 포착 전 사라짐), 업로드 실패 토스트 없음·재게시 없음 · '
          '게시물 페이지 3줄 그대로 노출·‘아직 답글이 없습니다’ · 프로필 최상단 ‘1분’ 노출 확인 · '
          'https://www.threads.com/@goat__gogo/post/DhXINfwCYhe · '
          '스레드 30일 조회수 129,302·조회한 사람 101,898·반응 1,254·순 팔로워 +11 · '
          '다음은 16:30 스레드 개인 계정 댓글 2회차.</span></div></div>\n')
m = re.search(r'^      <div class="ev"><time>14:59</time>.*\n', s, re.M)
if not m:
    raise SystemExit('14:59 timeline event not found')
s = s[:m.end()] + ev1520 + s[m.end():]

# 8. planned section header + remove planned 15:20 chat event
rep('<div class="sechead"><h3>오늘 예정 루틴</h3><span>9회차 남음 · 15:20 스레드 오후 일상 수다 2회차부터 · 22:20 마감</span></div>',
    '<div class="sechead"><h3>오늘 예정 루틴</h3><span>8회차 남음 · 16:30 스레드 개인 계정 댓글 2회차부터 · 22:20 마감</span></div>')
rep('      <div class="ev"><time>15:20</time><span class="dot"></span><div class="body"><b>💬 스레드 오후 일상 수다 2회차 — 예정</b><span>1~3줄 초단문 드립 · 짧게 툭 던지기</span></div></div>\n', '')

# 9. JS: command sub
rep('15:20·22:20 일상 수다 2회,',
    '15:20 스레드 일상 수다 2회차(샤워할 때 눈 감고 짠 게·거품 안 나서 찝찝하면 백퍼 린스임·그날 하루 컨디션 거기서 끝남) 완료, 22:20 일상 수다 1회,')
rep('지금은 7건 완료에 예정 9회차예요.', '지금은 8건 완료에 예정 8회차예요.')

# 10. JS: command item
rep("        ['15:20','스레드 오후 일상 수다 2회차 — 예정'],\n        ['16:30','개인 계정 소통 댓글 2회차 5곳 — 예정'],",
    "        ['15:20','스레드 오후 일상 수다 2회차 완료 — 샤워할 때 눈 감고 짠 게·거품 안 나서 찝찝하면 백퍼 린스임·그날 하루 컨디션 거기서 끝남(3줄 초단문 반말), 게시물 페이지 3줄 노출·답글 0, 30일 조회수 129,302·조회한 사람 101,898·반응 1,254·순 팔로워 +11'],\n        ['16:30','개인 계정 소통 댓글 2회차 5곳 — 예정'],")

# 11. JS: chat pin
rep("name: '스레드수다 파트', tags: [['g','오늘 1/3 · 다음 15:20']],",
    "name: '스레드수다 파트', tags: [['g','오늘 2/3 · 다음 22:20']],")
new_sub = ("      sub: '광고 없이 수다만. 달린 답글은 놓치지 않고 한 건씩 챙겨요. 오늘은 10:40·15:20·22:20 세 회차예요. "
           "10:40 1회차는 ‘산타가 굴뚝 없는 우리 집에 못 오는 이유 / 방금 진짜 알아냈음 / 현관문 비번을 안 알려줬기 때문임’, "
           "15:20 2회차는 ‘샤워할 때 눈 감고 짠 게 / 거품 안 나서 찝찝하면 백퍼 린스임 / 그날 하루 컨디션 거기서 끝남’ 3줄 초단문 반말 드립으로 올렸어요 — "
           "게시물 페이지 3줄 노출·답글 0. 다음 22:20 3회차는 최근 축과 겹치지 않는 새 소재로 갈게요.',\n")
m = re.search(r"^      sub: '광고 없이 수다만\..*\n", s, re.M)
if not m:
    raise SystemExit('chat pin sub not found')
s = s[:m.start()] + new_sub + s[m.end():]

# 12. JS: chat item
rep("        ['15:20','2회차 — 예정'],\n        ['22:20','3회차 — 예정, 오늘 수다 3/3 마감'],",
    "        ['15:20','2회차 완료 — 샤워할 때 눈 감고 짠 게·거품 안 나서 찝찝하면 백퍼 린스임·그날 하루 컨디션 거기서 끝남(3줄 초단문 반말), 게시물 페이지 3줄 노출·답글 0'],\n        ['22:20','3회차 — 예정, 오늘 수다 3/3 마감'],")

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

for kw in ['14:59 기준', '7건 완료', '예정 9회차', '9회차 남음', '오늘 1 / 3', '1 / 3 · 다음 15:20',
           '15:20 스레드 오후 일상 수다 2회차부터', '15:20 스레드 오후 일상 수다 2회차 — 예정',
           '오늘 1/3 · 다음 15:20', '김선복', '선복', '화성', '청주', '금천', '피자헛', '피신부부',
           'ppuneeppunee', 'tistory', 'didirididi', 'kimsb2974', '찬웅']:
    print(kw, s.count(kw))
