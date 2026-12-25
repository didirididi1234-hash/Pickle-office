# -*- coding: utf-8 -*-
"""피클 비서실 2026-12-25 (금) 22:26 갱신 — 22:20 스레드 밤 일상 수다 3회차 완료, 오늘 수다 3/3 마감.
오늘 정기 16건 · 14건 완료 · 예정 2회차(12:55·19:30 OGQ 제작 2회차 — 39·40탄 선택 카드 응답 대기).
익명화: 실명·도시명·매장명·이메일·타인 핸들 없음('대표님'만)."""
import re
import shutil
import esprima

P = 'index.html'
shutil.copyfile(P, 'po_index_20261225_2226_pre.bak')
s = open(P, encoding='utf-8').read()
orig = s


def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        raise SystemExit(f'expected {count} got {n} for: {old[:160]!r}')
    s = s.replace(old, new)


# 1. badge
rep('<span class="badge">2026-12-25 (금) · 21:25 기준 · 오늘 정기 16건 · 13건 완료 · 예정 3회차</span>',
    '<span class="badge">2026-12-25 (금) · 22:26 기준 · 오늘 정기 16건 · 14건 완료 · 예정 2회차</span>')

# 2. headline
rep('<h2>대표님, 21:00 쿠파스 4회차까지 마감했어 — 네잎클로버 행운 부적 키링 3,900원, 오늘 쿠파스 4/4</h2>',
    '<h2>대표님, 22:20 밤 수다 3회차까지 나갔어 — “나무젓가락 뜯을 때 매번 기도함”, 오늘 수다 3 / 3 마감</h2>')

# 3. office summary: count sentence + next routine
rep('까지 — 지금은 <b>13건 완료 · 예정 3회차</b>야. 다음은 22:20 스레드 밤 일상 수다 3회차야. 08:00',
    '까지 — 지금은 <b>14건 완료 · 예정 2회차</b>야. 남은 건 12:55·19:30 OGQ 제작 2회차로, 39·40탄 후보 선택 카드 응답을 기다리는 중이야. 08:00')

# 4. new 22:20 paragraph after the 21:00 paragraph
anchor_2100 = '<b>이걸로 오늘 13건 완료 — 쿠파스 4 / 4 · 오늘 마감, 다음 정기 회차는 22:20 스레드 밤 일상 수다 3회차</b>야.</p>\n'
p2220 = ('      <p>22:20 <b>밤 일상 수다 3회차</b>도 올렸어 — “나무젓가락 뜯을 때 매번 기도함 / 반듯하게 쪼개지면 오늘 운세 대박이고 / 짝짝이로 갈라지면 그냥 밥맛부터 깎임”, 3줄 초단문 반말 드립이야. '
        '링크·광고·시각 표현 없이 그대로 세 줄만 올라갔고 지금은 답글 0이야. 스레드 https://www.threads.com/@goat__gogo/post/DhX4WItCUz1 · '
        '<b>오늘 수다는 3 / 3 마감</b>이고, 프로필 30일 지표(22:26)는 조회수 <b>129,352</b>·조회한 사람 <b>101,924</b>·반응 <b>1,260</b>·순 팔로워 <b>+11</b>이야. '
        '<b>이걸로 오늘 14건 완료 — 남은 건 12:55·19:30 OGQ 제작 2회차, 39·40탄 후보 선택 카드 응답 대기</b>야.</p>\n')
rep(anchor_2100, anchor_2100 + p2220)

# 5. work tab header
rep('<div class="sechead"><h3>7개 파트 정기 루틴</h3><span>12-25 21:25 기준</span></div>',
    '<div class="sechead"><h3>7개 파트 정기 루틴</h3><span>12-25 22:26 기준</span></div>')

# 6. thread soosuda part card
rep('<div class="state">2 / 3 · 다음 22:20</div>', '<div class="state">3 / 3 · 오늘 마감</div>')
rep('<div class="times"><span class="t done">10:40</span><span class="t done">15:20</span><span class="t now">22:20</span></div>',
    '<div class="times"><span class="t done">10:40</span><span class="t done">15:20</span><span class="t done">22:20</span></div>')
old_desc = ('      <div class="desc">오늘 10:40·15:20·22:20 세 회차 — 광고·링크 없이 일상 수다만, 정해진 시각은 본문에 쓰지 않고 옆 친구랑 얘기하듯 반말로. '
            '자리 잡은 <b>1~3줄 초단문 드립 스타일 그대로</b> — 길게 늘어놓지 않고 짧게 툭 던지는 방식. '
            '<b>10:40 1회차는 ‘산타가 굴뚝 없는 우리 집에 못 오는 이유 / 방금 진짜 알아냈음 / 현관문 비번을 안 알려줬기 때문임’, '
            '15:20 2회차는 ‘샤워할 때 눈 감고 짠 게 / 거품 안 나서 찝찝하면 백퍼 린스임 / 그날 하루 컨디션 거기서 끝남’ 3줄 드립으로 올렸어</b> — '
            '게시물 페이지 3줄 노출·답글 0. 다음 22:20 3회차는 최근 축(오늘 ‘산타·현관문 비번’, ‘샤워·샴푸·린스 헷갈림’, 어제 ‘택배 박스·장 보기·이어폰 줄 매듭’)과 겹치지 않는 새 소재로 갈게. '
            '달린 답글은 놓치지 않고 한 건씩 챙겨.</div>\n')
new_desc = ('      <div class="desc">오늘 10:40·15:20·22:20 세 회차 — 광고·링크 없이 일상 수다만, 정해진 시각은 본문에 쓰지 않고 옆 친구랑 얘기하듯 반말로. '
            '자리 잡은 <b>1~3줄 초단문 드립 스타일 그대로</b> — 길게 늘어놓지 않고 짧게 툭 던지는 방식. '
            '<b>10:40 1회차는 ‘산타가 굴뚝 없는 우리 집에 못 오는 이유 / 방금 진짜 알아냈음 / 현관문 비번을 안 알려줬기 때문임’, '
            '15:20 2회차는 ‘샤워할 때 눈 감고 짠 게 / 거품 안 나서 찝찝하면 백퍼 린스임 / 그날 하루 컨디션 거기서 끝남’, '
            '22:20 3회차는 ‘나무젓가락 뜯을 때 매번 기도함 / 반듯하게 쪼개지면 오늘 운세 대박이고 / 짝짝이로 갈라지면 그냥 밥맛부터 깎임’ 3줄 드립으로 올렸어</b> — '
            '게시물 페이지 3줄 노출·답글 0. <b>오늘 수다 3 / 3 마감</b>이야. 달린 답글은 놓치지 않고 한 건씩 챙겨.</div>\n')
rep(old_desc, new_desc)
rep('      <div class="bar"><i style="width:67%"></i></div>\n'
    '      <div class="barlab"><span>오늘 2 / 3 완료 · 다음 22:20</span><span>10:40 · 15:20 · 22:20</span></div>',
    '      <div class="bar"><i style="width:100%"></i></div>\n'
    '      <div class="barlab"><span>오늘 3 / 3 완료 · 오늘 마감</span><span>10:40 · 15:20 · 22:20</span></div>')

# 7. dayhead
rep('<div class="dayhead"><h3>2026년 12월 25일 금요일</h3><span>13건 완료 · 21:25 기준 · 예정 3회차</span></div>',
    '<div class="dayhead"><h3>2026년 12월 25일 금요일</h3><span>14건 완료 · 22:26 기준 · 예정 2회차</span></div>')

# 8. timeline: demote 21:00 hot, insert 22:20 completed hot after it
rep('      <div class="ev hot"><time>21:00</time>', '      <div class="ev"><time>21:00</time>')
ev2220 = ('      <div class="ev hot"><time>22:20</time><span class="dot"></span><div class="body">'
          '<b>💬 스레드 밤 일상 수다 3회차 발행 완료 — “나무젓가락 뜯을 때 매번 기도함 … 밥맛부터 깎임”</b><span>'
          '“나무젓가락 뜯을 때 매번 기도함 / 반듯하게 쪼개지면 오늘 운세 대박이고 / 짝짝이로 갈라지면 그냥 밥맛부터 깎임” 3줄 초단문 반말 드립 · '
          '링크·광고·시각 표현·사적 정보 없음, 줄바꿈 그대로 · 스레드 https://www.threads.com/@goat__gogo/post/DhX4WItCUz1 '
          '게시물 페이지 3줄 노출·답글 0 확인 · 프로필 최상단 1분 확인 · 프로필 30일 조회수 129,352·조회한 사람 101,924·반응 1,260·순 팔로워 +11. '
          '오늘 수다 3 / 3 마감.</span></div></div>\n')
anchor_tl = '    </div>\n\n    <div class="sechead"><h3>오늘 예정 루틴</h3>'
rep(anchor_tl, ev2220 + anchor_tl)

# 9. planned heading + remove 22:20 planned row
rep('<div class="sechead"><h3>오늘 예정 루틴</h3><span>3회차 남음 · 22:20 스레드 밤 수다부터 · 22:20 마감</span></div>',
    '<div class="sechead"><h3>오늘 예정 루틴</h3><span>2회차 남음 · 12:55·19:30 OGQ 제작 2회차 — 후보 선택 카드 응답 대기</span></div>')
rep('      <div class="ev"><time>22:20</time><span class="dot"></span><div class="body"><b>💬 스레드 밤 일상 수다 3회차 — 예정</b><span>오늘 수다 3/3 마감 · 하루 마무리 짧은 드립</span></div></div>\n',
    '')

# 10. JS: command sub + count
rep('22:20 일상 수다 1회,',
    '22:20 스레드 밤 일상 수다 3회차(나무젓가락 뜯을 때 매번 기도함·반듯하게 쪼개지면 오늘 운세 대박이고·짝짝이로 갈라지면 그냥 밥맛부터 깎임, 3줄 초단문 반말, 게시물 페이지 3줄 노출·답글 0, 수다 3/3 마감, 프로필 30일 조회수 129,352·조회한 사람 101,924·반응 1,260·순 팔로워 +11) 완료,')
rep('지금은 13건 완료에 예정 3회차예요.', '지금은 14건 완료에 예정 2회차예요.')

# 11. JS: command item
rep("        ['22:20','스레드 밤 일상 수다 3회차 — 예정'],\n",
    "        ['22:20','스레드 밤 일상 수다 3회차 완료 — 3줄 드립(나무젓가락 뜯을 때 매번 기도함…밥맛부터 깎임), 답글 0, 수다 3/3 마감, 30일 조회수 129,352·조회한 사람 101,924·반응 1,260·순 팔로워 +11'],\n")

# 12. JS: chat tags + sub + item
rep("name: '스레드수다 파트', tags: [['g','오늘 2/3 · 다음 22:20']],",
    "name: '스레드수다 파트', tags: [['g','오늘 3/3 · 오늘 마감']],")
rep('다음 22:20 3회차는 최근 축과 겹치지 않는 새 소재로 갈게요.',
    '22:20 3회차는 ‘나무젓가락 뜯을 때 매번 기도함 / 반듯하게 쪼개지면 오늘 운세 대박이고 / 짝짝이로 갈라지면 그냥 밥맛부터 깎임’ 3줄 초단문 반말 드립으로 올렸어요 — 게시물 페이지 3줄 노출·답글 0. 오늘 수다 3 / 3 마감이에요.')
rep("        ['22:20','3회차 — 예정, 오늘 수다 3/3 마감'],\n",
    "        ['22:20','3회차 완료 — 3줄 드립(나무젓가락 뜯을 때 매번 기도함 … 밥맛부터 깎임), 답글 0, 오늘 수다 3/3 마감'],\n")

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

for kw in ['22:26 기준', '14건 완료', '예정 2회차', '3 / 3 · 오늘 마감', '2회차 남음 · 12:55·19:30 OGQ 제작 2회차 — 후보 선택 카드 응답 대기',
           '22:20 밤 일상 수다', '나무젓가락', '오늘 3/3 · 오늘 마감', '13건 완료', '21:25 기준',
           '2 / 3 · 다음 22:20', '3회차 남음', '스레드 밤 일상 수다 3회차 — 예정', '3회차 — 예정, 오늘 수다 3/3 마감',
           '스레드 밤 일상 수다 3회차 — 예정', '22:20 일상 수다 1회', '지금은 13건 완료',
           '김선복', '선복', '화성', '청주', '금천', '피자헛', '피신부부', 'ppuneeppunee', 'tistory',
           'didirididi', 'kimsb2974', '찬웅', 'gmail', 'goat__gogo',
           'chamu_zip', 'kijagddung', 'zz03204866', 'youhyun_kim1230', 'col_lector43',
           'sm_jang_7979', 'th_yam.i', 'so_w.h.a', 'exodeoku', 'saxxee.e',
           'geetori', 'opper4', 'aiaoki79', 'lovelybambi22264', 'threadhaken']:
    print(kw, s.count(kw))
