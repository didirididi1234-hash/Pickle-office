# -*- coding: utf-8 -*-
"""피클 비서실 2027-01-02 (토) 18:15 갱신 — 18:00 쿠파스 3회차 완료.

17:25 갱신(afcd353) 위에 얹음. 오늘 정기 16건 · 11건 완료 · 예정 5회차.
다음 19:30 OGQ 스티커 제작 2회차.
익명화: 실명·도시명·매장명·이메일·타인 핸들 없음('대표님'만).
"""
import re
import shutil
import esprima

P = 'index.html'
shutil.copyfile(P, '/workspace/work/po_index_20270102_1815_pre.bak')
s = open(P, encoding='utf-8').read()
orig = s


def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        raise SystemExit(f'expected {count} got {n} for: {old[:160]!r}')
    s = s.replace(old, new)


# 1. badge
rep('<span class="badge">2027-01-02 (토) · 17:25 기준 · 오늘 정기 16건 · 10건 완료 · 예정 6회차</span>',
    '<span class="badge">2027-01-02 (토) · 18:15 기준 · 오늘 정기 16건 · 11건 완료 · 예정 5회차</span>')

# 2. headline
rep('<h2>대표님, 17:25 미리캔버스 16회차 나갔어 — 새 승인 1건(진저브레드맨)·새 거부 2건, 빈 3칸에 신작 3종 제출</h2>',
    '<h2>대표님, 18:15 쿠파스 3회차 나갔어 — 다이아나홈 LED 미니 좌식 화장대 26,800원, 뚜껑 열면 거울에 불이ㅋㅋ</h2>')

# 3. routine paragraph count + append today's completed item
rep('까지 — 지금은 <b>10건 완료 · 예정 6회차</b>야. 06:05 <b>아침 브리핑</b>',
    '까지 — 지금은 <b>11건 완료 · 예정 5회차</b>야. 06:05 <b>아침 브리핑</b>')
rep('17:25 <b>미리캔버스 디자인허브 16회차</b>(새 승인 1건·새 거부 2건, 신작 3종 제출)까지 나갔어.</p>',
    '17:25 <b>미리캔버스 디자인허브 16회차</b>(새 승인 1건·새 거부 2건, 신작 3종 제출)까지 나갔고, '
    '18:15 <b>쿠파스 3회차</b>(다이아나홈 LED 미니 좌식 화장대 26,800원)까지 나갔어.</p>')

# 4. insert 18:15 completed paragraph after the 17:25 paragraph (and trim its tail)
p1815 = ('      <p><b>18:15</b> <b>쿠파스 3회차</b> — <b>다이아나홈 LED 미니 좌식 화장대(26,800원·로켓배송)</b>를 스레드·인포크링크·인스타 릴스 세 채널에 올렸어. '
         'lowestprice.kr(1/2 26,800원·로켓배송, 6일 기록 내내 같은 가격)·4UPrice(1/1 갱신 26,800원·로켓배송, 역대 최고 36,300원) 2곳 26,800원 일치. '
         '쿠팡 PDP는 사용권한 없음으로 막혀 판매자·제조사·평점·상품평 수·도착일은 확인 못 해 뺐고, ‘최저가’ 문구도 넣지 않았어. '
         '모션영상 1080×1920·30fps·7.20초(첫 프레임 ‘뚜껑 열면 거울에 불이 켜짐ㅋㅋ’, 흰 바탕·검정 글씨 자막) · 스레드 본문에 영상 1번·이미지 2번 첨부 · '
         '첫 댓글에 단축 링크·공정위 문구 → 쿠팡 링크 카드 렌더 확인 · 인포크링크 카드 맨 위 반영 · 인스타 릴스 업로드 완료. '
         '인스타 게시물 <b>133 → 134</b> · 스레드 30일 지표 조회수 <b>96,135</b>·조회한 사람 <b>74,953</b>·반응 <b>867</b>·순 팔로워 <b>+6</b>. '
         '<b>이걸로 오늘 11건 완료 — 다음은 19:30 OGQ 스티커 제작 2회차</b>야. 오늘 쿠파스 3 / 4 · 다음 21:00.</p>\n')
rep('로 제출해 다시 <b>심사 대기 20/20건</b>이 됐어. <b>이걸로 오늘 10건 완료 — 다음은 18:00 쿠파스 3회차</b>야.</p>\n',
    '로 제출해 다시 <b>심사 대기 20/20건</b>이 됐어.</p>\n' + p1815)

# 5. work tab header
rep('<h3>7개 파트 정기 루틴</h3><span>2027-01-02 17:25 기준</span>',
    '<h3>7개 파트 정기 루틴</h3><span>2027-01-02 18:15 기준</span>')

# 6. coupang part card (state / times / desc / bar / barlab)
rep('        <div class="state">2 / 4 · 다음 18:00</div>\n'
    '      </div>\n'
    '      <div class="times"><span class="t done">09:00</span><span class="t done">12:30</span><span class="t now">18:00</span><span class="t">21:00</span></div>\n'
    '      <div class="desc"><b>12:30 2회차 완료(12:45)</b>',
    '        <div class="state">3 / 4 · 다음 21:00</div>\n'
    '      </div>\n'
    '      <div class="times"><span class="t done">09:00</span><span class="t done">12:30</span><span class="t done">18:00</span><span class="t now">21:00</span></div>\n'
    '      <div class="desc"><b>18:00 3회차 완료(18:15)</b>', count=1)
i0 = s.index('<div class="desc"><b>18:00 3회차 완료(18:15)</b>')
i1 = s.index('</div>', i0) + len('</div>')
newdesc = ('<div class="desc"><b>18:00 3회차 완료(18:15)</b> — <b>다이아나홈 LED 미니 좌식 화장대(26,800원 · 로켓배송)</b>를 스레드·인포크링크·인스타 릴스 세 채널에 올렸어. '
           'lowestprice(1/2 26,800원)·4UPrice(1/1 26,800원) 2곳 일치 · 로켓배송 · 모션영상 1080×1920·30fps·7.20초(첫 프레임 ‘뚜껑 열면 거울에 불이 켜짐ㅋㅋ’) · '
           '첫 댓글에 단축 링크·공정위 문구 · 인포크링크 카드 맨 위 반영 · 인스타 게시물 <b>133 → 134</b> · '
           '스레드 30일 조회수 96,135·조회한 사람 74,953·반응 867·순 팔로워 +6. '
           '오늘 09:00 오랑우탄 인형·12:30 텀블러와 겹치지 않는 <b>좌식 화장대(홈인테리어)</b> 축이었고, <b>21:00 4회차</b>는 이 상품과 겹치지 않는 새 상품으로 올릴게.</div>')
s = s[:i0] + newdesc + s[i1:]
rep('      <div class="bar"><i style="width:50%"></i></div>\n'
    '      <div class="barlab"><span>오늘 2 / 4 완료 · 다음 18:00</span><span>09:00 · 12:30 · 18:00 · 21:00</span></div>',
    '      <div class="bar"><i style="width:75%"></i></div>\n'
    '      <div class="barlab"><span>오늘 3 / 4 완료 · 다음 21:00</span><span>09:00 · 12:30 · 18:00 · 21:00</span></div>')

# 7. dayhead
rep('<div class="dayhead"><h3>2027년 1월 2일 토요일</h3><span>10건 완료 · 17:25 기준 · 예정 6회차</span></div>',
    '<div class="dayhead"><h3>2027년 1월 2일 토요일</h3><span>11건 완료 · 18:15 기준 · 예정 5회차</span></div>')

# 8. timeline: demote 17:25 hot, append 18:15 completed hot event
rep('<div class="ev hot"><time>17:25</time>', '<div class="ev"><time>17:25</time>')
EV1815 = ('      <div class="ev hot"><time>18:15</time><span class="dot"></span><div class="body">'
          '<b>🧵 쿠파스 18:00 3회차 — 다이아나홈 LED 미니 좌식 화장대 26,800원(로켓배송), 스레드·인포크링크·인스타 릴스 세 채널 발행</b><span>'
          '18:00 회차 · lowestprice(1/2 26,800원)·4UPrice(1/1 26,800원) 2곳 일치 · 로켓배송 · '
          '모션영상 1080×1920·30fps·7.20초(첫 프레임 ‘뚜껑 열면 거울에 불이 켜짐ㅋㅋ’) · 대표컷 1장 → 크롭 8종 · 흰 박스·검정 글씨 자막 8컷 · '
          '스레드 영상 1번·이미지 2번·첫 댓글 링크 카드 https://www.threads.com/@goat__gogo/post/DhsBTaoDwuJ · '
          '스레드 글 https://www.threads.com/@goat__gogo/post/DhsBO_aj20W · 인포크링크 카드 맨 위 https://link.inpock.co.kr/goat__gogo · '
          '인스타 릴스 https://www.instagram.com/goat__gogo/reel/DhsBq9YBxWl/ · 단축 링크 https://link.coupang.com/a/jYSuCcEpPM · '
          '인스타 게시물 133 → 134 · 30일 조회수 96,135·조회한 사람 74,953·반응 867·순 팔로워 +6 · 오늘 정기 11 / 16.</span></div></div>\n')
anchor = '</span></div></div>\n    </div>\n\n    <div class="sechead"><h3>오늘 예정 루틴</h3>'
rep(anchor, '</span></div></div>\n' + EV1815 + '    </div>\n\n    <div class="sechead"><h3>오늘 예정 루틴</h3>')

# 9. planned header + remove planned 18:00 row
rep('<div class="sechead"><h3>오늘 예정 루틴</h3><span>6회차 남음 · 17:00 미리캔버스 16회차 완료 · 18:00 쿠파스 3회차부터 · 22:20 마감</span></div>',
    '<div class="sechead"><h3>오늘 예정 루틴</h3><span>5회차 남음 · 18:00 쿠파스 3회차 완료 · 19:30 OGQ 스티커 제작 2회차부터 · 22:20 마감</span></div>')
rep('      <div class="ev"><time>18:00</time><span class="dot"></span><div class="body"><b>쿠파스 3회차 — 예정</b><span>세 채널 동시 발행 · 첫 댓글에 링크·공정위 문구</span></div></div>\n', '')

# 10. JS: command sub tail
rep('까지 나갔어요 — 지금은 10건 완료·예정 6회차예요. 인스타 게시물은 133개예요.',
    '까지 나갔고, 18:15 쿠파스 3회차(다이아나홈 LED 미니 좌식 화장대 26,800원·로켓배송 — lowestprice 1/2·4UPrice 1/1 2곳 26,800원 일치, '
    '모션영상 7.20초 첫 프레임 ‘뚜껑 열면 거울에 불이 켜짐ㅋㅋ’, 스레드·인포크링크·인스타 릴스 세 채널, 인스타 게시물 133 → 134, '
    '30일 조회수 96,135·조회한 사람 74,953·반응 867·순 팔로워 +6)까지 나갔어요 — 지금은 11건 완료·예정 5회차예요. 인스타 게시물은 134개예요.')

# 11. JS: command items — replace planned 18:00
rep("        ['18:00','쿠파스 3회차 — 예정'],\n",
    "        ['18:15','쿠파스 3회차 완료 — 다이아나홈 LED 미니 좌식 화장대(26,800원·로켓배송), lowestprice 1/2·4UPrice 1/1 2곳 교차, 스레드·인포크링크·인스타 릴스, 인스타 게시물 133→134'],\n")

# 12. JS: coupang part tags/sub/items
rep("name: '쿠파스 파트', tags: [['g','@goat__gogo'],['','오늘 2/4 · 다음 18:00']],",
    "name: '쿠파스 파트', tags: [['g','@goat__gogo'],['','오늘 3/4 · 다음 21:00']],")
rep('09:00 1회차는 오랑우탄 인형, 12:30 2회차는 오덴세 루프 텀블러로 갔어요.',
    '09:00 1회차는 오랑우탄 인형, 12:30 2회차는 오덴세 루프 텀블러, 18:00 3회차는 다이아나홈 LED 미니 좌식 화장대로 갔어요.')
rep('를 올려 오늘 2/4 완료·다음 18:00이에요. 18:00 3회차는 이 상품들과 겹치지 않는 새 상품으로 갈게요. 인스타 게시물은 133개예요.',
    '를, 18:00 3회차로 다이아나홈 LED 미니 좌식 화장대(26,800원·로켓배송)를 올려 오늘 3/4 완료·다음 21:00이에요. '
    '21:00 4회차는 이 상품들과 겹치지 않는 새 상품으로 갈게요. 인스타 게시물은 134개예요.')
rep("        ['18:00','3회차 — 예정, 세 채널 동시 발행'],\n",
    "        ['18:15','3회차 완료 — 다이아나홈 LED 미니 좌식 화장대(26,800원·로켓배송), 스레드·인포크링크·인스타 릴스, 인스타 게시물 133→134'],\n")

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

checks = ['18:15 기준', '11건 완료', '예정 5회차', '5회차 남음 · 18:00 쿠파스 3회차 완료 · 19:30 OGQ 스티커 제작 2회차부터 · 22:20 마감',
          '2027-01-02 18:15 기준', 'ev hot"><time>18:15', 'ev"><time>17:25', 'width:75%', '오늘 3 / 4 완료 · 다음 21:00',
          '다이아나홈 LED 미니 좌식 화장대', '133 → 134', '96,135', '다음은 19:30 OGQ 스티커 제작 2회차야']
for kw in checks:
    print(kw, s.count(kw))

stale = ['10건 완료', '예정 6회차', '17:25 기준', '2 / 4 · 다음 18:00', '오늘 2 / 4 완료', '53.4']
print('--- stale check ---')
for kw in stale:
    print(kw, s.count(kw))
