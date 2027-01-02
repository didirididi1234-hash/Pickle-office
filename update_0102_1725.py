# -*- coding: utf-8 -*-
"""피클 비서실 2027-01-02 (토) 17:25 갱신 — 17:00 미리캔버스 디자인허브 16회차 완료.

16:40 갱신(215fe2c) 위에 얹음. 오늘 정기 16건 · 10건 완료 · 예정 6회차.
다음 18:00 쿠파스 3회차.
익명화: 실명·도시명·매장명·이메일·타인 핸들 없음('대표님'만).
"""
import re
import shutil
import esprima

P = 'index.html'
shutil.copyfile(P, '/workspace/work/po_index_20270102_1725_pre.bak')
s = open(P, encoding='utf-8').read()
orig = s


def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        raise SystemExit(f'expected {count} got {n} for: {old[:160]!r}')
    s = s.replace(old, new)


# 1. badge
rep('<span class="badge">2027-01-02 (토) · 16:40 기준 · 오늘 정기 16건 · 9건 완료 · 예정 7회차</span>',
    '<span class="badge">2027-01-02 (토) · 17:25 기준 · 오늘 정기 16건 · 10건 완료 · 예정 6회차</span>')

# 2. headline
rep('<h2>대표님, 16:30 개인 계정 댓글 2회차까지 나갔어 — 5곳에 “롱패딩이 대파집ㅋㅋ”·“기종은 어쩌게ㅋㅋㅋ” 같은 반말 한마디, 오늘 10곳</h2>',
    '<h2>대표님, 17:25 미리캔버스 16회차 나갔어 — 새 승인 1건(진저브레드맨)·새 거부 2건, 빈 3칸에 신작 3종 제출</h2>')

# 3. routine paragraph count + append today's completed item
rep('까지 — 지금은 <b>9건 완료 · 예정 7회차</b>야. 06:05 <b>아침 브리핑</b>',
    '까지 — 지금은 <b>10건 완료 · 예정 6회차</b>야. 06:05 <b>아침 브리핑</b>')
rep('16:30 <b>개인 계정 댓글 2회차</b>(개인 계정 5곳)까지 나갔어.</p>',
    '16:30 <b>개인 계정 댓글 2회차</b>(개인 계정 5곳)까지 나갔고, '
    '17:25 <b>미리캔버스 디자인허브 16회차</b>(새 승인 1건·새 거부 2건, 신작 3종 제출)까지 나갔어.</p>')

# 4. insert 17:25 completed paragraph after the 16:40 paragraph (and trim its tail)
p1725 = ('      <p><b>17:25</b> <b>미리캔버스 디자인허브 16회차</b> — 17:06 확인에서 <b>심사 대기 17/20건 · 승인 7건</b>으로 바뀌어 있었어. '
         '12-25 8회차 <b>「귀여운 겨울 진저브레드맨 쿠키」</b>가 14:10 <b>승인</b>(14:21 공개 등록)돼 <b>누적 승인 7건</b>이 됐고, '
         '같은 회차 <b>「빨간 목도리 아기 펭귄 캐릭터」</b>·<b>「새해 황금 복조리」</b>는 “피사체 일부 잘림·배경 제거 불완전” 사유로 거부돼 <b>거부 16건</b>이 됐어. '
         '빈 슬롯 3칸에 <b>여백 0px 타이트 크롭</b>(비정사각·긴 변 1500px)·<b>150dpi RGBA</b>로 신작 3종 — '
         '<b>「설날 전통 활 캐릭터」</b>(759×1500)·<b>「봄맞이 벚꽃 가지」</b>(1500×1325)·<b>「입학 축하 새 학기 책가방 캐릭터」</b>(1320×1500) — 을 모두 '
         '<b>PNG 요소·프리미엄(유료)·생성형 AI 체크·키워드 12개</b>로 제출해 다시 <b>심사 대기 20/20건</b>이 됐어. '
         '<b>이걸로 오늘 10건 완료 — 다음은 18:00 쿠파스 3회차</b>야.</p>\n')
rep('이야. <b>이걸로 오늘 9건 완료 — 다음은 17:00 미리캔버스 디자인허브 업로드</b>야.</p>\n',
    '이야.</p>\n' + p1725)

# 5. today summary paragraph miricanvas sentence
rep('<b>미리캔버스</b>는 <b>심사 대기 20/20건 · 승인 6건 · 거부 14건</b> — 17:00 <b>16회차</b>도 빈 슬롯 확인을 먼저 해.',
    '<b>미리캔버스</b>는 17:25 <b>16회차</b>에서 <b>새 승인 1건</b>(「귀여운 겨울 진저브레드맨 쿠키」)과 <b>새 거부 2건</b>(펭귄·복조리)을 확인하고 '
    '신작 3종(「설날 전통 활 캐릭터」·「봄맞이 벚꽃 가지」·「입학 축하 새 학기 책가방 캐릭터」)을 제출해 <b>심사 대기 20/20건 · 승인 7건 · 거부 16건</b>이야.')

# 6. work tab header
rep('<h3>7개 파트 정기 루틴</h3><span>2027-01-02 16:40 기준</span>',
    '<h3>7개 파트 정기 루틴</h3><span>2027-01-02 17:25 기준</span>')

# 7. miricanvas part card (state / times / desc / bar / barlab)
rep('        <div class="state">0 / 1 · 심사 대기 20/20건 · 승인 6건 · 거부 14건 · 17:00 빈 슬롯 확인 선행</div>\n'
    '      </div>\n'
    '      <div class="times"><span class="t now">17:00 예정</span><span class="t">빈 슬롯 확인 선행</span><span class="t">심사 대기 20건</span><span class="t">승인 6 · 거부 14건</span></div>\n'
    '      <div class="desc">어제 17:10 <b>15회차</b> 확인에서 변동 없음(제출 예정 0 · 심사 대기 20/20건 · 수정 요청 0 · 거부 14건 · 승인 6건 — 떡국·꿀호떡·리스·니트 비니·케이크·호빵)이라 <b>빈 슬롯 0칸</b>으로 신규 제작·제출 없이 현황만 챙겼어. 12-25~12-31 제출 20건(8~14회차, 여백 0px 크롭)이 그대로 심사 중이고, 최신은 12-31 제출 <b>「졸업 축하 학사모 아기 부엉이 캐릭터」</b>·<b>「귀여운 겨울 귤 캐릭터」</b>야. 오늘 17:00 <b>16회차</b>는 <b>빈 슬롯 확인을 먼저</b> 하고, 자리가 열리면 같은 <b>여백 0px 타이트 크롭</b>으로 새 소재를 올릴게.</div>\n'
    '      <div class="bar"><i style="width:0%"></i></div>\n'
    '      <div class="barlab"><span>오늘 0 / 1 · 다음 17:00 · 빈 슬롯 확인 선행</span><span>매일 17:00 · 심사 대기 20/20건 · 승인 6 · 거부 14건</span></div>',
    '        <div class="state">1 / 1 · 심사 대기 20/20건 · 승인 7건 · 거부 16건 · 17:25 완료</div>\n'
    '      </div>\n'
    '      <div class="times"><span class="t done">17:00</span><span class="t done">새 승인 1건</span><span class="t done">신작 3종 제출</span><span class="t now">승인 7건</span></div>\n'
    '      <div class="desc">오늘 17:00 <b>16회차 업로드</b> — 17:06 확인에서 12-25 8회차 <b>「귀여운 겨울 진저브레드맨 쿠키」</b>가 14:10 <b>승인</b>(14:21 공개 등록)돼 <b>누적 승인 7건</b>이 됐어(떡국·꿀호떡·리스·비니·케이크·호빵·진저브레드맨). 같은 회차 <b>「빨간 목도리 아기 펭귄 캐릭터」</b>·<b>「새해 황금 복조리」</b>는 “피사체 일부 잘림·배경 제거 불완전” 사유로 거부돼 <b>거부 16건</b>이 됐어. 빈 슬롯 3칸에 <b>여백 0px 타이트 크롭</b>(비정사각·긴 변 1500px)·<b>150dpi RGBA</b>로 신작 3종 — <b>「설날 전통 활 캐릭터」</b>(759×1500)·<b>「봄맞이 벚꽃 가지」</b>(1500×1325)·<b>「입학 축하 새 학기 책가방 캐릭터」</b>(1320×1500) — 을 <b>PNG 요소·프리미엄(유료)·생성형 AI 체크·키워드 12개</b>로 제출해 <b>심사 대기 20/20건</b>이 됐어(영업일 기준 11일 이내 심사 예정).</div>\n'
    '      <div class="bar"><i style="width:100%"></i></div>\n'
    '      <div class="barlab"><span>오늘 1 / 1 완료 · 다음 2027-01-03 17:00</span><span>매일 17:00 · 심사 대기 20/20건 · 승인 7 · 거부 16건</span></div>')

# 8. dayhead
rep('<div class="dayhead"><h3>2027년 1월 2일 토요일</h3><span>9건 완료 · 16:40 기준 · 예정 7회차</span></div>',
    '<div class="dayhead"><h3>2027년 1월 2일 토요일</h3><span>10건 완료 · 17:25 기준 · 예정 6회차</span></div>')

# 9. timeline: demote 16:30 hot, append 17:25 completed hot event
rep('<div class="ev hot"><time>16:30</time>', '<div class="ev"><time>16:30</time>')
EV1725 = ('      <div class="ev hot"><time>17:25</time><span class="dot"></span><div class="body">'
          '<b>🎨 미리캔버스 디자인허브 16회차 완료 — 새 승인 1건 ‘진저브레드맨’, 새 거부 2건, 신작 3종 제출 (심사 대기 20/20건)</b><span>'
          '17:06 확인: 새 승인 12-25 8회차 「귀여운 겨울 진저브레드맨 쿠키」(key 35Ki3uMcvtQtOx6DemuyX, 1189×1500·1.3MB) 14:10 승인·14:21 공개 등록 → 승인 7건(떡국·꿀호떡·리스·비니·케이크·호빵·진저브레드맨) · '
          '새 거부 2건 「빨간 목도리 아기 펭귄 캐릭터」·「새해 황금 복조리」 14:10 “피사체 일부 잘림·배경 제거 불완전” 사유 → 거부 16건 · '
          '빈 슬롯 3칸에 「설날 전통 활 캐릭터」(759×1500·691KB)·「봄맞이 벚꽃 가지」(1500×1325·1.3MB)·「입학 축하 새 학기 책가방 캐릭터」(1320×1500·1.6MB) 여백 0px 타이트 크롭·150dpi·프리미엄·생성형 AI 체크·키워드 12개로 제출 → 심사 대기 20/20건 · '
          '오늘 정기 10 / 16.</span></div></div>\n')
anchor = '</span></div></div>\n    </div>\n\n    <div class="sechead"><h3>오늘 예정 루틴</h3>'
rep(anchor, '</span></div></div>\n' + EV1725 + '    </div>\n\n    <div class="sechead"><h3>오늘 예정 루틴</h3>')

# 10. planned header + remove planned 17:00 row
rep('<div class="sechead"><h3>오늘 예정 루틴</h3><span>7회차 남음 · 16:30 개인 계정 댓글 2회차 완료 · 17:00 미리캔버스 업로드부터 · 22:20 마감</span></div>',
    '<div class="sechead"><h3>오늘 예정 루틴</h3><span>6회차 남음 · 17:00 미리캔버스 16회차 완료 · 18:00 쿠파스 3회차부터 · 22:20 마감</span></div>')
rep('      <div class="ev"><time>17:00</time><span class="dot"></span><div class="body"><b>🎨 미리캔버스 디자인허브 PNG 요소 업로드 — 예정</b><span><b>빈 슬롯 확인 선행</b>(심사 대기 20/20건·승인 6·거부 14건) · 여백 0px 타이트 크롭 규칙</span></div></div>\n', '')

# 11. JS: command sub tail
rep('까지 달았어요 — 지금은 9건 완료·예정 7회차예요. 인스타 게시물은 133개예요.',
    '까지 달았고, 17:25 미리캔버스 디자인허브 16회차(새 승인 「귀여운 겨울 진저브레드맨 쿠키」 14:10 승인 → 승인 7건, 새 거부 「빨간 목도리 아기 펭귄 캐릭터」·「새해 황금 복조리」 → 거부 16건, 빈 슬롯 3칸에 「설날 전통 활 캐릭터」·「봄맞이 벚꽃 가지」·「입학 축하 새 학기 책가방 캐릭터」 여백 0px 타이트 크롭 제출 → 심사 대기 20/20건)까지 나갔어요 — 지금은 10건 완료·예정 6회차예요. 인스타 게시물은 133개예요.')

# 12. JS: command items — replace planned 17:00
rep("        ['17:00','미리캔버스 디자인허브 PNG 요소 업로드 — 예정, 심사 대기 20/20건·승인 6·거부 14건, 빈 슬롯 확인 선행, 여백 0px 크롭 규칙'],\n",
    "        ['17:25','미리캔버스 디자인허브 16회차 완료 — 새 승인 「귀여운 겨울 진저브레드맨 쿠키」(14:10 승인·공개 등록 → 7번째 승인), 새 거부 2건 「빨간 목도리 아기 펭귄 캐릭터」·「새해 황금 복조리」 → 거부 16, 빈 슬롯 3칸에 「설날 전통 활 캐릭터」(759×1500)·「봄맞이 벚꽃 가지」(1500×1325)·「입학 축하 새 학기 책가방 캐릭터」(1320×1500) 여백 0px 타이트 크롭 제출 → 심사 대기 20/20건'],\n")

# 13. JS: lounge/status item
rep("        ['진행','미리캔버스 디자인허브 — 15회차(1-1) 변동 없음(심사 대기 20/20건·승인 6건·거부 14건), 빈 슬롯 0칸이라 제출 없음 · 오늘 17:00 16회차에서 빈 슬롯 확인 선행 · 12-31 14회차 제출 신작 2종 「졸업 축하 학사모 아기 부엉이 캐릭터」·「귀여운 겨울 귤 캐릭터」 심사 중'],\n",
    "        ['진행','미리캔버스 디자인허브 — 16회차(1-2) 새 승인 1건 「귀여운 겨울 진저브레드맨 쿠키」(14:10 승인·공개 등록) → 승인 7건, 새 거부 2건 「빨간 목도리 아기 펭귄 캐릭터」·「새해 황금 복조리」 → 거부 16건, 신작 3종 「설날 전통 활 캐릭터」·「봄맞이 벚꽃 가지」·「입학 축하 새 학기 책가방 캐릭터」 여백 0px 타이트 크롭 제출 → 심사 대기 20/20건'],\n")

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

print('div open/close:', len(re.findall(r'<div\b', s)), len(re.findall(r'</div>', s)))

bad = []
for pat in ['김선복', '선복 님', '선복', '화성', '청주', '금천광장', '피자헛', '피신부부', 'ppuneeppunee', 'didirididi', 'storystory',
            'mukdidi79', 'kimsb2974', 'yangjuni', '010-9367', '9367-2974', '박찬웅', 'tistory.com', 'kakao.com',
            'mak.enough2', 'owo_myang', 'kyngzz_m', 'saladadrink', 'hw_keen_on',
            'hibi_kirokuu', 'letubeurself', 'cozydrama78', 'yoonhaa_maman', 'won.1739']:
    if pat in s:
        bad.append(pat)
print('anonymization hits:', bad)

checks = ['17:25 기준', '10건 완료', '예정 6회차', '6회차 남음 · 17:00 미리캔버스 16회차 완료 · 18:00 쿠파스 3회차부터 · 22:20 마감',
          '2027-01-02 17:25 기준', 'ev hot"><time>17:25', 'ev"><time>16:30', 'width:100%', '오늘 1 / 1 완료 · 다음 2027-01-03 17:00',
          '진저브레드맨', '35Ki3uMcvtQtOx6DemuyX', '설날 전통 활 캐릭터', '봄맞이 벚꽃 가지', '입학 축하 새 학기 책가방 캐릭터',
          '다음은 18:00 쿠파스 3회차야', '심사 대기 20/20건 · 승인 7건 · 거부 16건']
for kw in checks:
    print(kw, s.count(kw))

stale = ['9건 완료', '예정 7회차', '16:40 기준', '1 / 1 · 심사 대기 20건 · 승인 6건 · 거부 14건', '17:00 빈 슬롯 확인 선행']
print('--- stale check (should be 0 except intentional) ---')
for kw in stale:
    print(kw, s.count(kw))
