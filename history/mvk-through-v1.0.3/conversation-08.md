# BAR macOS 개발 대화 08

## 사용자 1

Use the bar-macos-port skill.

Read and use this prompt as the starting instruction:
- reports/thread-06-graphics-feature-restore-prompt.md

Also read every source-of-truth file listed inside that prompt before doing any work.

Start Thread 06 now.
진행 하되 한 번에 하나씩 진행하고, 내가 직접 들어가서 확인할게, 그리고 내가 보고 나와서 너에게 로그 확인하라고 할게. 동시에 작업하지말자. 또, 작은 거부터 진행해야 되고, 독립적인 거부터 진행해야 되고, 순서가 굉장히 중요해. 그래서 일을 시작하기 전에 전체 형태를 좀 만들어두면 좋겠어. 어떤 걸 무엇으로 바꿀건지 등에 대한 전략. 그게 왜 macOS 포팅 (그리고 현재 스택에서 유리한지도 당위성이 있어야 해)

## 답변 2

Thread 06 시작할게요. 먼저 BAR macOS port 스킬 지침과 지정된 프롬프트, 그 안의 source-of-truth 파일들을 읽어서 작업 순서와 변경 전략부터 세우겠습니다.

## 답변 3

스킬 지침상 Thread 06은 그래픽 기능을 “feature family 하나씩” 복원하는 흐름입니다. 이제 지정된 프롬프트에서 이번 스레드의 정확한 범위와 필수 기준 문서를 뽑겠습니다.

## 답변 4

프롬프트가 요구한 source-of-truth 파일 6개를 모두 확인하겠습니다. 특히 이전 Thread 04/05의 accepted baseline과 GL4/NoGS handoff를 먼저 붙잡아야, 작은 독립 작업부터 안전하게 고를 수 있어요.

## 답변 5

파일 크기는 모두 읽을 수 있는 범위입니다. 지금은 편집 없이 문서 맥락만 흡수하고, 그 다음 실제 파일/런타임 상태를 확인해서 “첫 번째로 손댈 가장 작은 family”를 고르겠습니다.

## 답변 6

필수 문서에서 핵심은 꽤 명확합니다: 지금은 GL4 전체를 끄는 문제가 아니라, geometry shader가 없는 GL4 환경에서 빨간 family를 하나씩 NoGS 또는 fail-closed로 바꾸는 문제입니다. 스킬의 그래픽 정책 레퍼런스도 짧게 확인해서 전략을 그 정책에 맞추겠습니다.

## 답변 7

이제부터는 사용자가 요청한 대로 한 번에 하나씩 진행하겠습니다. 다음 단계는 코드 수정이 아니라 현재 워크트리와 실제 적용 대상이 `bar-lobby`, bundled content, sparse content 중 어디인지 확인하는 작은 진단입니다.

## 답변 8

워크스페이스 루트 자체는 coordination 폴더이고 git repo는 아니네요. 실제 변경 후보가 되는 하위 checkout들을 하나씩 확인하겠습니다.

## 답변 9

현재 git로 추적되는 로컬 checkout은 `sources/bar-lobby` 하나입니다. Thread 06의 그래픽 Lua 변경은 실제로 앱에 들어가는 BAR content 쪽일 가능성이 커서, 먼저 source/content staging 위치를 확인하겠습니다.

## 답변 10

얕은 검색에는 Lua content 파일이 안 잡혔습니다. 번들/캐시 안쪽에 있을 수 있으니 파일 목록 기반으로 정확히 찾겠습니다.

## 답변 11

그래픽 소스 앵커는 Thread 05 sparse content에만 보입니다. 실제 `BAR.app`가 쓰는 game package에 이 변경을 어떻게 반영할지까지 설계에 넣어야 하므로, mutable assets 안의 게임 패키지 형태를 확인하겠습니다.

## 답변 12

앱 경로는 mutable assets의 rapid repo를 통해 BAR content를 읽는 구조입니다. source patch를 만들 때는 sparse source에서 바꾸고, 테스트용으로는 rapid/content overlay 또는 rebuilt package가 필요한지 확인해야 합니다.

## 답변 13

전략상 첫 수정 후보는 shared helper인 `DrawPrimitiveAtUnit.lua`를 무작정 갈아엎는 것이 아니라, 작은 consumer 하나가 요구하는 시각 계약을 기준으로 NoGS 경로를 최소 추가하는 쪽입니다. 그래서 먼저 helper와 두 후보 widget이 실제 어떤 draw API를 기대하는지 읽겠습니다.

## 답변 14

helper는 전역 rewrite가 아니라 `InitDrawPrimitiveAtUnit` 내부에서 geometry shader source를 항상 넘기는 구조가 핵심입니다. 이제 실제 geometry shader가 어떤 primitive expansion을 하는지 확인해야 NoGS 대체가 family-specific인지 공용 fallback인지 판단할 수 있습니다.

## 답변 15

geometry shader는 point instance 하나를 삼각형/쿼드/원/코너 사각형으로 확장합니다. macOS 경로에서는 이 확장을 GS가 아니라 vertex/instance 단계에서 해야 하며, 첫 family는 원형 halo/rank icon처럼 작은 overlay가 적합합니다.

## 답변 16

`Resurrection Halos`가 더 작고 설정도 단순합니다: textured quad, `MAXVERTICES=4`, `DrawWorld`, resurrected unit만 대상입니다. 첫 작업으로는 이것이 Rank Icons보다 독립성이 높습니다. shader pair도 확인해서 NoGS vertex-only 확장 가능성을 보겠습니다.

## 답변 17

현재 fragment shader는 `DataGS` 입력을 요구하므로 NoGS 경로는 새 vertex output 이름을 fragment와 맞추거나 별도 NoGS fragment를 둘 수 있습니다. 기존 경로를 건드리지 않기 위해 별도 NoGS shader 파일/Init 경로가 더 안전해 보입니다.

## 답변 18

로컬 sparse에는 아직 NoGS DPAU 구현이 없습니다. 새 경로를 넣는다면 기존 `gssrcpath` 경로는 그대로 두고, geometry shader 미지원 때만 별도 shader/VBO topology를 쓰게 해야 green GL4 sentinel을 건드리지 않습니다.

## 답변 19

여기까지 읽은 기준으로 전체 전략을 먼저 고정하겠습니다. 아직 파일 수정은 하지 않았고, 다음에 시작할 첫 작업은 `Resurrection Halos GL4` 하나만 대상으로 잡는 게 가장 작고 독립적입니다.

## 답변 20

전략에 들어가기 전에 한 가지 현실적인 연결고리를 확인하겠습니다: sparse source를 고쳐도 `BAR.app`가 그 파일을 바로 읽지 않으면 사용자가 확인할 수 없습니다. 그래서 첫 변경이 앱 경로에 반영되는 방식부터 하나만 더 확인합니다.

## 답변 21

`sparse`는 git checkout이고 현재 dirty하지 않습니다. 즉 Thread 06의 source patch는 여기에서 아주 작게 만들 수 있고, app-path 확인용 반영 방법은 별도로 문서화/적용해야 합니다.

## 답변 22

현재 sparse content는 `Release 2026.06.02-1` 스냅샷입니다. 앱의 rapid package와 맞추는지는 테스트 전 확인이 필요하지만, 첫 단계 설계에는 “source patch”와 “테스트 반영”을 분리해서 둘 수 있습니다.

## 답변 23

rapid repo에는 많은 `byar:git:*` 버전이 있고 lobby 기본은 `byar:test` 계열입니다. 사용자가 확인할 앱 경로에서 어떤 content 버전이 실제 선택됐는지 로그에서 잡아야 첫 patch 검증이 깔끔합니다.

## 답변 24

좋은 소식은 최신 infolog의 실제 game이 `Beyond All Reason test-30272-2eb8b22`이고 sparse checkout commit도 `2eb8b22...`라 서로 맞습니다. 즉 source-level diff와 app-path 로그를 같은 content revision으로 비교할 수 있습니다.

## 답변 25

NoGS 구현 방향은 “point 한 개를 GS가 quad로 확장”에서 “vertex shader가 `gl_VertexID`/instancing으로 quad 네 꼭짓점을 직접 산출”로 바꾸는 것입니다. 다만 이건 `InstanceVBOTable`의 draw 방식과 맞아야 해서, 첫 수정 전에 그 helper의 draw 패턴만 확인해야 합니다.

## 답변 26

`VAO:DrawArrays`에는 인스턴스 카운트 형태가 이미 쓰이고 있습니다. DPAU NoGS는 기존 `POINTS` draw를 유지하려 하기보다, helper가 NoGS draw 함수를 제공하고 opt-in widget이 그 함수를 호출하는 구조가 안전합니다.

## 답변 27

핵심 설계가 잡혔습니다: `InstanceVBOTable.makeRectVBO` + `makeVAOandAttach(vertexVBO, instanceVBO)` 조합을 쓰면, 기존 instance 데이터는 유지하고 quad vertex buffer만 추가할 수 있습니다. 이게 macOS에 유리한 이유는 GS 없이도 Zink/MoltenVK가 이미 잘 처리하는 vertex/fragment/instanced draw 경로에 올라타기 때문입니다.

## 답변 28

참고 PR #7813도 확인했습니다. 거기 역시 같은 방향입니다: 기존 GS 파일은 유지하고, macOS/NoGS에서만 `DrawPrimitiveAtUnitNoGS` include와 NoGS shader로 opt-in합니다. 이건 source-of-truth가 아니라 참고자료이므로, 그대로 가져오는 대신 첫 family에 필요한 최소 구조만 비교하겠습니다.

## 답변 29

PR branch는 별도 ref로만 가져왔고 현재 워크트리는 건드리지 않았습니다. 이제 첫 후보와 공용 NoGS helper의 형태만 읽겠습니다.

## 답변 30

참고 구현은 static vertex VBO 없이 `AttachInstanceBuffer`와 `gl_VertexID`만으로 strip을 triangle-list로 펼칩니다. 이 방식이 더 작고, 기존 widget의 push/pop 데이터 구조를 그대로 보존하므로 첫 변경에도 적합합니다.

## 답변 31

전체 전략은 이렇게 잡겠습니다.

1. 먼저 NoGS diagnostic profile은 “테스트 환경 정리”로만 둡니다. green GL4는 유지하고, `Unit Stencil GL4`, `Decals GL4`, `SSAO`, PIP, 큰 DPAU consumer는 로그 폭풍을 막기 위해 fail-closed/비활성 후보로 분류합니다.
2. 첫 실제 복원은 `Resurrection Halos GL4` 하나만 합니다. 변경은 `DrawPrimitiveAtUnitNoGS` helper + NoGS shader 2개 + 해당 widget의 opt-in으로 제한합니다.
3. 성공 기준은 앱 경로 로그에서 `ResurrectionHalosShader GL4`가 GS 오류 없이 compile/load되고, 기존 red-list의 다른 실패가 새 실패로 번지지 않는 것입니다.
4. 그 다음에 같은 DPAU NoGS helper를 `Rank Icons`, unit energy/wait/fire/repeat/group icons 순서로 넓힙니다. selection/healthbars/PIP/stencil/decals는 나중입니다.
5. macOS에 유리한 이유는 지금 스택이 `GL4=1`이지만 `geometry shaders unsupported=1`이라, Zink/MoltenVK가 이미 성공 중인 vertex/fragment/instanced draw 경로로 옮기는 게 가장 작은 포팅 적응이기 때문입니다. Linux/Windows GS 경로는 그대로 남겨 BAR semantics를 보존합니다.

## 답변 32

이제 첫 family 구현 전 마지막 설계 확인입니다: 변경한 Lua content를 사용자가 `BAR.app`에서 볼 수 있게 넣는 방법을 찾아야 합니다. 이건 코드 변경과 별개지만, 첫 확인을 가능하게 만드는 필수 연결입니다.

## 답변 33

BAR content README가 로컬 Lua 개발 경로를 명시합니다: write-dir 쪽 `data/devmode.txt`와 `data/games/*.sdd`를 쓰고, 게임 UI에서 `Beyond All Reason Dev`를 선택하는 방식입니다. 앱 경로에서도 write-dir가 `〈로컬 파일〉`라 이 방법이 가장 덜 침습적입니다.

## 답변 34

한 가지 주의점: `BAR.sdd` dev mode를 쓰려면 sparse checkout이 실제 게임 실행에 필요한 Lua/content를 충분히 갖고 있어야 합니다. 먼저 이 checkout이 단순 파일 샘플이 아니라 실행 가능한 content tree인지 확인하겠습니다.

## 답변 35

이 sparse checkout은 LuaUI 중심이고 `units/gamedata/weapons`가 없어 그대로 `BAR.sdd` dev game으로는 쓸 수 없습니다. 따라서 첫 확인은 “전체 content dev checkout 확장”을 먼저 하거나, patch를 rapid package에 반영하는 별도 임시 방법이 필요합니다. 여기서 급하게 건드리면 순서가 꼬입니다.

## 답변 36

더 나은 테스트 방식은 full checkout이 아니라 작은 local mutator overlay입니다: `data/games/<name>.sdd` 안에 `modinfo.lua`가 base game `Beyond All Reason test-30272-2eb8b22`에 depend하고, 변경한 Lua 파일만 포함하게 하는 방식입니다. 이렇게 하면 feature 한 개만 격리해서 앱 경로에서 검증할 수 있습니다.

## 답변 37

overlay 방식이 실제 엔진에 보이는지만 확인하기 위해, 먼저 현재 로컬 game 목록을 직접 진단으로 읽을 수 있는지 확인하겠습니다. 아직 앱 실행이나 파일 수정은 하지 않습니다.

## 답변 38

직접 `spring --list-games`는 런타임 acceptance가 아니라 VFS 진단으로만 쓰겠습니다. 목적은 local overlay가 나중에 앱에서 선택 가능한 game archive가 될 수 있는지 확인하는 것입니다.

## 답변 39

이 엔진 후보에는 `--list-games` 플래그가 없네요. 진단만 더 좁혀서 지원하는 목록 플래그를 확인하겠습니다.

## 답변 40

첫 후보 설계까지는 완료했습니다. 파일 수정은 아직 시작하지 않았고, sparse content가 full dev game으로 바로 실행되지 않는다는 점 때문에 “테스트 반영 방식”을 전략에 포함해서 멈추겠습니다.

## 답변 41

bar-macos-port 스킬 적용했고, 지정 프롬프트와 그 안의 source-of-truth 파일은 모두 읽었습니다. 아직 파일은 수정하지 않았습니다.

Thread 06 전략은 이렇게 가겠습니다.

1. **먼저 작은 독립 family**
   첫 복원 대상은 `Resurrection Halos GL4`로 잡겠습니다. `Rank Icons`보다 시각 범위가 좁고, `DrawPrimitiveAtUnit`의 textured quad 한 종류만 확인하면 됩니다.

2. **무엇을 무엇으로 바꿀지**
   기존: `DrawPrimitiveAtUnit.lua`가 point instance를 geometry shader로 quad/circle/etc로 확장  
   변경: `DrawPrimitiveAtUnitNoGS.lua` + `DrawPrimitiveAtUnitNoGS.vert/frag.glsl`를 추가하고, `Resurrection Halos GL4`만 macOS에서 NoGS helper를 opt-in  
   Linux/Windows 기존 GS 경로는 그대로 둡니다.

3. **왜 macOS/현재 스택에 유리한지**
   현재 로그 기준 `GL4 support: 1`, `geometry shaders unsupported: 1`입니다. 즉 GL4 자체는 살릴 수 있고, 실패 원인은 GS stage입니다. NoGS는 이미 green으로 검증된 vertex/fragment/instanced draw 경로를 쓰므로 Zink/MoltenVK 현재 스택에 가장 작은 포팅 적응입니다.

4. **순서**
   `Resurrection Halos GL4` → `Rank Icons GL4` → unit energy/wait/fire/repeat/group icons → ground AO plates → selected/ally selected/healthbars → map edge/decals → unit stencil fail-closed → SSAO 별도.

5. **테스트 반영 방식**
   지금 `artifacts/thread-05/Beyond-All-Reason-sparse`는 `luaui/luarules/language`만 있는 sparse checkout이라 그대로 `BAR.sdd` dev game으로 실행할 수 없습니다. 그래서 첫 변경 후 검증은 rapid pool을 건드리지 않고, base game `Beyond All Reason test-30272-2eb8b22`에 depend하는 작은 local overlay `.sdd`를 쓰는 방향이 가장 안전해 보입니다.

참고로 GitHub의 reference-only PR #7813도 같은 방향입니다. 다만 wholesale import는 하지 않고, 첫 family에 필요한 최소 구조만 적용하겠습니다.

## 사용자 42

테스트 반영은 네가 수정해두고, 어딜 보면 됩니다 하면 내가 들어가서 볼게. 근데 그 전에 가장 커다란 프레임 저하를 만들어내는 거 그 친구는 누구야? 그 친구를 수정해야 하려나..

## 답변 43

프레임 저하 “주범”부터 다시 확인해볼게요. 지금 질문은 구현보다 우선순위 결정이라, 최신 infolog에서 에러 폭풍의 크기만 짧게 세겠습니다.

## 답변 44

확인해보니 규모가 확실히 갈립니다. `Unit Stencil GL4` 관련 로그가 1055줄이고, DPAU family는 38줄, Decals 6줄, SSAO 4줄이라 프레임/로그 폭풍의 1순위는 Unit Stencil입니다.

## 답변 45

제일 큰 프레임 저하 주범은 **`Unit Stencil GL4`** 입니다.

최신 `infolog.txt` 기준 관련 로그가:

- `Unit Stencil GL4` / `instancevbotable`: **1055줄**
- DPAU 계열 전체: 38줄
- Decals: 6줄
- SSAO: 4줄

그래서 “가장 큰 프레임 저하를 먼저 줄이자”가 목표라면, 첫 수정 대상을 바꾸는 게 맞습니다. 다만 여기서 할 일은 **Unit Stencil을 바로 NoGS로 완전 복원**하는 게 아니라, 먼저 **fail-closed**로 만드는 겁니다.

즉:

`geometry shader 없음 감지`  
→ `Unit Stencil GL4`가 shader/VBO 초기화를 계속 밀어붙이지 않음  
→ `instancevbotable.lua` 에러와 “Removed widget” 반복 폭풍을 멈춤  
→ 사용자가 BAR.app에서 프레임/로그 안정화 확인

이게 작고 독립적인 첫 작업으로 더 좋습니다. 그 다음에 `Resurrection Halos GL4` 같은 작은 NoGS 복원으로 넘어가면 순서가 깔끔합니다.

## 원문에 인용된 공식 기술 참조

- 메시지 41 · [pull 7813](https://github.com/beyond-all-reason/Beyond-All-Reason/pull/7813)
