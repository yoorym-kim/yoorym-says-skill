# yoorym-says — 내가 쓴 것 같은 자기소개서

내 문체와 실제 경험을 바탕으로 한국어 자기소개서 답변을 써주는 Claude Code 플러그인이에요.

- 쓰기 전에 2~3가지를 먼저 물어봐요.
- 자료에 없는 경험이나 수치는 지어내지 않고 `[확인 필요]`로 표시해요.
- 글자 수와 바이트를 스크립트로 세요.
- 경험은 STAR(상황·과제·행동·결과) 순서로 써요.
- AI 말투를 스크립트로 한 번 더 걸러요. "나 같지 않아"라고 알려주면 내 금지 목록에 쌓여요.

## 설치

Claude Code에서 차례로 입력하세요.

```
/plugin marketplace add yoorym-kim/yoorym-says-skill
/plugin install yoorym-says@yoorym-says-marketplace
```

파이썬 3.7 이상이 필요해요 (글자 수 세기).

## 사용

```
/yoorym-says:yoorym-says 지원 동기를 적어주세요 (700자, 공백 포함) / OO회사 백엔드
```

"자소서 문항 답변 써줘"처럼 말해도 돼요.

문항을 복사하지 않고 링크만 줘도 돼요.

```
/yoorym-says:yoorym-says https://회사.career.greetinghr.com/ko/o/12345
```

- 공고나 지원 화면에서 문항을 찾아 먼저 보여주고 확인받아요.
- 로그인이 필요한 사이트(예: 자소설닷컴)는 브라우저에서 직접 로그인해 주세요. Claude in Chrome 확장이 있어야 해요.
- 지원서에 글을 입력하거나 제출하지는 않아요.

## 내 자료

처음 실행하면 `~/.claude/jasoseo-data/`를 만들어요. 직접 쓴 글, 경험, 지난 답변을 링크·파일·붙여넣기로 주면 돼요.

| 파일 | 내용 |
|---|---|
| `voice.md` | 문체 특징과 직접 쓴 원문 |
| `experiences.md` | 경험과 수치 |
| `answers.md` | 지난 문항과 사용한 소재 |

자료는 내 컴퓨터의 이 폴더에만 저장하고, 이 레포에는 들어가지 않아요. 새 경험이 생기면 "자소서 자료 업데이트해줘"라고 하세요.

## 업데이트

```
/plugin marketplace update yoorym-says-marketplace
```
