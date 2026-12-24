# -*- coding: utf-8 -*-
"""피클 비서실 2026-12-24 (목) 17:15 갱신 — 17:00 미리캔버스 디자인허브 7회차 2종 제출 완료 + 1회차 3건 거부 확인.

(공개 페이지 익명화 원칙: 실명·도시·매장·이메일·티스토리·타인 핸들 없음, '대표님'만)

집계: 오늘 정기 16건 기준.
- 17:00 미리캔버스 7회차(흰 배경 일러스트 2종 → 투명 PNG 1500×1500·150dpi → 프리미엄·AI 체크·키워드 12개 → 심사 제출) 완료.
- 제출 2건: 달콤한 크리스마스 딸기 생크림 케이크(f53e87ab) · 따끈한 겨울 호빵 캐릭터(704adce9)
- 시작 시 심사 대기 18건(18/20) → 빈 슬롯 2개라 2건만 제출. 제출 후 12-18 1회차 3건이 17:09 이미지 크롭 여백 사유로 거부(거부 3) → 심사 대기 17건(17/20).
- 11건 완료 · 예정 5회차 (18:00 쿠파스 3회차, 19:30 OGQ 제작 2회차, 20:00 개인 댓글 3회차, 21:00 쿠파스 4회차, 22:20 밤 수다 3회차).
"""
import re
import shutil
import esprima

P = 'index.html'
shutil.copyfile(P, 'po_index_20261224_1715_pre.bak')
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


# 1. badge
rep('<span class="badge">2026-12-24 (목) · 16:40 기준 · 오늘 정기 16건 · 10건 완료 · 예정 6회차</span>',
    '<span class="badge">2026-12-24 (목) · 17:15 기준 · 오늘 정기 16건 · 11건 완료 · 예정 5회차</span>')

# 2. headline
rep_line('<h2>대표님, 16:30 개인 계정 댓글 5곳까지 나갔어',
         '      <h2>대표님, 17:00 미리캔버스 7회차까지 나갔어 — 딸기 생크림 케이크·겨울 호빵 2종 심사 제출ㅋ</h2>')

# 3. office summary count sentence
rep('지금은 <b>10건 완료 · 예정 6회차</b>야. 다음은 17:00 미리캔버스 디자인허브 업로드야.',
    '지금은 <b>11건 완료 · 예정 5회차</b>야. 다음은 18:00 쿠파스 3회차야.')

# 4. 16:30 paragraph tail → 다음은 18:00, then add 17:00 paragraph after it
rep('<b>이걸로 오늘 10건 완료 — 다음 정기 회차는 17:00 미리캔버스 디자인허브 업로드</b>야.</p>',
    '<b>이걸로 오늘 10건 완료</b>야.</p>')
pg1700 = ('      <p>17:00 <b>미리캔버스 디자인허브 7회차</b> — 크리스마스이브·겨울 시즌 투명 배경 PNG 요소 <b>2개</b>를 새로 만들어 심사 제출했어. '
          '「달콤한 크리스마스 딸기 생크림 케이크」(ID f53e87ab…) · 「따끈한 겨울 호빵 캐릭터」(ID 704adce9…). '
          '두 개 모두 1500×1500px RGBA·150dpi(1.07~1.94MB), PNG 요소·프리미엄(유료)·생성형 AI 체크·키워드 12개씩이야. '
          '어제까지 심사 대기 18건(빈 슬롯 2개)이라 오늘은 2건만 올렸는데, 제출 직후 <b>12-18 1회차 3건(복주머니·선물상자·핫초코 머그컵)이 \'이미지 크롭 여백\' 사유로 거부</b>돼서 '
          '지금은 <b>심사 대기 17건(17/20) · 거부 3건</b>이야. 12-19~12-23 15건은 변동 없이 그대로 심사 중이고, '
          '다음 회차 전에 정사각 여백을 없애 <b>여백 0 타이트 크롭</b>으로 파이프라인을 고칠게. 다음 정기 루틴은 <b>18:00 쿠파스 3회차</b>야.</p>')
insert_after_line('<p>16:30 <b>개인 계정 소통 댓글 2회차</b>로 개인 계정 <b>5곳</b>에 짧은 한마디를 달았어', pg1700)

# 5. summary paragraph sentence
rep('미리캔버스는 <b>심사 대기 18건</b>(18/20개 심사 중)이야 — 12-18~12-23 제출분 18건 모두 변동 없이 그대로 심사 중이고, 오늘 17:00에는 최대 2건만 더 올릴 수 있어.',
    '미리캔버스는 <b>심사 대기 17건</b>(17/20개 심사 중)이야 — 오늘 17:00 7회차로 딸기 생크림 케이크·겨울 호빵 2건을 더했고, 12-18 1회차 3건(복주머니·선물상자·핫초코 머그컵)은 17:09 \'이미지 크롭 여백\' 사유로 거부돼 거부 3건이야. 12-19~12-23 15건은 변동 없이 심사 중이고, 다음 회차 전에 여백 0 타이트 크롭으로 파이프라인을 고칠게.')
rep('오늘 체크할 두 가지 — <b>미리캔버스</b>는 심사 대기 <b>18/20건</b>이라 오늘 17:00 회차는 최대 <b>2건</b>만 제출할 수 있어. 일단 2건 맞춰 올릴게.',
    '오늘 체크한 두 가지 — <b>미리캔버스</b>는 심사 대기 <b>18/20건</b>이라 오늘 17:00 회차에 빈 슬롯 <b>2건</b>을 딸기 생크림 케이크·겨울 호빵으로 채워 올렸어.')

# 6. work tab header
rep('<div class="sechead"><h3>7개 파트 정기 루틴</h3><span>12-24 16:40 기준</span></div>',
    '<div class="sechead"><h3>7개 파트 정기 루틴</h3><span>12-24 17:15 기준</span></div>')

# 7. missea part card
rep('        <div class="state">0 / 1 · 심사 대기 18/20건 · 다음 17:00</div>',
    '        <div class="state">1 / 1 · 완료 · 심사 대기 17건 · 거부 3건</div>')
rep('      <div class="times"><span class="t now">17:00 예정</span><span class="t">심사 대기 18건</span></div>',
    '      <div class="times"><span class="t done">17:00 완료</span><span class="t done">심사 대기 17건</span><span class="t">거부 3건</span></div>')
rep_line('      <div class="desc">어제 17:00 <b>6회차 업로드</b>로 겨울·크리스마스이브·새해 시즌 투명 배경 PNG 요소 3개',
         '      <div class="desc">오늘 17:00 <b>7회차 업로드</b>로 크리스마스이브·겨울 시즌 투명 배경 PNG 요소 2개(달콤한 크리스마스 딸기 생크림 케이크·따끈한 겨울 호빵 캐릭터)를 심사 제출했어 — 1500×1500 RGBA·150dpi, PNG 요소·프리미엄(유료)·생성형 AI 체크·키워드 12개씩. 빈 슬롯이 2개라 2건만 올렸고, 12-18 1회차 3건(복주머니·선물상자·핫초코 머그컵)이 17:09 <b>이미지 크롭 여백</b> 사유로 거부돼 지금 <b>심사 대기 17건(17/20) · 거부 3건</b>이야. 12-19~12-23 15건은 변동 없이 심사 중이고, 다음 12-25 회차 전에 정사각 여백을 없애 <b>여백 0 타이트 크롭</b>으로 파이프라인을 고쳐서 최대 3건을 이어갈게.</div>')
rep('      <div class="bar"><i style="width:0%"></i></div>\n      <div class="barlab"><span>오늘 0 / 1 · 다음 17:00 · 최대 2건 제출 가능</span><span>매일 17:00 · 심사 대기 18/20건</span></div>',
    '      <div class="bar"><i style="width:100%"></i></div>\n      <div class="barlab"><span>오늘 1 / 1 완료 · 다음 12-25 17:00</span><span>매일 17:00 · 심사 대기 17건(17/20) · 거부 3건</span></div>')

# 8. dayhead
rep('<div class="dayhead"><h3>2026년 12월 24일 목요일</h3><span>10건 완료 · 16:40 기준 · 예정 6회차</span></div>',
    '<div class="dayhead"><h3>2026년 12월 24일 목요일</h3><span>11건 완료 · 17:15 기준 · 예정 5회차</span></div>')

# 9. planned section header + remove planned 17:00 line
rep('<div class="sechead"><h3>오늘 예정 루틴</h3><span>6회차 남음 · 17:00 미리캔버스 디자인허브 업로드부터 · 22:20 마감</span></div>',
    '<div class="sechead"><h3>오늘 예정 루틴</h3><span>5회차 남음 · 18:00 쿠파스 3/4부터 · 22:20 마감</span></div>')
rep('      <div class="ev"><time>17:00</time><span class="dot"></span><div class="body"><b>🎨 미리캔버스 디자인허브 PNG 요소 업로드 — 예정</b>'
    '<span>투명 PNG 요소 최대 2건 제작·심사 제출(심사 대기 18/20건) · 어제와 겹치지 않는 새 소재 · 1500×1500 RGBA·150dpi · 최대 10일 소요</span></div></div>\n', '')

# 10. timeline: demote 16:30 hot, add 17:00 completed hot after it
rep('      <div class="ev hot"><time>16:30</time>', '      <div class="ev"><time>16:30</time>')
ev1700 = ('      <div class="ev hot"><time>17:00</time><span class="dot"></span><div class="body">'
          '<b>🎨 미리캔버스 디자인허브 7회차 완료 — 딸기 생크림 케이크·겨울 호빵 2종 심사 제출, 심사 대기 17건 · 거부 3건</b><span>'
          '「달콤한 크리스마스 딸기 생크림 케이크」(f53e87ab) · 「따끈한 겨울 호빵 캐릭터」(704adce9) · '
          '1500×1500 RGBA·150dpi(1.94·1.07MB) · PNG 요소·프리미엄(유료)·생성형 AI 체크·키워드 12개씩 · '
          '빈 슬롯 2개라 2건 제출 · 12-18 1회차 3건(복주머니·선물상자·핫초코 머그컵)이 17:09 \'이미지 크롭 여백\' 사유로 거부(거부 3·수정 요청 0) · '
          '12-19~12-23 15건은 변동 없이 심사 중 → 심사 대기 17/20 · 정산 배너 유지</span></div></div>\n')
m = re.search(r'      <div class="ev"><time>16:30</time>.*?</div></div>\n', s)
if not m:
    raise SystemExit('16:30 timeline event not found')
s = s[:m.end()] + ev1700 + s[m.end():]

# 11. JS: command sub
rep('17:00 미리캔버스 디자인허브 업로드(최대 2건)까지 — 지금은 10건 완료에 예정 6회차예요.',
    '17:00 미리캔버스 디자인허브 7회차(크리스마스이브·겨울 시즌 투명 PNG 요소 2개 — 달콤한 크리스마스 딸기 생크림 케이크·따끈한 겨울 호빵 캐릭터, 1500×1500 RGBA·150dpi·프리미엄·생성형 AI 체크·키워드 12개씩) 완료 — 12-18 1회차 3건이 이미지 크롭 여백 사유로 거부돼 심사 대기 17건(17/20)·거부 3건, 지금은 11건 완료에 예정 5회차예요. 다음은 18:00 쿠파스 3회차예요.')

# 12. JS: items
rep("        ['17:00','미리캔버스 디자인허브 PNG 요소 업로드 — 예정, 최대 2건(심사 대기 18/20건)'],",
    "        ['17:00','미리캔버스 디자인허브 7회차 완료 — 딸기 생크림 케이크·겨울 호빵 2종 심사 제출, 1500×1500 RGBA·150dpi·프리미엄·생성형 AI 체크·키워드 12개씩, 빈 슬롯 2개라 2건, 12-18 1회차 3건 크롭 여백 사유 거부 → 심사 대기 17건(17/20)·거부 3건'],")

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

for kw in ['16:40 기준', '10건 완료', '예정 6회차', '17:15 기준', '11건 완료', '예정 5회차',
           '0 / 1 · 심사 대기 18/20건', '1 / 1 · 완료 · 심사 대기 17건 · 거부 3건', '17:00 예정', '17:00 완료',
           '심사 대기 18건', '심사 대기 17건', '거부 3건', '오늘 0 / 1', '오늘 1 / 1', 'width:0%', 'width:100%',
           '디자인허브 PNG 요소 업로드 — 예정', '6회차 남음', '5회차 남음', '10건 완료에 예정 6회차', '11건 완료에 예정 5회차',
           '김선복', '선복', '화성', '청주', '피자헛', '피신부부', 'ppuneeppunee', 'tistory', 'didirididi',
           'kimsb2974', '찬웅', 'gmail', 'goat__gogo']:
    c = s.count(kw)
    if c:
        print('KW', kw, c)
