# BAR macOS 개발 대화 29

## 사용자 1

<recommended_plugins>
Here is a list of plugins that are available but not installed.

- Airtable (airtable@openai-curated-remote)
- Alpaca (alpaca@openai-curated-remote)
- Apollo.io (apollo@openai-curated-remote)
- Spotify (app-〈해시·식별값〉@openai-curated-remote)
- Apple Music (app-〈해시·식별값〉@openai-curated-remote)
- LONA Trading Assistant (app-〈해시·식별값〉@openai-curated-remote)
- SciSpace (app-〈해시·식별값〉@openai-curated-remote)
- Tarot (app-〈해시·식별값〉@openai-curated-remote)
- Todoist: To Do List & Calendar (app-〈해시·식별값〉@openai-curated-remote)
- Consensus (app-〈해시·식별값〉@openai-curated-remote)
- Sider Scholar (app-〈해시·식별값〉@openai-curated-remote)
- True Sky (app-〈해시·식별값〉@openai-curated-remote)
- Bigdata.com (app-〈해시·식별값〉@openai-curated-remote)
- Gamma (app-〈해시·식별값〉@openai-curated-remote)
- Tredict (app-〈해시·식별값〉@openai-curated-remote)
- Maersk (app-〈해시·식별값〉@openai-curated-remote)
- Dropbox (app-〈해시·식별값〉@openai-curated-remote)
- Parqet (app-〈해시·식별값〉@openai-curated-remote)
- Interactive Brokers (IBKR) (app-〈해시·식별값〉@openai-curated-remote)
- Financial Datasets (app-〈해시·식별값〉@openai-curated-remote)
- Fathom (app-〈해시·식별값〉@openai-curated-remote)
- vidIQ (app-〈해시·식별값〉@openai-curated-remote)
- TickTick:To-Do List & Calendar (app-〈해시·식별값〉@openai-curated-remote)
- Plaud (app-〈해시·식별값〉@openai-curated-remote)
- Wolfram (app-〈해시·식별값〉@openai-curated-remote)
- Runway (app-〈해시·식별값〉@openai-curated-remote)
- Caliber (app-〈해시·식별값〉@openai-curated-remote)
- COROS (app-〈해시·식별값〉@openai-curated-remote)
- TradingCursor (app-〈해시·식별값〉@openai-curated-remote)
- CoinMarketCap (app-〈해시·식별값〉@openai-curated-remote)
- Trello (app-〈해시·식별값〉@openai-curated-remote)
- Longbridge (app-〈해시·식별값〉@openai-curated-remote)
- freddy (app-〈해시·식별값〉@openai-curated-remote)
- Higgsfield (app-〈해시·식별값〉@openai-curated-remote)
- Stocktwits (app-〈해시·식별값〉@openai-curated-remote)
- CoinGecko (app-〈해시·식별값〉@openai-curated-remote)
- Asana (asana@openai-curated-remote)
- Atlassian Rovo (atlassian-rovo@openai-curated-remote)
- Base44 (base44@openai-curated-remote)
- Binance (binance@openai-curated-remote)
- Box (box@openai-curated-remote)
- Canva (canva@openai-curated-remote)
- ClickUp (clickup@openai-curated-remote)
- Cloudflare (cloudflare@openai-curated-remote)
- 〈별도 프로젝트〉 Security (〈별도 프로젝트〉-security@openai-curated-remote)
- Figma (figma@openai-curated-remote)
- Gmail (gmail@openai-curated-remote)
- Google Calendar (google-calendar@openai-curated-remote)
- Google Drive (google-drive@openai-curated-remote)
</recommended_plugins>
# AGENTS.md instructions for 〈로컬 파일〉

<INSTRUCTIONS>
# BAR Apple Silicon Repository Instructions

## Mandatory graphics contract

Before changing or evaluating anything related to GL4, CUS, NoGS, Lua rendering,
Recoil graphics, Mesa/Zink, Vulkan, MoltenVK, Metal, or graphics-related upstream
PRs, read and follow `GL4-CAPABILITY-CONTRACT.md` in the repository root.

This contract is a project invariant, not a historical note. A newer upstream
version, a merged PR, or an approved PR must not override it without an explicit
project decision.

## Permanent guardrails

- Treat the exposed OpenGL/GLSL version and actual shader-stage support as
  separate facts.
- Never infer Geometry Shader support from a GL version, GLSL version, Mesa/Zink
  renderer string, operating system, or upstream approval alone.
- Keep CUS GL4 available. Do not solve a Zink or MoltenVK problem by broadly
  disabling BAR's primary unit renderer.
- Preserve the Run57 explicit NoGS primitive strategy for unsupported
  Geometry-Shader-dependent presentation paths.
- Keep visual compatibility work outside synced game logic. Multiplayer
  determinism is a hard boundary.
- Evaluate upstream changes against the complete active path:
  `BAR/Recoil OpenGL -> Mesa/Zink -> Vulkan Loader -> MoltenVK -> Metal`.
- The BAR-chobby and bar-lobby lanes must receive the same shared translation
  runtime behavior unless an explicit split is requested.
- Preserve official synced-content purity in the bar-chobby lane. Only
  unsynced LuaUI overlays and engine/runtime corrections proven not to change
  simulation behavior belong there.
- Treat bar-lobby as the latest/polishing lane. It may carry explicitly tracked
  patched content, including changes that cannot enter the content-pure lane.
- Submit synced GL4/NoGS content work, including Nano or Energy Explosion
  changes, to the official BAR content project rather than forcing it into
  bar-chobby.
- Use "simulation desync" for multiplayer determinism failures and keep it
  distinct from GPU async waits, the local async-wait workaround, or ordinary
  asynchronous rendering.
- 〈개인·작업 식별자〉 currently owns the Homebrew distribution path. Complete and validate
  this project's independent local app/bundle structure before considering a
  Homebrew integration or takeover.
- Do not rebuild or replace a Recoil engine binary without explicit approval.

</INSTRUCTIONS>

## 사용자 2

<〈별도 프로젝트〉_delegation>
  <source_thread_id>〈개인·작업 식별자〉</source_thread_id>
  <input>BAR Apple Silicon 포트에서 장시간 또는 렌더 상태 전환 뒤 점진적으로 나타나는 마젠타·사이온·옐로우 사각 블록 및 UI 오염을 정밀 진단해 주세요. PIP/미니맵 내부에 격자나 다른 내용이 섞이기도 하지만, PIP와 무관한 일반 UI(예: 우하단 플레이어/자원 표시)에도 발생하므로 PIP나 최신 Radar Preview를 근본 원인으로 전제하지 마세요. 이 현상은 과거부터 드물게 있었고 최근 Run65 무렵 더 심해졌습니다. Radar Preview, PIP 확대/축소, Supersampling 전환, Settings/Quit 등은 원인이 아니라 자원 재생성·렌더 패스 전환을 통해 기존 취약점을 드러내는 방아쇠일 수 있습니다.

현재 포트는 매우 잘 작동하므로 조사 우선, 수정 금지로 시작해 주세요. 활성 앱 `sources/bar-lobby/dist/mac-arm64/BAR.app`, Run54 복구점, 엔진 바이너리, 번역 스택, synced 콘텐츠를 절대 변경하거나 재빌드하지 마세요. 먼저 저장된 Run 기록·마크다운·로그·스크린샷과 현재 소스의 읽기 전용 비교로 최초 발생 시점과 악화 시점을 좁히고, 색 블록이 (1) 공유 GL 상태 누수, (2) R2T/FBO·텍스처 수명 및 재사용, (3) 셰이더/VAO/VBO/SSBO 바인딩 누수, (4) 블렌딩·컬러마스크·스텐실·뷰포트·스키서 복구 누락, (5) Zink/MoltenVK 동기화 또는 자원 aliasing 가운데 어디에 가까운지 증거 중심으로 분류해 주세요. 증상 화면과 오염을 운반하는 화면을 원인으로 오인하지 말고, Radar/PIP는 잠재적 증폭 경로로만 취급하세요.

작업 전 저장소 루트의 `GL4-CAPABILITY-CONTRACT.md`와 BAR macOS 포트 지침을 따르세요. bar-lobby와 bar-chobby의 공통 번역층 계약, Run57 NoGS 정책, synced 순도, Run54 보존을 지키세요. 폭넓은 패치나 추측성 수정은 하지 말고, 먼저 정밀 진단 결과와 가장 안전한 비파괴적 분리 실험 순서를 제시해 주세요.</input>
</〈별도 프로젝트〉_delegation>

## 답변 3

`bar-macos-port` 스킬을 적용해 포트의 보존 규칙과 진단 절차를 먼저 고정하겠습니다. 활성 앱·Run54·엔진·번역 스택·synced 콘텐츠에는 손대지 않고, 기록·로그·이미지·소스의 읽기 전용 증거만으로 발생 시점과 오염 경로를 분류하겠습니다.

## 답변 4

계약을 확인했습니다. 이번 진단에서는 GL/GLSL 버전이나 Zink 표시 문자열을 실제 단계 지원의 증거로 쓰지 않고, Run57 NoGS·CUS 유지·공통 번역층·synced 경계를 그대로 적용하겠습니다. 이제 저장된 실행 기록에서 “최초 관찰”과 “Run65 전후 악화”를 먼저 시간축으로 만들고, 그 뒤 화면 증상과 실제 상태/자원 소유자를 분리해 보겠습니다.

## 답변 5

초기 기록만으로도 중요한 선행 사실이 보입니다. Run62 이전부터 Pause/Options 화면 복사 오염과 Unit Stats의 R2T/display-list 오염이 이미 재현됐고, Run65에서 새로 생긴 현상이라고 보기 어렵습니다. 따라서 Run65의 Radar/PIP 변경은 “발명자”가 아니라 기존 결함을 더 자주 노출한 후보로 두고, 이제 실제 색 패턴·공간 경계·로그 시점을 대조하겠습니다.

## 사용자 6

<〈별도 프로젝트〉_delegation>
  <source_thread_id>〈개인·작업 식별자〉</source_thread_id>
  <input>혼선을 막기 위한 정리 문서를 먼저 만들었습니다: `reports/run65-ui-color-block-contamination-handoff-20260827.md`. 이 문서를 첫 기준으로 읽고, 특히 `Do Not Promote These Into Root-Cause Claims`, `Trigger Versus Owner Rule`, 보호 범위와 Stop Conditions를 지켜 주세요. 과거 Run/backup/artifact의 여러 `gui_pip.lua`를 한꺼번에 검색해 활성 세대와 섞지 말고, `reports/hq-status.md`가 지정한 활성 lane과 이름이 붙은 비교 세대만 사용하세요. 지금은 어떤 파일도 고치지 말고, 먼저 기존 증거로 발생 연표와 마지막 저빈도/정상 세대에서 최초 악화 세대까지의 좁은 변경 목록을 작성해 주세요.</input>
</〈별도 프로젝트〉_delegation>

## 답변 7

새 handoff 문서를 최우선 기준으로 전환하겠습니다. 여기서 지정한 금지 주장·Trigger/Owner 구분·Stop Conditions를 먼저 읽고, 이후 검색 범위도 활성 lane과 명시된 비교 세대로만 제한하겠습니다. 아직 어떤 파일도 수정하거나 실행 중 앱을 건드리지 않았습니다.

## 사용자 8

ultra로 진단하는게 낫겠니? 현재는 max

## 답변 9

이 판단은 〈별도 프로젝트〉의 reasoning 설정에 관한 것이므로 `openai-docs` 스킬 기준으로 확인하겠습니다. 진단 자체는 계속 읽기 전용이며, 설정을 임의로 바꾸지는 않겠습니다.

## 답변 10

지금은 **max 유지가 더 낫습니다**. 이 작업은 서로 독립적인 조각을 빨리 병렬화하기보다, 한 세대의 증거를 다음 세대와 섞지 않고 단일 연표·단일 인과 사슬로 검증하는 일이기 때문입니다.

공식 문서상 `max`는 가장 어려운 품질 우선 작업에서 더 많은 탐색·검증을 위한 설정이고, 〈별도 프로젝트〉의 `ultra`는 단순히 “max보다 더 오래 생각”이라기보다 독립 작업으로 잘 나뉘는 문제에서 이점이 있는 multi-agent형 모드에 가깝습니다. 지금은 혼선 방지가 더 중요하므로 max가 적합합니다. 이후 원인 경계가 2–3개로 명확히 갈라지면 그때 ultra가 유용할 수 있습니다. OpenAI 모델 가이드

## 답변 11

연표에서 두 표현을 구분하겠습니다. 과거의 보라·초록 R2T 깨짐과 display-list 글자 오염은 “동일 소유자 가능성이 있는 전조”이지, 현재의 마젠타·사이온·옐로우 블록과 완전히 같은 현상으로 소급 확정하지 않겠습니다. 현재 색 블록 자체는 Run65 저장 화면이 첫 직접 증거인지 확인 중입니다.

## 답변 12

현재 연표의 가장 안전한 경계는 이렇습니다. Run54는 “완전 무결함”이 아니라 보존된 저빈도/복구 기준점이고, Run65는 색 블록의 첫 직접 저장 증거이자 명확한 악화 세대입니다. Run64는 시각 수락이 미완료라 정상 세대로 단정할 수 없으므로, Run64→65만 원인 구간이라고 좁히지 않고 Run63의 실제 MSAA 활성화와 Run64의 supersampling·폰트 자원 변화까지 압력 단계로 따로 보겠습니다.

## 답변 13

활성 게임 콘텐츠 소스는 `sources/beyond-all-reason-content`가 아닙니다. 그 작업 트리는 6월 커밋과 로컬 변경이 섞여 있어 이번 증거에서 제외했습니다. Run65 로그가 명시한 정확한 콘텐츠 세대 `test-31090-ed5bbbe`만 공식 읽기 전용 reference clone에서 조회해, AdvPlayersList·Reclaim·Radar Preview 세 파일로 범위를 고정하겠습니다.

## 답변 14

잠긴 공식 reference clone에는 `ed5bbbe` 객체가 없어서 여기서 fetch하지 않겠습니다. 활성 게임 아카이브를 로컬 Rapid 캐시에서 정확히 식별할 수 있는지 먼저 확인하고, 불가능할 때만 공식 GitHub의 해당 커밋 파일을 읽기 전용으로 조회하겠습니다.

## 답변 15

Rapid 캐시에서 `test-31090-ed5bbbe`의 정확한 여섯 파일을 찾았습니다. 이제 추정 소스가 아니라 그 실행에서 실제 로드된 바이트를 읽고 있습니다. 특히 우하단 자원 블록이 0.15초 주기로 재생성되는 display list인지, Radar Preview가 별도 VAO/SSBO 경로인지 확인해 공통 소유자와 단순 동시 피해를 분리하겠습니다.

## 답변 16

BAR macOS 포트 지침과 GL4 계약을 기준으로, 이제 활성 엔진의 Lua 렌더 호출 경계가 `DepthMask·SSBO·VAO·FBO` 상태를 실제로 복구하는지 확인하겠습니다. 이 확인이 끝나면 Run54 이후의 좁은 악화 구간과 다섯 원인군의 우선순위를 증거 수준별로 정리하겠습니다. 파일은 계속 읽기 전용으로만 다룹니다.

## 답변 17

엔진 경계에서 중요한 사실이 확인됐습니다. LuaUI 위젯별 상태 격리는 기본적으로 꺼져 있어 같은 호출 안의 위젯들은 상태를 공유합니다. 반면 Radar의 `DepthMask(false)`는 Lua 월드 렌더 기본값과 같아 단독 누수 증거가 아니며, SSBO 5번 바인딩은 자동 해제되지 않습니다. 이제 활성 콘텐츠 안에서 5번 슬롯 충돌이 실제로 있는지와 오염된 플레이어 자원 패널의 표시목록 재사용 경로를 대조하겠습니다.

## 답변 18

분류가 수렴했습니다. 핵심은 PIP/Radar 자체보다, 오래된 “표시 목록(display list) 재생·재사용 경로”가 Run58 이후의 스택 및 Run63–65의 렌더 전환 압력에서 더 쉽게 드러난다는 쪽입니다. 이제 연표, 좁은 변경 목록, 가설 순위와 비파괴 분리 실험을 한 번에 정리하겠습니다.

## 사용자 19

Radar는 문제가 아닌 거 같은데〈개인·작업 식별자〉 너무 Radar로 몰지마; 공식 PR에서 바뀐 걸 모르고 그걸 문제처럼 지적했던거 뿐이니깐.

## 답변 20

맞습니다. Radar Preview는 현재 원인·증폭 후보에서 제외하겠습니다. 청록 격자/큐브는 공식 PR의 의도된 표현 변화이며, 해당 화면을 오염 증거로 사용하지 않겠습니다.

## 현재 결론

가장 가까운 진단은 다음 조합입니다.

> 오래된 OpenGL display-list 캡처·삭제·재생 취약점이 Zink 자원 수명/재사용 경로에서 점진적으로 드러나는 현상

직접 근거는 Radar가 아니라 AdvPlayersList입니다.

- 경기 0:32 → 1:24 → 2:57 동안 마젠타·사이온 블록이 점진적으로 증가합니다.
- 정적인 프레임과 일반 텍스트는 정상인데, 약 0.15초마다 삭제·재생성되는 동적 자원 표시 `MainList3` 영역부터 오염됩니다.
- 이 경로는 `gl.CreateList`/`gl.DeleteList`/`gl.CallList`와 텍스처·즉시 모드 쿼드를 결합합니다.
- 같은 구조는 Run54에도 있었으므로, 최근 새로 생긴 결함보다는 오래된 저빈도 취약점이 최근 더 쉽게 발현된 것으로 보입니다.
- PIP 오류는 첫 일반 UI 오염보다 약 8~10분 뒤에 발생했습니다. 따라서 이 실행에서 PIP는 최초 소유자가 아닙니다.
- 약 4분 23초 동안 RSS가 약 346MB 증가한 것은 자원 churn/retention과 일치하지만, GPU aliasing을 단독으로 증명하지는 않습니다.

## 발생 연표

| 세대 | 판정 |
|---|---|
| 2026-06-06 | Unit Stats display-list/R2T 손상과 Settings/Quit의 보라·초록 화면 복사 문제가 기록됨. 이번 블록과 동일하다고 단정할 수는 없지만 같은 계열의 선행 징후입니다. |
| Run54 | 보존된 저빈도 기준점. 직접적인 심각 블록 기록은 없지만 “완전 정상”으로 검증된 세대는 아닙니다. |
| Run56–57 | 플레이 가능한 보존 기준과 NoGS 정책 확립. 장시간/PIP 검증은 미완료였습니다. |
| Run58 | Mesa/Zink/MoltenVK 스택 갱신. 현재 스택도 Run58과 동일합니다. 자원 재사용·동기화 압력이 달라졌을 가능성은 있지만 직접 원인 증거는 없습니다. |
| Run63 | 실제 4x EGL MSAA 도입. |
| Run64 | Supersampling 전환과 글리프 스케일링 도입. 런타임 수용 검증이 끝나지 않아 “마지막 정상 세대”로 부를 수 없습니다. |
| Run65 | fullscreen/safe viewport 전환. 2026-08-27에 최초로 심각하고 점진적인 일반 UI 오염이 연속 스크린샷으로 보존됨. |

따라서 방어 가능한 범위는 **Run54/Run56–57의 저빈도 시대 → Run65의 최초 중증 증거**입니다. 특정 한 Run을 최초 원인으로 지목할 증거는 아직 없습니다.

## 좁은 변경 목록

원인 후보로 남길 변화는 네 가지입니다.

1. Run58의 Mesa/Zink/MoltenVK 갱신  
   display-list 내부 버퍼와 텍스처의 지연 해제·재사용 조건이 달라졌을 가능성.

2. AdvPlayersList의 재컴파일 타이밍 변경  
   Run54부터 존재한 `MainList3` 재생성 구조는 동일하지만, 현재 콘텐츠에서는 일부 갱신이 render-only/spare draw frame으로 이동했습니다. 빈도보다 실행 타이밍 변화가 중요합니다.

3. Run63–65의 MSAA·Supersampling·fullscreen 전환  
   실제 drawable 크기 변경 없이도 렌더 패스와 상태 경계를 통과합니다. 원인보다는 기존 취약점을 노출하는 방아쇠에 가깝습니다.

4. Reclaim의 display-list 토폴로지 변경  
   노란 fan/square에는 직접 생산자 설명이 있지만 일반 UI 오염의 공동 소유자로 볼 증거는 없습니다. 부하·재사용 압력 경로로만 남깁니다.

Radar 공식 PR 변경은 이 목록에서 제외합니다.

## 원인군 분류

1. **가장 유력: (2) 자원 수명/재사용 + (5) Zink 측 동기화·aliasing**

   특히 display-list가 보유하거나 재생하는 텍스처/내부 정점 자원의 수명 문제입니다. 단순한 전체 화면 FBO 누수보다는 이 하위 경로가 더 잘 맞습니다.

2. **차순위: (1) 공유 GL 상태 누수 또는 (4) 상태 복구 누락**

   LuaUI는 위젯별 `SAFEDRAW` 격리가 꺼져 있어 위젯 간 상태 공유가 가능합니다. 다만 기록된 R2T 진단에서는 FBO·viewport·sample 상태가 유지됐고, 손상이 특정 동적 목록 영역에 국한되어 주원인 점수는 낮췄습니다.

3. **낮은 순위: (3) 직접적인 shader/VAO/VBO/SSBO 바인딩 누수**

   VAO 래퍼는 사용 후 0으로 해제하며, 확인된 SSBO 슬롯 충돌도 없습니다. 다만 Zink 내부에서 display-list를 VBO로 저장·재생하는 구현 문제는 여전히 1순위 가설 안에 포함됩니다.

## 가장 안전한 분리 실험 순서

아직 실행하지 않은 제안입니다.

1. 새 프로세스마다 동일 장면을 열고 아무 전환도 하지 않는 baseline에서 최초 블록 시각을 기록합니다.
2. 별도의 폐기 가능한 설정으로 AdvPlayersList만 켠 경우와 끈 경우를 비교합니다. 이것은 “위젯이 원인인지”가 아니라 해당 display-list 경로가 오염을 생산·운반하는지 구분합니다.
3. Supersampling, Settings/Quit, PIP를 각각 단독 실행으로 분리합니다. Radar는 1차 행렬에서 제외합니다.
4. 별도 진단 사본이 승인되면 첫 이상 프레임 직전의 텍스처, sampler, program, FBO, scissor, blend/mask, VAO/VBO/SSBO와 display-list 슬롯·실제 GL ID·generation만 관찰 기록합니다. 상태를 강제로 초기화하지 않습니다.
5. 그 다음에만 임시 사본에서 `MainList3` 재컴파일 정지 또는 동일 내용을 display-list 없이 직접 그리는 A/B를 수행합니다.
6. 마지막으로 동일 엔진·콘텐츠를 고정한 채 Run56/57 계열 스택과 Run58 스택을 비교합니다. 스택과 콘텐츠를 동시에 바꾸는 비교는 인과 판정에 사용하지 않습니다.

활성 BAR.app, Run54, 엔진 바이너리, 번역 스택, synced 콘텐츠를 포함해 어떤 파일도 변경하거나 재빌드하지 않았습니다. 기준 문서는 hando프 문서, HQ 상태, GL4 계약을 그대로 적용했습니다.

## 사용자 21

자 현상을 생각해보자. 커맨드 탭이라든가, 해상도 변경이라든가 전체 화면 창모드 변경하지 않고 그냥 쭈우우욱 플레이해도 시간이 지나면서 오염이 생기면 어떤 것의 가능성이 크겠어? 그걸 먼저 생각하자. 진단 프로브를 심는 것도 중요하지만.

## 답변 22

`bar-macos-port` 지침과 GL4 계약을 다시 기준으로 삼겠습니다. 이번에는 전환 이벤트를 모두 빼고, “시간·프레임·재생성 횟수만 누적되어도 발생한다”는 조건이 원인 순위를 어떻게 바꾸는지부터 따져보겠습니다. 파일은 건드리지 않습니다.

## 답변 23

맞습니다. 전환 없이 계속 플레이해도 시간이 지나며 생긴다면 원인 순위가 크게 바뀝니다.

가장 가능성이 큰 것은 **평상시 반복되는 자원 생성·폐기·재사용 횟수가 누적되면서 발생하는 수명 관리 문제**입니다. 즉, 해상도 변경이나 PIP 같은 이벤트가 아니라 “몇천 번 반복된 뒤 한 번씩 실패하는 경로”가 핵심입니다.

AdvPlayersList를 예로 들면 동적 자원 표시 `MainList3`를 약 0.15초마다 삭제하고 다시 만듭니다.

- 1분: 약 400회
- 10분: 약 4,000회
- 30분: 약 12,000회

각 재생성은 대략 다음 경로를 통과합니다.

`Recoil display list → Mesa의 목록 저장/VBO 변환 → Zink 자원 → Vulkan 제출 → MoltenVK/Metal 비동기 실행`

여기서 삭제된 목록의 내부 버퍼나 텍스처 참조가 GPU 사용 완료 전에 재활용되거나, 새 세대가 이전 세대의 backing storage를 덮으면 다음과 같은 현상이 잘 설명됩니다.

- 처음에는 정상이다.
- 시간이 지나면서 낮은 확률의 재사용 충돌이 발생한다.
- 특정 자원 바나 아이콘 크기의 사각형부터 잘못 그려진다.
- 이후 더 많은 슬롯이나 캐시 구역이 오염되면서 블록 수가 점진적으로 늘어난다.
- 서로 다른 위젯이 같은 하위 자원 풀을 사용하면 일반 UI와 월드 효과 모두에서 관찰될 수 있다.

즉, 현재 1순위는 아래 조합입니다.

1. **(2) 텍스처·display-list backing resource의 수명 및 재사용**
2. **(5) Zink 자원 retirement/동기화 또는 aliasing**
3. **display-list 저장·재생에 사용되는 내부 VBO/suballocator 문제**

여기서 OpenGL display-list 의미론과 VBO 변환은 주로 Mesa/Recoil 경계가 소유합니다. MoltenVK는 잘못의 직접 소유자라기보다 비동기 실행 깊이와 재사용 타이밍을 통해 취약점을 드러내는 층일 수 있습니다. 따라서 첫 조사 지점도 MoltenVK 전체가 아니라 **display-list 세대 교체와 Zink의 backing resource retirement 경계**가 맞습니다.

반대로 순위가 내려가는 것들은 다음과 같습니다.

- **전역 FBO/viewport/scissor 누수:** 보통 발생 즉시 넓고 일관된 화면 손상을 만듭니다. 몇 분 동안 작은 블록이 하나씩 누적되는 모습과는 덜 맞습니다.
- **단순 shader/VAO/SSBO 바인딩 누수:** 해당 draw부터 즉시 반복되는 경우가 일반적입니다. 시간 누적을 설명하려면 결국 버퍼 재사용이나 캐시 수명 조건이 추가로 필요합니다.
- **일회성 GL 상태 누수:** 가능성은 남지만, 상태가 다음 프레임에 복구된다면 오염이 누적되기 어렵습니다. 다만 잘못된 상태가 display list나 R2T 캐시에 기록된다면 2차 촉발자는 될 수 있습니다.
- **fullscreen/해상도/presentation 경로:** 전환 없이도 재현된다면 필요조건이 아닙니다.

핵심적인 논리 하나가 더 있습니다. 화면이 매 프레임 새로 그려지는데 블록이 점점 쌓인다면, 단순히 “그 프레임의 상태가 잠깐 잘못된 것”보다는 다음 중 하나가 계속 잘못된 상태를 저장하고 있다는 뜻입니다.

- 텍스처 또는 atlas 내용
- display-list 내부 정점/색/텍스처 참조
- 장기 생존하는 R2T 캐시
- Zink의 재사용되는 buffer/image allocation

따라서 지금 단계의 가장 정확한 작업 가설은 다음과 같습니다.

> 오래된 display-list 반복 재생성 경로에서 GPU가 아직 참조하는 내부 자원과 새 세대 자원이 드물게 충돌하고, 해당 오류가 텍스처·버퍼·캐시에 저장되면서 오염이 점진적으로 확대된다.

이 가설을 먼저 세우고 나면 진단도 “상태를 무작정 많이 찍기”보다 다음 세 축을 구분하도록 설계해야 합니다.

- 경과 시간보다 **display-list 재생성 횟수**에 비례하는가
- 경과 시간보다 **렌더 프레임 수/GPU 제출량**에 비례하는가
- 유닛·플레이어·Reclaim 표시처럼 **동적 객체 수와 자원 압력**에 비례하는가

예를 들어 게임 시뮬레이션을 멈춰도 화면 렌더링만 계속할 때 오염이 진행되면 렌더 반복 경로이고, FPS를 크게 바꿨을 때 같은 프레임 수에서 발생하면 per-frame 자원 경로입니다. 반대로 약 0.15초짜리 UI 재생성 횟수와 맞으면 AdvPlayersList와 같은 세대 교체 경로가 더 강해집니다.

그러므로 Radar나 창 전환부터 볼 필요는 없습니다. **아무 조작 없는 장시간 baseline에서 display-list 세대 수, 내부 backing resource 재사용, GPU 완료 이전 retirement 여부**를 먼저 중심축으로 잡는 것이 맞습니다.

## 사용자 24

코드를 전체 살펴보면서 그런 부분을 찾아낼 순 없나?

## 답변 25

가능합니다. `bar-macos-port` 계약을 적용해, “전체”를 저장소 전체의 무차별 검색이 아니라 활성 실행 경로 전체—Recoil Lua GL 래퍼, display-list 구현, Mesa/Zink 자원 수명, 활성 LuaUI와 정확한 현재 콘텐츠—로 한정해 정적 감사를 하겠습니다. Radar의 정상 PR 표현과 과거 PIP 사본은 제외하고, 변경 없이 생성·삭제·재사용·비동기 완료 경계를 추적하겠습니다.

## 답변 26

우선 코드 감사의 기준선을 잠갔습니다. 이제 활성 콘텐츠 한 세대만 대상으로 고빈도 `CreateList/DeleteList`, texture/FBO 생성·삭제, buffer binding을 열거하고, 그 호출이 Recoil→Mesa/Zink에서 실제로 언제 해제되는지 연결해 보겠습니다. 단순히 API 이름이 있다는 이유로 결함으로 지목하지 않고 “반복 빈도 × 수명 보장 부재”가 함께 있는 곳만 후보로 남기겠습니다.

## 답변 27

활성 콘텐츠 Git 저장소에는 일부 객체가 빠져 있어 전수 `git grep`가 중간에 끊겼습니다. 이를 고치거나 fetch하지 않겠습니다. 대신 BAR가 실제 실행에 쓰는 정확한 SDP와 content-addressed pool을 읽기 전용으로 파싱하면, 현재 세대의 모든 LuaUI 파일을 과거 사본과 섞지 않고 감사할 수 있습니다.

## 답변 28

전수 목록에서 두 계층이 특히 중요해졌습니다. 첫째는 많은 활성 위젯이 display list를 반복 교체한다는 점, 둘째는 그 목록이 생성 텍스처의 실제 GL 이름을 기록한 뒤 텍스처가 별도로 삭제될 수 있다는 점입니다. 이제 슬롯 재사용이 세대 번호 없이 이뤄지는지, Mesa가 목록 삭제 시 내부 VBO/texture 참조를 어떻게 반환하는지 코드로 확인하겠습니다.

## 답변 29

코드에서 처음으로 구체적인 경계 후보가 보입니다. Mesa display-list는 1MiB 공유 VBO에 목록들을 연속 저장하고, Zink의 `draw_vertex_state` 빠른 경로는 버퍼 사용 표시는 하지만 해당 draw에서 명시적인 batch 자원 참조를 추가하지 않습니다. 목록이 자주 삭제되고 공유 VBO가 rollover될 때 GPU 완료 전 재사용 가능성이 생기는지, 로컬의 잠긴 upstream 기준에도 같은 코드가 남아 있는지 확인하겠습니다. 아직 결함 확정은 아닙니다.

## 답변 30

일반 플레이만으로 지속되는 경로가 하나 더 확인됐습니다. 활성 Top Bar는 자원 값의 픽셀 폭이 바뀔 때 display list를 최대 20Hz로 삭제·재생성하고, 생성 R2T 텍스처의 GL ID를 목록 안에 굽습니다. 이제 이 동작이 Run54에도 같았는지 정확한 두 SDP만 비교해, “오래된 취약점”과 “최근 추가된 압력”을 분리하겠습니다.

## 답변 31

가능합니다. 지금 활성 콘텐츠와 Recoil→Mesa/Zink 경로를 함께 훑어보니, Radar나 창 전환 없이도 시간만 지나면 누적될 수 있는 꽤 구체적인 공통 수명 경계가 잡혔습니다. 지금은 그 후보가 실제로 GPU 작업 완료 전 자원 참조를 놓칠 수 있는지, 그리고 Run54 이후 UI 쪽 생성 빈도가 얼마나 늘었는지만 읽기 전용으로 교차검증하고 있습니다.

## 답변 32

첫 교차검증은 후보를 약화시키지 않았습니다. 일반 자원 경로는 “배치가 끝날 때까지 자원을 붙잡는 참조”를 명시적으로 추가하는데, 디스플레이 리스트가 타는 Zink의 고속 vertex-state 경로는 사용 흔적만 남기고 그 참조 추가가 보이지 않습니다. 다만 자원 파괴 쪽에서 마지막 순간에 대기·지연시키는 보완 장치가 있는지까지 확인해야 결론을 올릴 수 있습니다.

## 사용자 33

run54나 run53도 빈도의 문제지 오염은 있던 걸로 난 기억해

## 답변 34

맞습니다. 그 기억을 기준으로 연표 표현을 바로잡겠습니다. Run53/54는 “정상·무오염 기준”이 아니라 **이미 같은 계열이 드물게 존재하던 저빈도 기준**, Run65는 **최초 발생이 아니라 빈도·가시성이 크게 악화된 세대**로 봐야 합니다. 오히려 이 점은 새 Radar 기능의 단독 결함보다, 오래된 공통 수명 취약점에 최근의 디스플레이 리스트 생성량·GPU 대기열 압력이 더해졌다는 가설과 잘 맞습니다.

## 사용자 35

radar 타령은 앞으로 그만하는걸로. 그 radar는 현재 공식 github에서 의도한 바라며?

## 답변 36

네. 앞으로 Radar를 이 오염의 원인·증폭기로 거론하지 않겠습니다. 현재 보이는 Radar Preview의 격자/여러 내용 혼합은 공식 구현이 의도한 표시로 취급하고, 오염 진단과 분리하겠습니다. 이 판단을 공식 GitHub 변경 내역과 한 번만 대조해 확정해 두겠습니다.

## 답변 37

확인했습니다. 공식 `master`가 위젯 설명 자체를 **“Engine-accurate radar coverage preview, drawn as an animated grid of cubes”**로 두고 있습니다. 즉 그 큐브/격자 표현은 현재 공식 의도입니다. 과거 병합 PR도 실제 레이더 결과에 더 가깝게 보이도록 갱신한 변경이라고 명시합니다. 따라서 Radar는 이 조사에서 완전히 제외하고, 우연히 같은 공통 렌더 경로를 이용하는 정상 기능 이상으로는 해석하지 않겠습니다. 공식 현재 소스, 공식 병합 PR #3933

## 답변 38

Run53/54 저빈도 기준과 Run65 사이의 활성 공식 콘텐츠 이력도 이제 정확히 좁혀졌습니다. 특히 7월 25일 Top Bar의 “더 빠른 업데이트 보장” 변경과 여러 UI 최적화가 있어, 오래된 하부 취약점은 그대로인데 디스플레이 리스트 교체 속도만 높아졌을 가능성을 우선 확인하겠습니다. 이는 “Run65에서 새 버그가 생김”이 아니라 “기존 오염의 발현 임계값이 낮아짐”이라는 구분입니다.

## 답변 39

현재까지는 두 축이 맞물립니다. Run53/54부터 있던 Mesa/Zink 고속 디스플레이-list 경로는 그대로이고, 8월 23일 공식 Top Bar 최적화는 한 개의 에너지-glow 리스트를 네 개의 독립 리스트로 나누고 매 프레임 호출하도록 바꿨습니다. 이것은 근본 원인이라고 단정할 변경은 아니지만, Run65 직전의 가장 좁은 “발현 압력 변화” 후보입니다. 이제 같은 Zink 코드가 공식 Mesa 쪽에서 이미 수정·보고된 적이 있는지 확인해 보겠습니다.

## 답변 40

맞습니다. 현재 공식 BAR GitHub의 Radar Preview 큐브/격자 표현은 의도된 구현입니다. 공식 소스와 PR #3933에서 확인됩니다.

앞으로 Radar를 색 블록 오염의 원인이나 증폭 경로로 거론하지 않겠습니다. 현재 진단은 장시간 누적되는 디스플레이 리스트/VBO 수명·재사용과 Zink의 GPU 작업 수명 추적 경계에 집중하겠습니다.

## 사용자 41

아예 게임 플레이하면서 문제가 생길 때마다 종료하지 않고 너와 이야기하는게 나을지도?

## 답변 42

네, 그 편이 훨씬 좋습니다. 종료하면 GL 컨텍스트·VBO/텍스처 캐시·진행 중인 GPU 배치 상태가 모두 사라지므로, 오염이 살아 있는 세션이 가장 가치 있는 증거입니다.

발생하면 이렇게 해주세요.

- 포커스를 바꾸기 전에 첫 화면을 캡처
- 게임 시간과 최초 발생 위치 기록
- 종료·Settings·해상도·전체화면·Supersampling 변경은 하지 않기
- 30초·2분 뒤 화면도 추가 캡처해 확산 여부 확인
- 대화하려고 Command-Tab 했다면, 최초 캡처 이후였다는 점만 알려주기

예를 들어 `오염 발생—게임 42:18, 우하단 자원 표시에서 최초, 전환 없음`이라고 보내주시면 됩니다. 저는 그 세션을 유지한 채 로그·실행 환경·프로세스 상태만 비파괴적으로 살펴보겠습니다. 다만 프로브가 없는 현재 상태에서는 GPU 내부 이력을 직접 되감아 볼 수 없으므로, 최초 프레임과 시간 경과별 화면이 특히 중요합니다.

## 원문에 인용된 공식 기술 참조

- 메시지 37 · [pull 3933](https://github.com/beyond-all-reason/Beyond-All-Reason/pull/3933)
- 메시지 40 · [pull 3933](https://github.com/beyond-all-reason/Beyond-All-Reason/pull/3933)
