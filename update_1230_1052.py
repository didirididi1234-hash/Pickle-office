# -*- coding: utf-8 -*-
"""피클 비서실 2026-12-30 (수) 10:52 갱신 — 10:40 스레드 일상 수다 1/3 발행 완료.

10:01 예능(56d13a5) 위에 얹음. 오늘 정기 16건 · 4건 완료 · 예정 12회차.
다음 11:20 개인 계정 댓글 1회차. 수다 1 / 3 · 다음 15:20.
익명화: 실명·도시명·매장명·이메일·티스토리 URL 없음('대표님'만).
"""
import re
import shutil
import esprima

P = 'index.html'
shutil.copyfile(P, 'po_index_20261230_1052_pre.bak')
s = open(P, encoding='utf-8').read()
orig = s


def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        raise SystemExit(f'expected {count} got {n} for: {old[:160]!r}')
    s = s.replace(old, new)


URL = 'https://www.threads.com/@goat__gogo/post/DhjgmZQjzj0'
BODY3 = '가위바위보에서 이기는 법 방금 깨달음 / 내기 전에 눈빛으로 기선제압 빡 하고 / 실제로는 그냥 주먹만 세 번 냄'
METRIC = '조회수 129,591·조회한 사람 101,434·반응 1,107·순 팔로워 +6'

# 1. badge
rep('<span class="badge">2026-12-30 (수) · 10:01 기준 · 오늘 정기 16건 · 3건 완료 · 예정 13회차</span>',
    '<span class="badge">2026-12-30 (수) · 10:52 기준 · 오늘 정기 16건 · 4건 완료 · 예정 12회차</span>')

# 2. headline
rep('<h2>대표님, 10:00 예능 10편까지 나갔어 — MBC 연예대상 김연경 대상·허경환 오열부터 SBS 연예대상 생방송까지</h2>',
    '<h2>대표님, 10:40 일상 수다 1회차 나갔어 — 가위바위보 이기는 법, 눈빛 기선제압 후 주먹만 세 번ㅋㅋ</h2>')

# 3. office summary: count sentence + next routine
rep('지금은 <b>3건 완료 · 예정 13회차</b>야. 06:05 <b>아침 브리핑</b>으로 수요일 아침을 열었고, 08:24 <b>티스토리 수익형 글</b>을 공개 발행했어 — '
    '09:35 <b>쿠파스 1회차</b>(이지하임 기모 방한 양말 · 7,900원)까지 나갔고, 10:00 <b>예능·연예 주절주절 10편</b>도 한 통에 담아 보냈어. '
    '이어서 10:40 오전 수다부터 22:20 밤 수다까지 차례로 돌아.',
    '지금은 <b>4건 완료 · 예정 12회차</b>야. 06:05 <b>아침 브리핑</b>으로 수요일 아침을 열었고, 08:24 <b>티스토리 수익형 글</b>을 공개 발행했어 — '
    '09:35 <b>쿠파스 1회차</b>(이지하임 기모 방한 양말 · 7,900원)까지 나갔고, 10:00 <b>예능·연예 주절주절 10편</b>도 한 통에 담아 보냈고, '
    '10:52 <b>스레드 일상 수다 1회차</b>(가위바위보·기선제압·주먹 세 번)까지 올렸어. 이어서 11:20 개인 계정 댓글부터 22:20 밤 수다까지 차례로 돌아.')

# 4. 10:00 paragraph tail + insert 10:40 completed paragraph right after it
rep('오늘 밤 8시 50분 생방송 — 유재석 vs 지석진 등 6파전이야. <b>이걸로 오늘 3건 완료 — 다음은 10:40 오전 일상 수다</b>야.</p>\n',
    '오늘 밤 8시 50분 생방송 — 유재석 vs 지석진 등 6파전이야.</p>\n')
p1040 = ('      <p>10:40 <b>스레드 일상 수다 1회차</b>를 올렸어 — “<b>' + BODY3 + '</b>” 3줄 초단문 반말 드립이야. '
         '광고·링크·시각 없이 툭 던지는 3줄이고, 게시 직후 프로필 최상단 ‘1분’·게시물 페이지에서 3줄 그대로 노출됐어(아직 답글 0개). '
         '프로필 30일 지표는 <b>조회수 129,591 · 조회한 사람 101,434 · 반응 1,107 · 순 팔로워 +6</b>(10:49 기준)이야. '
         '<b>이걸로 오늘 4건 완료 — 다음은 11:20 개인 계정 댓글</b>이야.</p>\n')
rep('유재석 vs 지석진 등 6파전이야.</p>\n',
    '유재석 vs 지석진 등 6파전이야.</p>\n' + p1040)

# 5. OGQ/threads paragraph tail
rep('일상 수다는 자리 잡은 <b>1~3줄 초단문 드립</b>으로 10:40부터 시간 맞춰 쭉 돌릴게. 어제 소재(라면 물 조절·한강 / 귤·귤껍질 탑 / 사탕 껍질·폭탄 해체)와 겹치지 않는 새 소재로 이어갈게.</p>',
    '일상 수다는 자리 잡은 <b>1~3줄 초단문 드립</b>으로 <b>10:40 1회차</b>를 올렸고, 15:20·22:20 두 회차가 남아 있어. '
    '오늘 1회차 소재(가위바위보·기선제압·주먹 세 번)와 어제 소재(라면 물 조절·한강 / 귤·귤껍질 탑 / 사탕 껍질·폭탄 해체)와 겹치지 않는 새 소재로 이어갈게.</p>')

# 6. work tab header
rep('<h3>7개 파트 정기 루틴</h3><span>12-30 10:01 기준</span>',
    '<h3>7개 파트 정기 루틴</h3><span>12-30 10:52 기준</span>')

# 7. threads part card (state / times / desc / bar / barlab)
rep('        <div class="state">0 / 3 · 다음 10:40</div>\n'
    '      </div>\n'
    '      <div class="times"><span class="t now">10:40</span><span class="t">15:20</span><span class="t">22:20</span></div>\n'
    '      <div class="desc">오늘 10:40·15:20·22:20 세 회차 — 광고·링크 없이 일상 수다만, 정해진 시각은 본문에 쓰지 않고 옆 친구랑 얘기하듯 반말로. 자리 잡은 <b>1~3줄 초단문 드립 스타일 그대로</b> — 길게 늘어놓지 않고 짧게 툭 던지는 방식. 어제 쓴 ‘라면 물 조절·한강·계량’·‘귤·귤껍질 탑·오렌지색’·‘사탕 껍질·폭탄 해체’ 축은 피해서 갈게. 달린 답글은 놓치지 않고 한 건씩 챙겨.</div>\n'
    '      <div class="bar"><i style="width:0%"></i></div>\n'
    '      <div class="barlab"><span>오늘 0 / 3 완료 · 다음 10:40</span><span>10:40 · 15:20 · 22:20</span></div>',
    '        <div class="state">1 / 3 · 다음 15:20</div>\n'
    '      </div>\n'
    '      <div class="times"><span class="t done">10:40</span><span class="t now">15:20</span><span class="t">22:20</span></div>\n'
    '      <div class="desc">오늘 10:40·15:20·22:20 세 회차 — 광고·링크 없이 일상 수다만, 정해진 시각은 본문에 쓰지 않고 옆 친구랑 얘기하듯 반말로. 자리 잡은 <b>1~3줄 초단문 드립 스타일 그대로</b> — 길게 늘어놓지 않고 짧게 툭 던지는 방식. <b>10:40 1회차는 ‘가위바위보에서 이기는 법·눈빛 기선제압·주먹만 세 번’</b> 3줄 드립을 올렸어. 오늘 쓴 ‘가위바위보·기선제압·주먹 세 번’과 어제 쓴 ‘라면 물 조절·한강·계량’·‘귤·귤껍질 탑·오렌지색’·‘사탕 껍질·폭탄 해체’ 축은 피해서 갈게. 달린 답글은 놓치지 않고 한 건씩 챙겨.</div>\n'
    '      <div class="bar"><i style="width:33%"></i></div>\n'
    '      <div class="barlab"><span>오늘 1 / 3 완료 · 다음 15:20</span><span>10:40 · 15:20 · 22:20</span></div>')

# 8. dayhead
rep('<span>3건 완료 · 10:01 기준 · 예정 13회차</span>',
    '<span>4건 완료 · 10:52 기준 · 예정 12회차</span>')

# 9. timeline: demote 10:00 hot, trim its tail, add 10:40 completed hot card
rep('<div class="ev hot"><time>10:00</time>', '<div class="ev"><time>10:00</time>')
rep('유재석 vs 지석진 등 6파전. 다음은 10:40 오전 일상 수다.</span></div></div>',
    '유재석 vs 지석진 등 6파전.</span></div></div>')
ev1040 = ('      <div class="ev hot"><time>10:40</time><span class="dot"></span><div class="body">'
          '<b>💬 스레드 일상 수다 1회차 발행 완료 — 가위바위보 이기는 법</b><span>'
          '“' + BODY3 + '” 3줄 초단문 반말 드립 · 답글 0 · ' + URL + ' · 프로필 30일 ' + METRIC +
          ' · 오늘 수다 1 / 3, 다음은 15:20 오후 2회차.</span></div></div>\n')
anchor = '</div></div>\n    </div>\n\n\n    <div class="sechead"><h3>오늘 예정 루틴</h3>'
rep(anchor, '</div></div>\n' + ev1040 + '    </div>\n\n\n    <div class="sechead"><h3>오늘 예정 루틴</h3>')

# 10. planned header + remove planned 10:40 event
rep('<div class="sechead"><h3>오늘 예정 루틴</h3><span>13회차 남음 · 10:40 스레드 일상 수다부터 · 22:20 마감</span></div>',
    '<div class="sechead"><h3>오늘 예정 루틴</h3><span>12회차 남음 · 11:20 개인 계정 댓글부터 · 22:20 마감</span></div>')
rep('      <div class="ev"><time>10:40</time><span class="dot"></span><div class="body"><b>💬 스레드 오전 일상 수다 1회차 — 예정</b>'
    '<span>1~3줄 초단문 드립 · 광고·링크 없이 · 정해진 시각은 본문에 쓰지 않기</span></div></div>\n', '')

# 11. JS: command sub tail
rep('까지 한 통에 보내 오늘 3건 완료·예정 13회차예요.\',',
    '까지 한 통에 보내고, 10:40 스레드 일상 수다 1회차(가위바위보·기선제압·주먹 세 번 — “' + BODY3 + '”, 답글 0, ' + URL + ', 30일 ' + METRIC + ')까지 올려 오늘 4건 완료·예정 12회차예요.\',')

# 12. JS: command items — replace planned 10:40 with completed
rep("        ['10:40','스레드 오전 일상 수다 1회차 — 예정, 1~3줄 초단문 드립'],\n",
    "        ['10:40','스레드 오전 일상 수다 1회차 완료 — “" + BODY3 + "” 3줄 초단문 반말, 답글 0, " + URL + ", 30일 " + METRIC + "'],\n")

# 13. JS: threads-chat pin tags/sub/items
rep("name: '스레드수다 파트', tags: [['g','오늘 0/3 · 다음 10:40']],",
    "name: '스레드수다 파트', tags: [['g','오늘 1/3 · 다음 15:20']],")
rep('광고 없이 수다만. 달린 답글은 놓치지 않고 한 건씩 챙겨요. 오늘은 10:40·15:20·22:20 세 회차예요. 자리 잡은 1~3줄 초단문 드립 스타일 그대로 — 길게 늘어놓지 않고 짧게 툭 던지는 방식으로 갈게요. 어제 쓴 ‘라면 물 조절·한강·계량’·‘귤·귤껍질 탑·오렌지색’·‘사탕 껍질·폭탄 해체’ 축은 피해서 갈게요.',
    '광고 없이 수다만. 달린 답글은 놓치지 않고 한 건씩 챙겨요. 오늘은 10:40·15:20·22:20 세 회차예요. 자리 잡은 1~3줄 초단문 드립 스타일 그대로 — 길게 늘어놓지 않고 짧게 툭 던지는 방식으로 갈게요. 10:40 1회차는 ‘가위바위보·기선제압·주먹 세 번’ 3줄 드립을 올렸어요(' + URL + ', 답글 0, 30일 ' + METRIC + '). 오늘 쓴 ‘가위바위보·기선제압·주먹 세 번’과 어제 쓴 ‘라면 물 조절·한강·계량’·‘귤·귤껍질 탑·오렌지색’·‘사탕 껍질·폭탄 해체’ 축은 피해서 갈게요.')
rep("        ['10:40','1회차 — 예정, 1~3줄 초단문 드립'],\n",
    "        ['10:40','1회차 완료 — “" + BODY3 + "” 3줄 초단문 반말, 답글 0, " + URL + ", 30일 " + METRIC + "'],\n")

assert s != orig
open(P, 'w', encoding='utf-8').write(s)
print('changed chars:', len(s) - len(orig))

# esprima syntax check on every inline script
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

checks = ['10:52 기준', '4건 완료', '예정 12회차', '1 / 3 · 다음 15:20', '12회차 남음 · 11:20 개인 계정 댓글부터',
          '3건 완료', '예정 13회차', '13회차 남음', '0 / 3', '다음 10:40', '12-30 10:52 기준',
          '스레드 일상 수다 1회차 발행 완료', 'ev hot"><time>10:40', 'ev hot"><time>10:00',
          '스레드 오전 일상 수다 1회차 — 예정', 'width:33%', 'width:0%', '오늘 1 / 3 완료', '오늘 1/3 · 다음 15:20',
          'DhjgmZQjzj0', '10:40 스레드 일상 수다 1회차 — 예정', '예능 10:00 예정', '12:30 쿠파스 2회차 — 예정']
for kw in checks:
    print(kw, s.count(kw))
