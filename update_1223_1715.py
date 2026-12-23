# -*- coding: utf-8 -*-
"""피클 비서실 2026-12-23 (수) 17:15 갱신 — 17:00 미리캔버스 디자인허브 6회차 3종 제출 완료.

(공개 페이지 익명화 원칙: 실명·도시·매장·이메일·티스토리·타인 핸들 없음, '대표님'만)

집계: 오늘 정기 16건 기준.
- 17:00 미리캔버스 6회차(GPT 이미지 3종 → 투명 PNG 1500×1500·150dpi → 프리미엄·AI 체크·키워드 12개 → 심사 제출) 완료.
- 제출 3건: 따뜻한 겨울 군밤 캐릭터(0985878c) · 포근한 크리스마스 산타 양말(14b389a8) · 향긋한 겨울 유자차 유리컵(0a550f11)
- 기존 15건(12-18~12-22) 변동 없음(수정 요청 0·거부됨 0) → 심사 대기 18건(18/20).
- 11건 완료 · 예정 5회차 (18:00 쿠파스 3회차, 19:30 OGQ 제작 2회차, 20:00 개인 댓글 3회차, 21:00 쿠파스 4회차, 22:20 밤 수다 3회차).
"""
import re
import shutil
import esprima

P = 'index.html'
shutil.copyfile(P, 'po_index_20261223_1715_pre.bak')
s = open(P, encoding='utf-8').read()
orig = s


def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        raise SystemExit(f'expected {count} got {n} for: {old[:180]!r}')
    s = s.replace(old, new)


def rep_line(anchor, newline):
    """Replace the single line containing anchor."""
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
rep('<span class="badge">2026-12-23 (수) · 16:45 기준 · 오늘 정기 16건 · 10건 완료 · 예정 6회차</span>',
    '<span class="badge">2026-12-23 (수) · 17:15 기준 · 오늘 정기 16건 · 11건 완료 · 예정 5회차</span>')

# 2. headline
rep_line('<h2>대표님, 16:30 개인 계정 댓글 5곳까지 나갔어',
         '      <h2>대표님, 17:00 미리캔버스 6회차까지 나갔어 — 군밤·산타 양말·유자차 3종 심사 제출ㅋ</h2>')

# 3. office summary count sentence
rep('업로드</b>까지 — 지금은 <b>10건 완료 · 예정 6회차</b>야. 16:30 <b>개인 계정 소통 댓글 2회차</b>는 개인 계정 5곳에 9~10자 반말 한마디를 달아 오늘 누적 10곳이 됐고, 다음 정기 회차는 17:00 미리캔버스 디자인허브 업로드야.',
    '업로드</b>까지 — 지금은 <b>11건 완료 · 예정 5회차</b>야. 17:00 <b>미리캔버스 디자인허브 6회차</b>는 겨울·크리스마스이브·새해 시즌 투명 PNG 요소 3개(따뜻한 겨울 군밤 캐릭터·포근한 크리스마스 산타 양말·향긋한 겨울 유자차 유리컵)를 1500×1500 RGBA·150dpi·프리미엄·생성형 AI 체크·키워드 12개씩으로 심사 제출해 <b>심사 대기 18건(18/20)</b>이 됐고, 다음 정기 회차는 18:00 쿠파스 3회차야. 16:30 <b>개인 계정 소통 댓글 2회차</b>는 개인 계정 5곳에 9~10자 반말 한마디를 달아 오늘 누적 10곳이 됐어.')

# 4. 16:30 paragraph tail → next routine is 18:00, then add 17:00 paragraph after it
rep('<b>오늘 댓글은 2 / 3, 다음은 20:00</b>이고 <b>다음 정기 루틴은 17:00 미리캔버스 디자인허브 업로드</b>야.</p>',
    '<b>오늘 댓글은 2 / 3, 다음은 20:00</b>이고 <b>다음 정기 루틴은 18:00 쿠파스 3회차</b>야.</p>')
pg1700 = ('      <p>17:00 <b>미리캔버스 디자인허브 6회차</b> — 겨울·크리스마스이브·새해 시즌 투명 배경 PNG 요소 <b>3개</b>를 새로 만들어 심사 제출했어. '
          '「따뜻한 겨울 군밤 캐릭터」(ID 0985878c…) · 「포근한 크리스마스 산타 양말」(ID 14b389a8…) · 「향긋한 겨울 유자차 유리컵」(ID 0a550f11…). '
          '세 개 모두 1500×1500px RGBA·150dpi(1.04~1.19MB), PNG 요소·프리미엄(유료)·생성형 AI 체크·키워드 12개씩이야. '
          '앞선 5회차 15종(복주머니·선물상자·핫초코 머그컵·붕어빵·해돋이·눈사람·떡국·군고구마·털장갑·귀마개·꿀호떡·전통 복매듭·어묵꼬치·니트 비니·크리스마스 리스)과 겹치지 않게 골랐고, '
          '검수에서 알파 연결 요소 1개·모서리 알파 0·글자 없음까지 확인했어. 기존 15건은 변동 없이 그대로 심사 중(수정 요청 0·거부됨 0)이라 '
          '<b>심사 대기 18건(18/20개 심사 중)</b>이야. 다음 정기 루틴은 <b>18:00 쿠파스 3회차</b>야.</p>')
insert_after_line('<p>16:30 <b>개인 계정 소통 댓글 2회차</b>로 개인 계정 <b>5곳</b>에 짧은 한마디를 달았어', pg1700)

# 5. missea count sentence in summary paragraph
rep('미리캔버스는 <b>심사 대기 15건</b>(15/20개 심사 중)이야.',
    '미리캔버스는 <b>심사 대기 18건</b>(18/20개 심사 중)이야 — 12-18~12-22 제출분 15건은 변동 없이 그대로 심사 중이고 오늘 6회차 3건을 더해 18건이야.')

# 6. work tab header
rep('<div class="sechead"><h3>7개 파트 정기 루틴</h3><span>12-23 16:45 기준</span></div>',
    '<div class="sechead"><h3>7개 파트 정기 루틴</h3><span>12-23 17:15 기준</span></div>')

# 7. missea part card
rep('        <div class="state">0 / 1 · 다음 17:00</div>', '        <div class="state">1 / 1 · 완료</div>')
rep('      <div class="times"><span class="t now">17:00 예정</span><span class="t">심사 대기 15건</span></div>',
    '      <div class="times"><span class="t done">17:00 완료</span><span class="t done">심사 대기 18건</span></div>')
rep_line('      <div class="desc">어제 17:00 <b>5회차 업로드</b>로 겨울·크리스마스 시즌 투명 배경 PNG 요소 3개',
         '      <div class="desc">오늘 17:00 <b>6회차 업로드</b>로 겨울·크리스마스이브·새해 시즌 투명 배경 PNG 요소 3개(따뜻한 겨울 군밤 캐릭터·포근한 크리스마스 산타 양말·향긋한 겨울 유자차 유리컵)를 심사 제출했어 — 1500×1500 RGBA·150dpi, PNG 요소·프리미엄(유료)·생성형 AI 체크·키워드 12개씩. 기존 15건은 변동 없이 그대로 심사 중이라 지금 <b>심사 대기 18건</b>(18/20개 심사 중, 최대 10일 소요)이야. 다음 회차는 내일 17:00에 앞선 소재와 겹치지 않는 시즌 PNG 요소로 이어갈게.</div>')
rep('      <div class="bar"><i style="width:0%"></i></div>\n      <div class="barlab"><span>오늘 0 / 1 · 다음 17:00</span><span>매일 17:00 · 심사 대기 15건</span></div>',
    '      <div class="bar"><i style="width:100%"></i></div>\n      <div class="barlab"><span>오늘 1 / 1 완료 · 다음 12-24 17:00</span><span>매일 17:00 · 심사 대기 18건</span></div>')

# 8. dayhead
rep('<div class="dayhead"><h3>2026년 12월 23일 수요일</h3><span>10건 완료 · 16:45 기준 · 예정 6회차</span></div>',
    '<div class="dayhead"><h3>2026년 12월 23일 수요일</h3><span>11건 완료 · 17:15 기준 · 예정 5회차</span></div>')

# 9. planned section: header + remove planned 17:00 line
rep('<div class="sechead"><h3>오늘 예정 루틴</h3><span>6회차 남음 · 17:00 미리캔버스 디자인허브 업로드부터 · 22:20 마감</span></div>',
    '<div class="sechead"><h3>오늘 예정 루틴</h3><span>5회차 남음 · 18:00 쿠파스 3회차부터 · 22:20 마감</span></div>')
remove_line('      <div class="ev"><time>17:00</time><span class="dot"></span><div class="body"><b>🎨 미리캔버스 디자인허브 PNG 요소 업로드 — 예정</b>')

# 10. timeline: demote 16:30, add 17:00 completed after it
rep('      <div class="ev hot"><time>16:30</time>', '      <div class="ev"><time>16:30</time>')
ev1700 = ('      <div class="ev hot"><time>17:00</time><span class="dot"></span><div class="body">'
          '<b>🎨 미리캔버스 디자인허브 6회차 완료 — 겨울·크리스마스이브·새해 투명 PNG 요소 3종 심사 제출, 심사 대기 18건</b><span>'
          '「따뜻한 겨울 군밤 캐릭터」(0985878c) · 「포근한 크리스마스 산타 양말」(14b389a8) · 「향긋한 겨울 유자차 유리컵」(0a550f11) · '
          '1500×1500 RGBA·150dpi(1.04~1.19MB) · PNG 요소·프리미엄(유료)·생성형 AI 체크·키워드 12개씩 · '
          '1~6회차 18건 = 심사 대기 18건(18/20개 심사 중, 최대 10일 소요) · 기존 15건 변동 없음(수정 요청 0·거부됨 0) · 정산 배너 유지</span></div></div>')
m = re.search(r'      <div class="ev"><time>16:30</time>.*?</div></div>\n', s)
if not m:
    raise SystemExit('16:30 timeline event not found')
s = s[:m.end()] + ev1700 + '\n' + s[m.end():]

# 11. JS: command sub
rep('17:00 미리캔버스 디자인허브 업로드까지 — 지금은 10건 완료에 예정 6회차예요.',
    '17:00 미리캔버스 디자인허브 6회차(겨울·크리스마스이브·새해 시즌 투명 PNG 요소 3개 — 따뜻한 겨울 군밤 캐릭터·포근한 크리스마스 산타 양말·향긋한 겨울 유자차 유리컵, 1500×1500 RGBA·150dpi·프리미엄·생성형 AI 체크·키워드 12개씩, 심사 대기 18건(18/20)) 완료 — 지금은 11건 완료에 예정 5회차예요. 다음은 18:00 쿠파스 3회차예요.')

# 12. JS: items
rep("        ['17:00','미리캔버스 디자인허브 PNG 요소 업로드 — 예정, 심사 대기 15건(15/20)'],",
    "        ['17:00','미리캔버스 디자인허브 6회차 완료 — 겨울·크리스마스이브·새해 투명 PNG 요소 3종(따뜻한 겨울 군밤 캐릭터·포근한 크리스마스 산타 양말·향긋한 겨울 유자차 유리컵) 심사 제출, 1500×1500 RGBA·150dpi·프리미엄·생성형 AI 체크·키워드 12개씩, 심사 대기 18건(18/20, 기존 15건 변동 없음)'],")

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

for kw in ['16:45 기준', '10건 완료', '예정 6회차', '17:15 기준', '11건 완료', '예정 5회차',
           '0 / 1 · 다음 17:00', '1 / 1 · 완료', '17:00 예정', '17:00 완료', '심사 대기 15건', '심사 대기 18건',
           '오늘 0 / 1', '오늘 1 / 1', 'width:0%', 'width:100%', '디자인허브 PNG 요소 업로드 — 예정',
           '6회차 남음', '5회차 남음', '10건 완료에 예정 6회차', '11건 완료에 예정 5회차',
           '김선복', '선복', '화성', '청주', '피자헛', '피신부부',
           'ppuneeppunee', 'tistory', 'didirididi', 'kimsb2974', '찬웅']:
    c = s.count(kw)
    if c:
        print('KW', kw, c)
