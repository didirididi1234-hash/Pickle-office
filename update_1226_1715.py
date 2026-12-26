# -*- coding: utf-8 -*-
"""피클 비서실 2026-12-26 (토) 17:15 갱신 — 17:00 미리캔버스 디자인허브 9회차 3종 제출 완료.
오늘 정기 16건 · 11건 완료 · 예정 5회차. 심사 대기 20/20건 · 거부 6건.
익명화: 실명·도시명·매장명·이메일·타인 핸들 없음('대표님'만)."""
import re
import shutil
import esprima

P = 'index.html'
shutil.copyfile(P, 'po_index_20261226_1715_pre.bak')
s = open(P, encoding='utf-8').read()
orig = s


def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        raise SystemExit(f'expected {count} got {n} for: {old[:160]!r}')
    s = s.replace(old, new)


# 1. badge
rep('<span class="badge">2026-12-26 (토) · 16:43 기준 · 오늘 정기 16건 · 10건 완료 · 예정 6회차</span>',
    '<span class="badge">2026-12-26 (토) · 17:15 기준 · 오늘 정기 16건 · 11건 완료 · 예정 5회차</span>')

# 2. headline
rep('<h2>대표님, 16:30 개인 계정 댓글 10곳까지 나갔어 — ‘혼자 낮잠 귀엽네’·‘국물이 최고지ㅋㅋ’·‘내돈내산이네ㅋㅋ’·‘고구마 파티네ㅋㅋ’·‘그거 은근 재밌지ㅋ’</h2>',
    '<h2>대표님, 17:00 미리캔버스 9회차 3종 올렸어 — 여백 0px 크롭으로 발렌타인 하트 초콜릿 상자·새해 세배 한복 토끼·니트 목도리 북극곰</h2>')

# 3. office summary: count sentence + next routine
rep('지금은 <b>10건 완료 · 예정 6회차</b>야. 다음은 17:00 미리캔버스 디자인허브 업로드야. ',
    '지금은 <b>11건 완료 · 예정 5회차</b>야. 다음은 18:00 쿠파스 3회차야. ')

# 4. 16:30 paragraph end + new 17:00 paragraph
rep('<b>이걸로 오늘 10건 완료 — 다음은 17:00 미리캔버스 디자인허브 업로드</b>야.</p>',
    '<b>이걸로 오늘 10건 완료</b>야.</p>\n'
    '      <p>17:00 <b>미리캔버스 디자인허브 9회차</b>로 다가오는 새해·발렌타인 시즌 투명 배경 PNG 요소 <b>3개</b>를 심사 제출했어. 시작 확인(17:03)에 '
    '<b>심사 대기 17/20건 · 거부 6건 · 수정 요청 0 · 승인 0</b>으로 어제와 변동이 없었고(새 거부·새 승인 없음), 빈 슬롯 3칸에 '
    '<b>여백 0px 타이트 크롭</b>(비정사각·긴 변 1500px)·<b>150dpi RGBA</b>로 — '
    '「발렌타인 하트 리본 초콜릿 상자」(17:09 · 1500×1276), 「새해 세배하는 한복 토끼 캐릭터」(17:11 · 783×1500), '
    '「포근한 겨울 니트 목도리 북극곰 캐릭터」(17:12 · 1210×1500)를 올렸어. '
    '셋 다 PNG 요소·프리미엄(유료)·생성형 AI 체크·키워드 12개씩이고 상하좌우 투명 빈 줄 0px·알파>128 연결 요소 1개를 확인했어. '
    '<b>제출 후 심사 대기 20/20건 · 거부 6건 · 수정 요청 0 · 제출 예정 0</b>으로 심사 한도가 꽉 찼어. '
    '<b>이걸로 오늘 11건 완료 — 다음 정기 회차는 18:00 쿠파스 3회차</b>야.</p>')

# 5. "오늘 챙길 건" paragraph
rep('<b>미리캔버스</b>는 <b>심사 대기 17/20건 · 거부 6건</b>이야 — 12-18·12-19 1·2회차 6건이 투명 여백 사유로 거부돼서 어제 8회차부터 <b>여백 0px 타이트 크롭</b>으로 3종을 냈어. 빈 슬롯 3개를 더 채울지는 대표님이 편할 때 알려 주면 17:00 회차에 반영할게.</p>',
    '<b>미리캔버스</b>는 <b>심사 대기 20/20건 · 거부 6건</b>이야 — 12-18·12-19 1·2회차 6건이 투명 여백 사유로 거부됐고, 12-20~12-24 제출분 14건은 변동 없이 심사 중이야. '
    '17:00 <b>9회차</b>로 빈 슬롯 3칸을 <b>여백 0px 타이트 크롭</b> 새 소재(발렌타인 하트 리본 초콜릿 상자·새해 세배하는 한복 토끼 캐릭터·포근한 겨울 니트 목도리 북극곰 캐릭터)로 채워 '
    '심사 한도 20건이 꽉 찼어.</p>')

# 6. OGQ/미리캔버스 status paragraph
rep('미리캔버스는 <b>심사 대기 17건</b>(17/20개 심사 중) · <b>거부 6건</b>이고, 12-20~12-24 제출분 14건은 변동 없이 심사 중이야.',
    '미리캔버스는 <b>심사 대기 20건</b>(20/20개 심사 중) · <b>거부 6건</b>이고, 12-20~12-24 제출분 14건은 변동 없이 심사 중이야. '
    '17:00 <b>9회차</b>로 새 소재 3건을 <b>여백 0px 타이트 크롭</b>으로 제출해 심사 한도 20건이 꽉 찼어.')

# 7. work tab header
rep('<div class="sechead"><h3>7개 파트 정기 루틴</h3><span>12-26 16:43 기준</span></div>',
    '<div class="sechead"><h3>7개 파트 정기 루틴</h3><span>12-26 17:15 기준</span></div>')

# 8. miricanvas part card
rep('<div class="state">0 / 1 · 심사 대기 17/20건 · 다음 17:00</div>',
    '<div class="state">1 / 1 · 심사 대기 20/20건 · 거부 6건</div>')
rep('<div class="times"><span class="t now">17:00 예정</span><span class="t">심사 대기 17건</span><span class="t">거부 6건</span></div>',
    '<div class="times"><span class="t done">17:00 완료</span><span class="t">심사 대기 20건</span><span class="t">거부 6건</span></div>')
m = re.search(r'      <div class="desc">어제 17:00 <b>8회차 업로드</b>.*?</div>\n', s)
if not m:
    raise SystemExit('miricanvas desc not found')
new_desc = ('      <div class="desc">오늘 17:00 <b>9회차 업로드</b>로 새해·발렌타인 시즌 투명 배경 PNG 요소 3개'
            '(발렌타인 하트 리본 초콜릿 상자·새해 세배하는 한복 토끼 캐릭터·포근한 겨울 니트 목도리 북극곰 캐릭터)를 '
            '<b>여백 0px 타이트 크롭</b>으로 심사 제출했어 — 지금 <b>심사 대기 20건</b>(20/20개 심사 중) · <b>거부 6건</b>이야. '
            '시작 확인은 17/20건으로 어제와 변동 없었고(새 거부·새 승인 없음), 빈 슬롯 3칸을 새 소재로 채워 '
            '비정사각 PNG(긴 변 1500px·150dpi RGBA)로 올렸어. 이제 심사 결과가 나야 다음 슬롯이 열려.</div>\n')
s = s[:m.start()] + new_desc + s[m.end():]
rep('<div class="bar"><i style="width:0%"></i></div>\n'
    '      <div class="barlab"><span>오늘 0 / 1 · 다음 17:00 · 빈 슬롯 3개</span><span>매일 17:00 · 심사 대기 17/20건 · 거부 6건</span></div>',
    '<div class="bar"><i style="width:100%"></i></div>\n'
    '      <div class="barlab"><span>오늘 1 / 1 완료 · 심사 대기 20/20건 · 거부 6건</span><span>매일 17:00 · 심사 대기 20/20건 · 거부 6건</span></div>')

# 9. dayhead
rep('<div class="dayhead"><h3>2026년 12월 26일 토요일</h3><span>10건 완료 · 16:43 기준 · 예정 6회차</span></div>',
    '<div class="dayhead"><h3>2026년 12월 26일 토요일</h3><span>11건 완료 · 17:15 기준 · 예정 5회차</span></div>')

# 10. timeline: demote 16:30 hot, insert 17:00 completed hot after it
rep('      <div class="ev hot"><time>16:30</time>', '      <div class="ev"><time>16:30</time>')
ev1700 = ('      <div class="ev hot"><time>17:00</time><span class="dot"></span><div class="body">'
          '<b>🎨 미리캔버스 디자인허브 9회차 완료 — 여백 0px 타이트 크롭으로 새 소재 3종 제출(심사 대기 20/20건)</b><span>'
          '시작 확인 심사 대기 17/20건·거부 6건·승인 0 → 어제와 변동 없음 · '
          '17:00 9회차 「발렌타인 하트 리본 초콜릿 상자」(0f6c96aa · 17:09 · 1500×1276 · 1,773,112B) · '
          '「새해 세배하는 한복 토끼 캐릭터」(0f73c7b0 · 17:11 · 783×1500 · 1,029,914B) · '
          '「포근한 겨울 니트 목도리 북극곰 캐릭터」(21080a65 · 17:12 · 1210×1500 · 1,506,234B)를 '
          '여백 0px 타이트 크롭·150dpi RGBA·PNG 요소·프리미엄(유료)·생성형 AI 체크·키워드 12개씩으로 심사 제출 → '
          '심사 대기 20/20건 · 거부 6건 · 수정 요청 0 · 제출 예정 0. 다음은 18:00 쿠파스 3회차.</span></div></div>\n')
anchor = '· 다음은 17:00 미리캔버스 디자인허브.</span></div></div>\n'
if s.count(anchor) != 1:
    raise SystemExit(f'16:30 timeline end anchor count {s.count(anchor)}')
s = s.replace(anchor, anchor + ev1700)

# 11. planned section header + remove planned 17:00 event
rep('<div class="sechead"><h3>오늘 예정 루틴</h3><span>6회차 남음 · 17:00 미리캔버스 디자인허브부터 · 22:20 마감</span></div>',
    '<div class="sechead"><h3>오늘 예정 루틴</h3><span>5회차 남음 · 18:00 쿠파스 3회차부터 · 22:20 마감</span></div>')
rep('      <div class="ev"><time>17:00</time><span class="dot"></span><div class="body"><b>🎨 미리캔버스 디자인허브 PNG 요소 업로드 — 예정</b>'
    '<span>투명 PNG 요소 최대 3건 제작·심사 제출(심사 대기 17/20건·거부 6건) · 여백 0px 크롭 규칙 · 빈 슬롯 3개 채울지 대표님 답 대기 · 긴 변 1500px·150dpi RGBA · 최대 10일 소요</span></div></div>\n', '')

# 12. JS: command sub
rep('14:00 OGQ 84건 심사 확인(84건 모두 심사중·변동 없음) 완료, 17:00 미리캔버스 디자인허브 업로드. 지금은 10건 완료·예정 6회차예요.',
    '14:00 OGQ 84건 심사 확인(84건 모두 심사중·변동 없음) 완료, '
    '17:00 미리캔버스 디자인허브 9회차 3종(발렌타인 하트 리본 초콜릿 상자·새해 세배하는 한복 토끼 캐릭터·포근한 겨울 니트 목도리 북극곰 캐릭터, '
    '여백 0px 타이트 크롭 1500×1276·783×1500·1210×1500 150dpi, 심사 대기 20/20건·거부 6건) 완료. 지금은 11건 완료·예정 5회차예요.')

# 13. JS: command item
rep("        ['17:00','미리캔버스 디자인허브 PNG 요소 업로드 — 예정, 심사 대기 17/20건·거부 6건, 여백 0px 크롭 규칙, 빈 슬롯 3개 채울지 대표님 답 대기'],",
    "        ['17:00','미리캔버스 디자인허브 9회차 완료 — 발렌타인 하트 리본 초콜릿 상자·새해 세배하는 한복 토끼 캐릭터·포근한 겨울 니트 목도리 북극곰 캐릭터 3종, 여백 0px 타이트 크롭 1500×1276·783×1500·1210×1500 150dpi, PNG 요소·프리미엄(유료)·생성형 AI 체크·키워드 12개씩, 심사 대기 20/20건·거부 6건'],")

# 14. JS: lounge item
rep("        ['대기','미리캔버스 빈 슬롯 3개 처리 — 오늘 17:00 회차 전에 채울지 알려 주기 (여백 0px 크롭 규칙)'],",
    "        ['진행','미리캔버스 디자인허브 — 심사 대기 20/20건 · 거부 6건(1·2회차 6건 여백 사유), 9회차 3종 여백 0px 타이트 크롭으로 제출'],")

assert s != orig
open(P, 'w', encoding='utf-8').write(s)
print('changed bytes:', len(s) - len(orig))

# esprima syntax check on every inline script
scripts = re.findall(r'<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>', s, re.S)
ok = 0
for i, sc in enumerate(scripts):
    if sc.strip():
        esprima.parseScript(sc)
        ok += 1
print('inline scripts parsed:', ok, '/', len(scripts))

for kw in ['17:15 기준', '11건 완료', '예정 5회차', '1 / 1 · 심사 대기 20/20건 · 거부 6건', '5회차 남음',
           '17:00 미리캔버스 디자인허브 9회차 완료', '발렌타인 하트 리본 초콜릿 상자', '한복 토끼', '북극곰', '거부 6건',
           '10건 완료 · 16:43 기준', '예정 6회차', '16:43 기준', '0 / 1 · 심사 대기 17/20건 · 다음 17:00',
           '6회차 남음 · 17:00 미리캔버스 디자인허브부터', '미리캔버스 빈 슬롯 3개 처리',
           '1 / 1 · 심사 대기 17건 · 거부 6건', '미리캔버스 디자인허브 PNG 요소 업로드 — 예정',
           '김선복', '선복', '화성', '청주', '금천', '피자헛', '피신부부', 'ppuneeppunee', 'tistory',
           'didirididi', 'kimsb2974', '찬웅', 'gmail', 'goat__gogo',
           'sm_jang_7979', 'th_yam.i', 'so_w.h.a', 'exodeoku', 'saxxee.e',
           'geetori', 'opper4', 'aiaoki79', 'lovelybambi22264', 'threadhaken']:
    print(kw, s.count(kw))
