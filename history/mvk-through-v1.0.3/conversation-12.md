# BAR macOS 개발 대화 12

## 사용자 1

read reports/thread-06d-graphics-polishing-handoff.md
이제 이걸 읽고 어디서부터 할지 범위를 정하자

## 답변 2

`bar-macos-port` 스킬을 적용해서 볼게요. 먼저 핸드오프 문서와 해당 포트 작업 지침을 같이 읽고, 바로 착수 가능한 범위를 현실적으로 잘라보겠습니다.

## 답변 3

핸드오프의 핵심은 “06B/06C에서 받아들인 우회와 수정은 다시 열지 말고, 06D는 기능군 하나씩 복원”이네요. 이제 소스 오브 트루스 3개를 더 읽어서 지금 첫 절단면을 잡겠습니다.

## 답변 4

읽어보니 시작점은 “새 기능 복원”이라기보다 아주 얇은 상태 스냅샷 후, CUS GL4/Advanced Model Shading 쪽으로 들어가는 게 맞습니다. 그 전에 후보 lane이 `ctrlpanel.txt`를 잃을 위험과 현재 사용자 데이터 진단 상태만 확인해 범위를 더 단단히 자를게요.

## 답변 5

현재 스냅샷에서 중요한 건 두 가지예요: `BAR.app` 안의 `ctrlpanel.txt`는 그대로 있고, 후보 engine lane에는 `LuaUI` 폴더 자체가 없어 다음 sync/rebuild 때 회귀할 수 있습니다. 그리고 red/green/yellow Simple Team Colors 진단은 살아 있으니, 그래픽 첫 조사 범위는 그대로 CUS GL4 feature/tree 쪽으로 좁혀도 됩니다.

## 답변 6

소스 앵커 경로가 문서의 대소문자와 실제 checkout 구조에서 조금 어긋납니다. 정확한 파일 위치를 찾아서, 우리가 손댈 후보와 “이번에 손대지 말 것”을 분리해둘게요.

## 답변 7

후보 lane에는 `spring`만 있고 `LuaUI/ctrlpanel.txt`는 없다는 게 확정됐습니다. 그건 첫 “보존 작업” 후보이고, CUS 쪽 실제 BAR Lua/GLSL 소스는 현재 reference checkout에 없어서 패키지/캐시 쪽에서 찾아야 합니다.

## 답변 8

공식 reference는 워킹트리가 sparse 상태라 파일이 보이지 않는 것 같습니다. 그래도 locked reference 안의 Git object는 읽기 전용으로 조회할 수 있으니 `git show/ls-tree`로 경로만 확인하고, 구현 대상으로는 쓰지 않겠습니다.

## 답변 9

좋아요, 공식 BAR reference의 Git object에서 필요한 세 파일은 확인됐습니다. 이제 첫 조사 단위가 어느 레이어인지 보려고 `healthMix`, `instancevbotable` line 442, SSAO line 711만 좁게 읽겠습니다.

## 답변 10

공식 reference의 object 조회가 Git LFS/partial clone 동작으로 임시 pack을 만들려다가 `uchg` lock에 막혔습니다. 이 reference는 규칙대로 건드리지 않고, 이미 풀려 있는 sparse artifact와 런타임 패키지 쪽으로만 읽기 범위를 옮기겠습니다.

## 답변 11

`git show`가 잠긴 partial clone을 깨우는 바람에 중단됐고, reference 자체는 그대로 둡니다. 필요한 내용은 이미 존재하는 sparse artifact와 공식 GitHub raw의 같은 pinned commit으로 읽어서 범위 판단만 할게요.

## 답변 12

SSAO line 711은 이미 좁게 보입니다: `glTexture(7, unitStencilTexture)`가 현재 오류 지점입니다. 반대로 CUS 쪽은 로그와 shader 경고가 더 강한 첫 후보라, SSAO는 첫 수술감이 아니라 “다음 기능군”으로 미뤄도 됩니다.

## 사용자 13

다시 한 번 reports/thread-06d-graphics-polishing-handoff.md 를 읽어줘. 우린 이 스레드에서 그래픽 향상에 주목적을 둘거야. 레드팀컬러는 혹시 나무/돌이 빨갛게 물이 드는지 확인하기 위한 도구일 뿐이야.

## 답변 14

다시 읽겠습니다. 이번엔 “06D의 주목적은 그래픽 향상/복원”이라는 관점으로만 잡고, 레드 팀컬러는 분류용 관찰 도구로 낮춰서 보겠습니다.

## 답변 15

다시 읽었고, 맞아요. 제가 앞에서 red team-color 쪽을 너무 “시작점”처럼 잡았습니다. 업데이트된 handoff는 명확히 말하네요:

06D의 주목적은 **graphics polishing + feature-family restoration**입니다.  
레드 팀컬러는 06C의 blue feature/tree 이슈가 우연히 재현될 때 “빨갛게 물드는지/계속 파란지” 기록하는 관찰 도구일 뿐이고, 06D가 그 진단 스레드로 빨려 들어가면 안 됩니다.

제가 잡는 06D 범위는 이렇게가 맞겠습니다.

1. 먼저 accepted baseline 보존: gray panel, pause screen, selectionbox는 다시 열지 않음.
2. 첫 그래픽 복원 대상: **Advanced Model Shading / CUS GL4 uplift**, 단 blue tree diagnostic 자체는 06C로 라우팅.
3. 그 다음 순서: SSAO `gl.Texture()` 오류, Decals GL4 NoGS, PIP/minimap 복원, Unit Stencil GL4, Selected Units/DPAU.
4. 모든 수용 검증은 `BAR.app` 경유. direct `spring`은 진단만.
5. 후보 lane `ctrlpanel.txt` sync 같은 건 rebuild 전 회귀 방지 bookkeeping이지, 06D의 본 작업은 아님.

그래서 시작점은 “레드팀컬러 확인”이 아니라 **CUS GL4/Advanced Model Shading에서 실제로 어떤 그래픽 기능을 올릴지, 어떤 visible contract를 복원할지**를 정하는 쪽이 맞습니다. 레드 색상은 테스트 중 나무/돌 색 오염이 보이면 메모하는 보조 계기판 정도로 두겠습니다.

## 사용자 16

순서는 이렇게 하자. 독립적인 것들부터. 그걸 고친다고 해서 다른 것에 영향 주지 않는 것들부터. 이게 맞아? 아니면 다른 것에 영향을 광범위하게 주는 애를 먼저 고치는게 맞아?

## 답변 17

맞아요. 이 스레드에서는 **독립적인 것부터**가 맞습니다.

이유는 간단해요: 06D는 이미 받아들인 baseline 위에서 그래픽을 올리는 작업이라, 넓은 레이어를 먼저 건드리면 “새로 좋아진 것”과 “기존에 깨진 것”의 원인을 분리하기 어려워집니다. 특히 `gl.Texture`, `gl.TexRect`, generic quad, CUS GL4 공통 경로 같은 애들은 영향 반경이 너무 넓어서 첫 수로 잡기엔 위험합니다.

다만 예외는 있어요. 어떤 넓은 레이어가 **여러 독립 증상의 확실한 공통 원인**이고, 증거가 충분하며, 변경도 작고 검증 가능하면 먼저 고치는 게 맞습니다. 예를 들면 “Recoil Lua API의 인자 파싱이 명백히 Linux BAR contract와 다르고, SSAO/PIP/Unit Stencil이 전부 그 하나 때문에 실패한다” 정도로 좁혀졌을 때요. 지금은 그 정도로 확정된 공통 원인은 아닙니다.

제가 권하는 06D 진행 순서는:

1. **회귀 방지 bookkeeping**
   `ctrlpanel.txt` candidate sync, pause/selectionbox accepted state 보존. 본 작업은 아니고 안전핀.

2. **SSAO**
   `gfx_ssao.lua:711 Incorrect arguments to gl.Texture()`는 독립적이고 증상이 선명합니다. 실패해도 다른 feature family에 영향이 적어요.

3. **Decals GL4**
   geometry-shader failure는 family-specific NoGS로 가면 경계가 비교적 선명합니다.

4. **PIP/minimap restoration**
   gray command-panel frame은 이미 닫고, 실제 PIP/minimap 기능만 분리.

5. **Unit Stencil GL4**

6. **Selected Units / DPAU consumers**

7. **Advanced Model Shading / CUS GL4 uplift**
   이건 가치가 크지만 영향 반경도 큽니다. feature/tree blue/red 관찰은 06C 증거로 기록만 하고, 06D에서는 충분히 작은 복원 단위로 자를 수 있을 때 들어가는 게 좋아 보입니다.

즉, 원칙은 “작고 독립적인 기능군부터 고쳐서 초록 영역을 늘리고, 공통 원인은 증거가 모였을 때만 건드린다”가 맞습니다. 그래픽 포트에서는 이게 제일 덜 미끄러운 길이에요.

## 사용자 18

그래 SSAO부터 하자. 그런데 지금도 SSAO가 어설프게 지원이 되긴 하는 거 같은데 이유가 뭐지?

## 답변 19

`SSAO` 쪽은 먼저 원인만 좁혀볼게요. “조금 되는 것처럼 보이는 이유”는 보통 전체 SSAO가 죽은 게 아니라 특정 서브패스/옵션에서만 터질 때 생기니, BAR의 `gfx_ssao.lua`와 Recoil의 `gl.Texture` 계약을 같이 보겠습니다.

## 답변 20

로그상으로는 SSAO 위젯이 로드되고 프리셋도 읽은 뒤, `DrawWorldPreParticles`의 특정 지점에서 제거됩니다. 즉 “옵션/초기화/일부 준비 단계는 살아 있고, stencil texture 바인딩 경로에서 죽는” 형태로 보입니다.

## 답변 21

핵심 단서가 나왔습니다. BAR Lua는 `gl.Texture(7, unitStencilTexture)`처럼 Lua texture handle을 넘기고 있는데, 현재 Recoil 쪽 `gl.Texture`는 그 위치에 문자열 또는 boolean만 받도록 되어 있어서 에러가 납니다. 그래서 “SSAO 자체”보다 “SSAO의 stencil texture 바인딩 경로”가 먼저 무너지는 그림이에요.

## 답변 22

조금 더 정확히 말하면, `gl.CreateTexture`로 만든 SSAO 자체 텍스처들은 `gl.Texture(0, ssaoTex)` 식으로 통과할 가능성이 큽니다. 실패 지점의 `unitStencilTexture`는 SSAO 내부 생성물이 아니라 Unit Stencil GL4 쪽 API에서 받아온 값이라 타입/계약이 다를 가능성이 큽니다.

## 답변 23

또 하나: `Unit Stencil GL4` 자체도 현재 GS 제한 때문에 먼저 깨지고 있습니다. SSAO는 그 stencil texture를 선택적으로 쓰는 구조라서, 낮은 프리셋/비-stencil 경로는 살아 보일 수 있고, 중/고 프리셋의 stencil 경로에서 확실히 넘어집니다.

## 답변 24

지금 상태를 한 문장으로 줄이면, “SSAO의 기본 화면공간 AO 파이프라인은 꽤 많이 준비돼 있는데, 고품질 프리셋에서 쓰는 Unit Stencil 보조 마스크가 실패해서 위젯 전체가 떨어지는 상태”입니다. 그래서 눈으로는 옵션이 있거나 잠깐 효과가 있는 것처럼 보일 수 있어요.

## 답변 25

맞아요, “어설프게 되는 것처럼 보이는” 이유가 있습니다.

현재 SSAO는 완전히 처음부터 죽는 게 아니라, 꽤 많이 올라옵니다. 로그상 `SSAO preset=3`이고 위젯도 로드됩니다. 코드도 FBO, SSAO texture, blur texture, shader, G-buffer texture 경로를 준비합니다. 즉 core SSAO 파이프라인은 살아 있는 편입니다.

깨지는 지점은 고품질 프리셋의 **Unit Stencil texture** 경로예요. 현재 preset 3은 `USE_STENCIL = 1`이고, `gfx_ssao.lua`가 `glTexture(7, unitStencilTexture)`를 호출합니다. 그런데 현재 Recoil 쪽 `gl.Texture`는 그 인자로 문자열/boolean 중심 계약을 기대해서, 여기서 `Incorrect arguments to gl.Texture()`가 납니다. 그 직후 로그에 `Removed widget: SSAO`가 찍혀요.

또 얽힌 점이 하나 더 있습니다. SSAO가 쓰는 `unitStencilTexture`는 `Unit Stencil GL4` 위젯에서 받아오는데, 그 위젯 자체도 현재 geometry shader 제한으로 compile fail 중입니다. 그래서 SSAO는 “낮은 품질/비-stencil 경로는 가능해 보이지만, 중/고품질에서 쓰는 stencil mask 경로가 무너지며 전체 위젯이 제거되는” 상태입니다.

그래서 첫 SSAO 작업은 이렇게 자르는 게 좋아 보여요:

1. **core SSAO non-stencil 경로 확인**
   `USE_STENCIL=0` 또는 low-style 경로로 `BAR.app`에서 SSAO가 실제로 끝까지 도는지 확인.

2. **그 다음 stencil 경로 복원**
   `gl.Texture`가 Lua texture handle을 받아야 하는지, 아니면 `Unit Stencil GL4` API가 문자열 texture name을 반환해야 하는지 계약을 맞춤.

이 순서가 독립적입니다. 처음부터 Unit Stencil GL4/GS까지 같이 고치면 SSAO와 Unit Stencil 문제가 섞입니다.

## 사용자 26

geometry shader를 다른 방식으로 대체하거나 해야 하는 건 아니고? 항상 고칠 땐, github official의 bar에서 어떤 경로를 과정을 만들었냈는지 보고 우리도 그걸 따라하자

## 답변 27

`bar-macos-port` 기준으로 다시 잡겠습니다. 네, 이건 “macOS라서 새 기능을 발명”이 아니라 official BAR가 만든 렌더링 계약을 먼저 보고, 그 계약을 macOS에서 같은 결과가 나도록 옮기는 쪽이 맞습니다.

## 답변 28

맞아. 여기서는 **geometry shader를 다른 방식으로 대체하는 게 최종 방향**이 맞습니다. 단, “SSAO를 임시로 stencil 없이 돌려보는 것”은 진단이고, high-quality SSAO 복원은 official BAR의 Unit Stencil 경로를 NoGS로 재현해야 해요.

방금 official BAR 기준으로 다시 보니 구조가 이렇습니다.

- Unit Stencil GL4는 작은 1/4 해상도 stencil texture를 만들고, unit은 `1.0`, feature는 `0.5`로 찍습니다.
- official 구현은 `GL.POINTS`를 geometry shader에서 12 vertices, 즉 top face + camera-facing side faces로 확장합니다.
- SSAO는 그 texture를 `WG['unitstencilapi'].GetUnitStencilTexture()`로 받아서 texture slot 7에 바인딩합니다.

그래서 정정하면, `gl.Texture`를 넓게 고치는 게 첫 목표가 아니에요. official BAR의 계약은 “Unit Stencil이 공유 texture를 제공하고 SSAO가 그걸 샘플한다”입니다. 지금 macOS에서 깨지는 핵심은 그 provider인 **Unit Stencil GL4의 geometry shader 경로**이고, SSAO 오류는 그 경로가 무너지면서 따라오는 증상일 가능성이 큽니다.

우리 방식은 이렇게 가야 합니다:

1. official BAR의 Unit Stencil 시각 계약을 그대로 둔다.
2. geometry shader만 macOS-compatible NoGS 방식으로 바꾼다.
3. 가장 가까운 대체는 static 12-vertex proxy mesh + instance VBO입니다. GS가 하던 “점 하나를 박스 proxy 면들로 확장”을 vertex shader/instanced draw로 옮기는 식.
4. SSAO는 그 texture API를 그대로 사용하게 둔다.

즉, “기능을 꺼서 SSAO가 안 죽게 만들기”는 진단까지만. 진짜 수정은 official BAR가 만든 Unit Stencil 과정을 따라가되, GS 확장 단계를 NoGS로 대체하는 쪽이 맞습니다.

## 사용자 29

그래 그리고, 저 작업을 cpu가 하는경우도 있고 gpu가 하는 경우도 있을거야. 어떻게 하는게 좋겠어?

## 답변 30

좋은 기준은 이거예요: **가능하면 GPU가 하게 두자. CPU는 진단용 또는 마지막 fallback.**

Official BAR의 Unit Stencil GS는 원래 GPU 작업입니다. Lua/CPU는 각 unit/feature의 bbox와 ID만 instance VBO에 넣고, geometry shader가 카메라 방향을 보고 작은 proxy 면을 펼칩니다. 이 구조의 의도는 “매 프레임 많은 유닛/피처를 CPU에서 다시 만들지 말고 GPU에서 싸게 확장”이에요.

그래서 macOS NoGS 대체도 이렇게 가는 게 좋아 보입니다.

**권장: GPU instanced proxy mesh**
- 작은 static VBO를 만듭니다. 예: top face + camera-facing side faces를 표현할 corner selector들.
- 기존 instance VBO에는 official BAR처럼 `unitModelMinXYZ`, `unitModelMaxXYZ`, `instData`를 유지합니다.
- vertex shader가 geometry shader가 하던 계산을 합니다:
  - unit/feature center 읽기
  - bbox min/max 읽기
  - camera 방향으로 left/right, front/back face 선택
  - `cameraViewProj`로 투영
- draw는 `GL.TRIANGLES` 또는 indexed triangles로 instanced draw.

이게 가장 좋습니다. official BAR의 데이터 흐름을 거의 그대로 보존하면서, GS 단계만 vertex shader + instancing으로 옮기는 거니까요.

**비권장: CPU pre-expand**
- CPU가 매 유닛/피처마다 12개 혹은 18개 vertex를 만들어 VBO에 올리는 방식.
- 구현은 더 직관적일 수 있지만, 카메라 방향에 따라 보이는 side face가 달라져서 카메라가 움직일 때마다 갱신해야 합니다.
- RTS에서는 visible units/features가 많고 프레임마다 바뀌니, CPU 업로드와 Lua 테이블 churn이 커질 수 있습니다.
- 1/4 해상도 stencil이라 픽셀 비용은 작아도 CPU 비용은 그대로 남습니다.

예외적으로 CPU 방식은 **첫 진단용 prototype**으로는 쓸 수 있습니다. “NoGS로 stencil texture가 생기면 SSAO가 살아나는가?”를 빠르게 확인하는 용도요. 하지만 최종 patch 방향은 GPU instanced가 맞습니다.

정리하면: official BAR의 의도는 GPU-side expansion입니다. 우리는 GS만 못 쓰는 상황이니, CPU로 일을 끌어내리지 말고 **GS가 만들던 proxy geometry를 static mesh + instanced vertex shader로 재현**하는 쪽이 가장 안전하고 성능도 맞습니다.

## 사용자 31

그래 그러자. 그리고 GPU가 할지 CPU가 할지 매 번 official과 체크해보자. 혹시나 CPU가 해라! 라고 명시된 게 있을 수도 있으니깐.

## 답변 32

좋아요. 앞으로 각 기능군마다 먼저 “official BAR가 CPU/GPU 어디에 일을 배치했는지”를 확인하고, macOS 포트는 그 배치를 가능한 유지하는 걸 원칙으로 하겠습니다. Unit Stencil은 official이 GPU-side expansion으로 설계했으니, NoGS도 GPU instanced 방식으로 가는 게 맞습니다.

## 답변 33

먼저 구현 대상은 packaged BAR 파일을 직접 뜯기보다, `artifacts/thread-06d`에 official 파일 기반의 한 파일 override를 만들고 `BAR.app` 경유로 확인하는 게 안전합니다. 성공하면 그때 packaging/provenance 쪽으로 옮기는 식으로 범위를 깨끗하게 유지하겠습니다.

## 답변 34

마침 `thread-05` sparse artifact 안에 official BAR의 `gfx_unit_stencil_gl4.lua`가 이미 있습니다. 이걸 원본 입력으로 복사한 뒤, 변경은 patch로만 넣겠습니다. 이제 local GL4 VBO/VAO 사용 패턴을 확인해서 BAR식에 맞는 instanced NoGS 설계를 코드에 맞추겠습니다.

## 사용자 35

로컬의 다른 경로는 내가 지시하기 전까진 보지 말아줘. 잘못될 수 있어. 위험해.

## 답변 36

맞아. 내가 방금 로컬의 다른 artifact/source 경로까지 본 건 위험한 방향이었어. 앞으로는 네가 명시하기 전까지 **로컬의 다른 경로는 보지 않겠습니다.**

이 스레드에서 기본 원칙을 이렇게 둘게요:

- 근거 확인은 **official GitHub BAR** 기준으로 한다.
- 로컬은 네가 지정한 파일/경로만 본다.
- 구현 전에 “읽을 로컬 경로 / 수정할 로컬 경로 / 왜 필요한지”를 먼저 말하고 진행한다.
- 이미 열린 reports/handoff 범위 외의 local artifact, sparse checkout, old source lane은 내가 임의로 참고하지 않는다.

Unit Stencil/SSAO도 다시 official BAR 경로 기준으로만 설계하겠습니다.

## 사용자 37

철저하게 bar-applesilicon-app 안에서 일을 처리하고, 레퍼런스는 github official이야. 그러고도 문제가 풀리지 않으면 너에게 내가 이야기 할게.

## 답변 38

알겠어. 기준을 고정할게.

- 작업 공간은 `〈로컬 파일〉` 안으로만 제한.
- 레퍼런스는 local old path나 sparse artifact가 아니라 **official GitHub BAR/Recoil**.
- 로컬의 다른 경로, 과거 프로젝트, 임시 artifact는 네가 명시하기 전까지 보지 않음.
- 로컬 파일을 읽거나 수정해야 하면 먼저 “무슨 파일을 왜 볼지/건드릴지” 말하고 진행.
- 그래픽 기능은 official이 CPU/GPU 중 어디에 일을 둔 설계를 먼저 확인하고, 그 설계를 유지하는 방향으로 포팅.

SSAO/Unit Stencil도 이 기준으로 다시 잡겠습니다. 지금까지의 방향은 유지하되, 근거는 official GitHub에서 다시 확인하고 작업은 BAR-AppleSilicon-App 내부에서만 하겠습니다.

## 사용자 39

진행해줘

## 답변 40

진행하겠습니다. 로컬에서 볼/만질 경로는 워크스페이스 안의 새 작업 디렉터리 `artifacts/thread-06d/ssao-unit-stencil-nogs/〈개인·작업 식별자〉`뿐이고, official BAR 원본은 GitHub raw URL로만 확인하겠습니다. 실제 적용은 먼저 비활성 override 파일을 만들고, `〈로컬 파일〉` 같은 외부 활성 경로는 네가 별도로 허락하기 전까지 건드리지 않겠습니다.

## 답변 41

수정 내용은 official `Unit Stencil GL4`의 CPU/GPU 분담을 유지하는 형태입니다: Lua는 기존처럼 unit/feature bbox와 id만 instance VBO에 넣고, GS가 하던 proxy 면 확장은 GPU vertex shader + instanced static mesh로 옮깁니다.

## 답변 42

이제 새 override 파일을 추가합니다. 활성화 파일이 아니라 워크스페이스 안의 후보 파일이라, 바로 게임 동작에는 영향을 주지 않습니다.

## 답변 43

파일은 워크스페이스 안에 생성됐습니다. 다음은 외부 활성 경로를 건드리지 않고, 우선 문법과 명백한 API 오타만 로컬 정적 확인하겠습니다.

## 답변 44

문법은 통과했습니다. 하나는 정적으로 불필요하게 위험한 `GL.BUFFER` 라벨 호출이라, 검증 전에 제거해서 override 자체를 더 단순하게 두겠습니다.

## 답변 45

정적 확인까지는 끝났습니다. 지금 만든 파일은 아직 게임에 활성화되지 않았기 때문에 `BAR.app` 검증은 의미 있게 할 수 없습니다. 활성화하려면 외부 user-data override 경로를 건드려야 해서, 네 명시 승인 없이는 여기서 멈추겠습니다.

## 답변 46

진행했습니다. 워크스페이스 안에만 새 후보를 만들었습니다:

artifacts/thread-06d/ssao-unit-stencil-nogs/LuaUI/Widgets/gfx_unit_stencil_gl4.lua

내용은 official BAR의 Unit Stencil 흐름을 유지하되, geometry shader만 제거한 GPU-instanced NoGS 버전입니다. Lua/CPU는 그대로 unit/feature bbox와 id를 instance VBO에 넣고, GPU vertex shader가 static 18-vertex proxy mesh를 instance별로 확장합니다. `luac -p` 문법 확인도 통과했습니다.

아직 `BAR.app` 런타임에는 활성화하지 않았습니다. 그 다음 검증을 하려면 `〈로컬 파일〉` 쪽 user-data override를 건드려야 해서, 네가 명시적으로 허락하기 전에는 멈추는 게 맞습니다.

## 사용자 47

그래 진행해줘

## 답변 48

좋아요, 활성화까지 진행하겠습니다. 이번에 워크스페이스 밖에서 건드리는 건 딱 하나, `〈로컬 파일〉` symlink 생성뿐입니다. 기존 파일이 있으면 먼저 워크스페이스 안에 백업하고, 없으면 바로 후보 파일로 연결하겠습니다.

## 답변 49

기존 override는 없고, 현재 BAR/spring 프로세스도 없습니다. 이제 symlink를 만들고, 이후 `BAR.app`으로 실행해서 로그에 Unit Stencil/SSAO가 어떻게 변하는지 확인하겠습니다.

## 답변 50

활성화 symlink가 들어갔습니다. 이제 `BAR.app`을 런치하겠습니다. 매치 시작은 로비 조작이 필요할 수 있어서, 우선 앱 로그가 새로 생기는지와 이후 게임 로그에서 위젯 컴파일 오류가 바뀌는지 보겠습니다.

## 답변 51

`BAR.app`은 로비까지 올라왔고 새 lobby log가 생겼습니다. 이제 새 로그와 현재 `infolog.txt` 시간을 보면서, 실제 게임이 시작되면 Unit Stencil/SSAO 결과를 잡겠습니다.

## 답변 52

로비까지는 정상입니다. `infolog.txt`는 아직 새로 갱신되지 않았으니, 지금 BAR.app에서 skirmish 하나를 시작해 주세요. 시작되면 제가 바로 로그에서 `Unit Stencil GL4`, `SSAO`, `geometry shader`, `gl.Texture` 변화를 확인하겠습니다.

## 답변 53

방금 `infolog.txt`가 새로 생성되기 시작했습니다. 이제 매치 로딩 로그가 쓰이는 중이라, watcher가 감지하는 대로 핵심 오류를 뽑아보겠습니다.

## 답변 54

로그 크기가 늘고 있어서 게임 쪽까지 들어간 것으로 보입니다. 이제 현재 `infolog.txt`에서 새 Unit Stencil/SSAO 관련 줄만 읽겠습니다.

## 답변 55

좋은 신호입니다. 이번 로그에서는 `Unit Stencil GL4`가 user override에서 로드됐고, 기존의 `unitStencilsShader GL4 maximum output vertices (12)` 오류가 사라졌습니다. `SSAO`도 로드된 뒤 이전의 `gfx_ssao.lua:711 Incorrect arguments to gl.Texture()` 제거 로그가 아직 나오지 않았습니다.

## 답변 56

게임 로그가 계속 조금씩 갱신되고 있습니다. 한 번 더 핵심 오류만 재확인하겠습니다.

## 답변 57

한 가지 더 구분됩니다. `Removed widget: SSAO` 에러 제거 로그는 사라졌고, 대신 preset 변경/ultra 로딩 중 `Removed: 〈개인·작업 식별자〉 gfx_ssao.lua`와 `Loading: 〈개인·작업 식별자〉 gfx_ssao.lua`가 보입니다. 이건 옵션 리로드 흐름일 수 있어서, 실제 오류인지 보려면 그 뒤의 전체 오류 줄을 더 봐야 합니다.

## 답변 58

로그가 다시 갱신됐습니다. 이어지는 SSAO 재로드 부분을 더 뽑아보겠습니다.

## 답변 59

현재는 `SSAO`가 반복 reload/remove되고 있는데, 에러 메시지 없이 설정 변경 흐름에서 움직이는 형태로 보입니다. 중요한 변화는 예전의 `〈별도 프로젝트〉 in DrawWorldPreParticles(): gfx_ssao.lua:711 Incorrect arguments to gl.Texture()`가 더 이상 나오지 않는다는 점입니다. થોડું 더 기다려서 최종적으로 위젯이 남는지 보겠습니다.

## 답변 60

로그가 한 번 더 움직였습니다. 마지막 SSAO 상태와 새 오류 유무만 확인하겠습니다.

## 사용자 61

SSAO는 내가 껐다 켰다 하고 있어. 어디서 봐야 이거 효용성을 보지?

## 답변 62

맞아요, 로그에서 보이는 `Removed/Loading gfx_ssao.lua`는 네가 토글해서 생기는 정상 흐름으로 보면 됩니다. 제가 핵심 오류가 재발하는지만 계속 보고 있었고, 예전 `gl.Texture()` 오류는 현재 안 보입니다.

## 답변 63

SSAO 효용을 보려면 화면 전체가 어두워지는지보다 “접촉부와 틈”을 보면 됩니다. 지금 설명을 정리해서 줄게요.

## 답변 64

SSAO는 **그림자**라기보다 “가까운 물체끼리 만나는 곳을 살짝 눌러주는 접촉 음영”이에요. 그래서 보기 좋은 위치는:

- commander나 공장/태양광이 **지면에 닿는 발밑**
- 바위, 나무, wreck 같은 feature가 **땅과 맞닿는 가장자리**
- 건물 사이 좁은 틈, 유닛 다리/포탑 아래
- 절벽/요철이 있는 밝은 지형의 crevice

보기 방법은 이게 제일 좋아요.

1. 밝은 맵에서 카메라를 중간 줌으로 고정.
2. commander + 건물 몇 개 + 바위/나무가 같이 보이게 둠.
3. 게임을 pause.
4. SSAO on/off 반복.
5. 발밑과 물체 둘레에 생기는 **얇고 부드러운 어두운 띠**를 비교.

효과가 정상이라면 on일 때 물체가 지면에 더 “붙어” 보이고, 바위/나무 주변이 덜 떠 보입니다. 화면 전체가 크게 변하면 과한 거고, 아무 변화가 없으면 SSAO pass가 실제 composite까지 못 가는 겁니다.

지금 로그상으로는 예전의 `gfx_ssao.lua:711 Incorrect arguments to gl.Texture()` 오류는 안 보입니다. 네가 껐다 켰다 해서 `Removed/Loading gfx_ssao.lua`가 반복되는 건 정상 토글 흐름으로 보입니다.

## 사용자 65

차이가 안 보인다 흠; 일단 에러가 사라졌나?

## 답변 66

에러 기준으로 바로 확인하겠습니다. 지금은 “토글로 인한 Removed/Loading”은 제외하고, 실제 Lua 〈별도 프로젝트〉 / shader compile fail / 이전 `gl.Texture()` 오류만 보겠습니다.

## 답변 67

응, **그 에러는 사라졌어.**

방금 `infolog.txt`에서 확인한 결과, 아래 항목들은 현재 로그에 없습니다:

- `Incorrect arguments to gl.Texture`
- `〈별도 프로젝트〉 in DrawWorldPreParticles`
- `Removed widget: SSAO`
- `Failed to compile unitStencils`
- `unitStencilsShader GL4` compile 〈별도 프로젝트〉
- `attempt to index local 'iT'`

보이는 건 네가 SSAO를 껐다 켤 때 생기는 정상적인:

- `Removed: LuaUI/Widgets/gfx_ssao.lua`
- `Loading: LuaUI/Widgets/gfx_ssao.lua`
- `widget:SetConfigData SSAO preset=, 3`

뿐입니다.

그래서 현재 상태는 **“SSAO/Unit Stencil 쪽 런타임 에러 제거 성공, 하지만 시각 효과 체감은 아직 미확인/약함”**으로 보는 게 맞아요. 다음은 효과가 안 보이는 이유를 봐야 합니다: 실제 stencil texture가 비어 있는지, composite 강도가 너무 약한지, 아니면 SSAO shader pass는 돌지만 output이 거의 없는지.

## 사용자 68

그 다음 걸로 가보자. 아마 다른 것과 상호호환인데 다른 것이 미비하겟지. SSAO랑 밀접한 상호호환 가지는 쪽이 누구지?

## 답변 69

먼저 제가 켜둔 로그 watcher는 정리하겠습니다. 계속 떠 있을 필요가 없고, 다음 범위 판단은 별도로 하겠습니다.

## 답변 70

watcher stdin은 이미 닫힌 상태네요. 남은 실행 여부만 한 번 확인하고 넘어가겠습니다.

## 답변 71

SSAO랑 제일 밀접한 건 순서대로 이쪽입니다.

1. **Unit Stencil GL4**
   가장 직접적입니다. SSAO가 `WG['unitstencilapi'].GetUnitStencilTexture()`로 stencil texture를 받아서 slot 7에 물립니다. 방금 우리가 고친 게 이 경로고, 에러는 사라졌습니다. 다만 stencil texture가 실제로 의미 있는 마스크를 그리고 있는지는 아직 별도 확인이 필요해요.

2. **Deferred/G-buffer path**
   SSAO의 핵심 입력은 model/map depth + normal buffer입니다:
   `$model_gbuffer_zvaltex`, `$model_gbuffer_normtex`, `$map_gbuffer_zvaltex` 같은 것들. 여기가 비어 있거나 이상하면 SSAO는 켜져도 차이가 거의 안 납니다.

3. **Advanced Model Shading / CUS GL4**
   SSAO는 Advanced Shading이 켜진 상태를 전제로 하고, CUS GL4 쪽 model rendering/G-buffer와 강하게 붙어 있습니다. 그래서 시각 효과가 안 보이면 다음 의심은 CUS GL4 자체보다도 “G-buffer가 SSAO가 기대하는 식으로 채워지나?”입니다.

4. **Map shaders / map G-buffer**
   지형 contact AO가 안 보이면 map depth/normal 쪽도 봐야 합니다.

Decals GL4, particles, bloom은 SSAO와 관계는 있지만 더 옆가지입니다. Decals/particles는 SSAO composite이 depth reject로 피하려는 대상이고, bloom/tonemap은 체감 강도에 영향을 줄 수 있지만 SSAO의 입력 생산자는 아니에요.

그러니까 다음은 **SSAO 자체가 아니라 G-buffer 확인**이 맞아 보여요. 특히 “Unit Stencil texture가 비어 있나?”와 “model/map gbuffer depth/normal이 실제로 들어오나?”를 분리해서 보면 됩니다.

## 사용자 72

stencil texture 이걸 어떻게 검토하지?

## 답변 73

검토 방법은 official BAR가 이미 남겨둔 디버그 방식이 제일 좋습니다. `unitFeatureStencilTex`를 화면 구석에 그대로 그려서, feature는 회색 `0.5`, unit은 흰색 `1.0`, 빈 곳은 검정으로 보이는지 확인하면 됩니다.

## 답변 74

테스트를 쉽게 하도록 현재 활성화된 06D override에 작은 debug overlay를 넣겠습니다. 게임 화면 왼쪽 아래에 stencil texture를 256px 정도로 보여주는 방식이고, 확인이 끝나면 바로 끌 수 있는 진단용 변경입니다.

## 답변 75

디버그 overlay가 들어갔습니다. 문법 확인만 하고, 네가 게임 안에서 Unit Stencil GL4를 reload하거나 매치를 다시 시작하면 왼쪽 아래에 마스크가 보여야 합니다.

## 답변 76

검토는 이렇게 보면 됩니다. 방금 활성 override에 **stencil debug overlay**를 넣어뒀어요:

 gfx_unit_stencil_gl4.lua 

게임에서 Unit Stencil GL4를 reload하거나 매치를 다시 시작하면, 화면 왼쪽 아래에 작은 흑백 texture가 떠야 합니다.

해석은:

- 검정: stencil 없음, 빈 영역
- 회색: feature, 즉 바위/나무/wreck
- 흰색: unit
- 카메라를 움직일 때 흰/회색 덩어리가 유닛/feature 위치와 같이 움직이면 성공
- 계속 검정이면 stencil render path가 비어 있음
- 전체가 흰색/회색이면 proxy geometry나 blending/clear가 잘못됨
- 마스크는 보이는데 SSAO 차이가 없으면 다음은 SSAO shader/composite 강도 또는 G-buffer 입력 문제

이 overlay는 진단용이라 확인 끝나면 `debugStencilTexture = false`로 바로 끄면 됩니다.

## 사용자 77

검정박스 고정에 가끔 빨간색 삼각형이나 선이 하나씩 뜨네.

## 답변 78

좋은 관찰입니다. 그 패턴이면 “texture 자체는 그려지지만 stencil 내용이 거의 비어 있고, 일부 proxy triangle만 들어온다”에 가깝습니다. 빨간색은 `GL_R8` 단일 채널 texture를 화면에 그대로 찍어서 red channel처럼 보이는 게 자연스럽고, 문제는 색보다 **면적이 너무 작고 선/삼각형처럼 보이는 것**입니다.

## 답변 79

다음 분기점은 둘 중 하나입니다. proxy geometry가 실제로 너무 적게 그려지는 건지, 아니면 official의 visibility/drawFlag 조건이 macOS/NoGS 경로에서 대부분을 잘못 걸러내는 건지 확인해야 합니다. 먼저 좁은 진단으로 cull/drawFlag 조건을 끄고 “bbox proxy가 많이 찍히는지”만 확인하는 게 좋겠습니다.

## 답변 80

워크스페이스 안의 활성 override 파일만 수정하겠습니다. official 흐름을 버리는 게 아니라, 현재 NoGS 구현이 어느 조건에서 비어지는지 보려는 임시 진단 플래그입니다. 확인 후 바로 되돌릴 수 있게 상단 변수로만 넣겠습니다.

## 답변 81

패치 문맥이 살짝 어긋났습니다. 파일의 해당 줄만 확인해서 같은 변경을 다시 넣겠습니다.

## 답변 82

좋아요, cull/drawFlag 진단 플래그를 넣겠습니다. 이 상태에서 reload 후에도 검정이면 원인은 cull이 아니라 instance data/VAO/draw path 쪽이고, 많이 붉게 차면 cull/drawFlag 조건 쪽입니다.

## 답변 83

진단 플래그가 들어갔습니다. 문법 확인하고, 게임에서 Unit Stencil GL4를 reload하거나 매치를 다시 시작해서 overlay가 어떻게 바뀌는지 보면 됩니다.

## 답변 84

그 관찰이면 현재 stencil texture 검토 결과는 이렇게 해석하는 게 맞아요:

- **검정 박스 고정**: texture/FBO 자체는 존재하고 debug overlay도 출력 중.
- **가끔 빨간 삼각형/선**: `GL_R8` stencil texture의 red channel에 아주 일부 proxy geometry만 찍히는 중.
- 즉, “완전히 안 돈다”가 아니라 **stencil proxy가 거의 비어 있거나, proxy triangle 생성/필터 조건이 너무 많이 버린다** 쪽입니다.

방금 진단 플래그를 넣었습니다:

 gfx_unit_stencil_gl4.lua 

현재:
```lua
local debugDisableProxyCull = true
```

이건 official의 visibility/drawFlag 필터만 잠깐 끄는 테스트입니다. 게임에서 Unit Stencil GL4를 reload하거나 매치를 다시 시작한 뒤:

- 박스에 붉은 덩어리/사각형들이 많이 나타나면: NoGS geometry는 대체로 되고, 문제는 `isSphereVisibleXY` 또는 `drawFlag` 조건입니다.
- 여전히 검정 + 가끔 선/삼각형이면: 문제는 instance VBO/VAO binding, `instData`, 또는 proxy mesh vertex layout 쪽입니다.

색이 빨간 건 아직 문제로 보지 않아도 됩니다. `GL_R8` 단일 채널을 그대로 화면에 찍어서 그렇게 보이는 거예요.

## 사용자 85

삼각형과 선이네

## 답변 86

좋아요. cull/drawFlag를 꺼도 여전히 삼각형/선이면, 필터링 문제가 아니라 **NoGS proxy mesh/VAO/vertex data 쪽**입니다. 즉 “누가 그릴지”는 들어오는데, 우리가 GS의 triangle-strip 출력을 triangle list로 바꾸면서 면 구성이 틀어졌거나 attribute binding이 예상과 다르게 잡힌 겁니다.

## 답변 87

다음 확인은 “그려야 할 instance가 충분히 있는가”입니다. 검정 박스에 삼각형/선만 보인다면, proxy 면 자체가 틀렸을 수도 있지만, 단순히 stencil VBO에 들어간 unit/feature 수가 너무 적을 수도 있습니다. 화면에 숫자 카운터를 잠깐 띄워서 `unitStencilVBO.usedElements`와 `featureStencilVBO.usedElements`를 보겠습니다.

## 답변 88

디버그 overlay를 조금 키우고, 아래에 `u=<units> f=<features>` 카운터를 표시하도록 하겠습니다. 이건 활성 override 파일 안의 진단 표시만 바꾸는 작업입니다.

## 사용자 89

혹시 다른 거 수정하면서 저게 좋아질 가능성도 있나? 아니면 앞으로의 계획상 저걸 건드릴 일은 없으니 여기서 잡고 가야 하나

## 답변 90

좋은 질문이에요. 전략적으로는 “완벽한 SSAO 튜닝”까지는 지금 붙잡지 않아도 되지만, **stencil texture가 의미 있는 마스크를 그리는지**는 여기서 잡고 가는 게 맞습니다. 그게 비어 있으면 SSAO는 계속 효과가 안 보일 가능성이 큽니다.

## 답변 91

가능성은 조금 있지만, **기대하면 안 되는 쪽**이에요.

다른 그래픽 작업을 하다가 이게 좋아질 수 있는 경우는 두 가지뿐입니다.

- engine 쪽 `InstanceDataFromUnitIDs/FeatureIDs`, VAO instancing, VBO upload 같은 공통 GL4 인프라를 고치게 되는 경우
- DPAU/Decals NoGS 작업 중 같은 “GS를 GPU-instanced proxy로 대체하는 패턴”을 더 제대로 정리하게 되는 경우

그런데 06D 계획상 다음 작업들이 이 stencil texture를 직접 고쳐주진 않습니다. Decals, PIP, Selected Units는 비슷한 기술을 쓰더라도 각자 별도 feature family라서, SSAO가 지금 효과가 안 보이는 원인인 **Unit Stencil mask가 비어 있거나 깨지는 문제**는 여기서 최소한 판단하고 가는 게 맞아요.

다만 여기서 “완벽한 시각 튜닝”까지 할 필요는 없습니다. 기준은 딱 이 정도면 됩니다:

1. Unit Stencil texture가 검정만은 아니다.
2. 유닛/feature 수가 들어온다.
3. 카메라를 움직이면 마스크가 유닛/feature 위치와 대략 맞게 움직인다.
4. 이전 `gl.Texture()`/GS compile 에러는 없다.

방금 overlay를 키우고 카운터를 추가했습니다. reload하면 왼쪽 아래에 `UnitStencil u=<숫자> f=<숫자>`가 떠야 합니다.

- `u`/`f`가 큰데 선/삼각형뿐이면 proxy geometry/VAO 문제라 여기서 잡는 게 맞습니다.
- `u=0 f=0`에 가깝다면 렌더링보다 tracking/API 쪽 문제입니다.
- 숫자는 정상이고 마스크도 대충 보이면 SSAO 체감 약함은 다음 G-buffer/composite 강도 문제로 넘겨도 됩니다.

## 사용자 92

예전에 VS에 들어갈 공간을 넓혀줘야 된다 이런 이야기를 들어본 적이 있는 거 같다.

## 답변 93

그 기억, 지금 증상과 꽤 맞닿아 있을 수 있습니다. 여기서 “공간”이 두 가지 의미일 수 있어서 구분해서 보겠습니다.

## 답변 94

응, 그 말이 맞을 가능성이 있어요. 다만 여기서 “VS 공간”은 두 종류로 나뉩니다.

첫 번째는 **geometry shader 출력 공간**입니다. official BAR Unit Stencil은 VS가 한 점을 보내고, GS가 `max_vertices = 12`로 proxy 면을 펼칩니다. macOS/Zink/MoltenVK 쪽 로그는 이 `12`조차 `GL_MAX_GEOMETRY_OUTPUT_VERTICES`를 넘는다고 했죠. 이건 이미 우리가 GS를 없애기로 한 이유입니다.

두 번째는 지금 NoGS 버전에서 더 의심되는 쪽인데, **vertex shader 입력/instance attribute 공간 또는 draw layout**입니다. 우리가 만든 방식은 VS가 다음을 같이 받아야 합니다:

- `unitModelMinXYZ`
- `unitModelMaxXYZ`
- `instData`
- `proxyVertex`

이 중 `proxyVertex`는 per-vertex, 나머지는 per-instance여야 합니다. 만약 VAO가 이걸 정확히 “per-vertex + per-instance”로 못 묶고 있으면, 결과가 딱 지금처럼 선/삼각형 조각만 나올 수 있어요. 즉 “공간을 넓힌다”는 게 `max_vertices`가 아니라 **VS가 먹을 vertex layout을 더 명시적으로/넉넉하게 잡아줘야 한다**는 뜻일 수 있습니다.

그래서 여기서 잡고 갈 다음 수는 이겁니다:

1. 지금 카운터로 `u/f` 수가 정상인지 확인.
2. 수가 정상인데 선/삼각형이면, proxy mesh/VAO layout 문제.
3. 그 경우 static proxy vertex를 18개 triangle list로 쓰는 대신, 더 단순한 6-vertex billboard/box-face 하나부터 검증.
4. 그게 보이면 official의 top + side faces로 다시 확장.

즉, 네가 들은 “VS 공간” 얘기는 꽤 유효한 단서입니다. 현재는 GS 출력 한계를 피해 VS로 옮겼는데, VS 입력 layout을 너무 낙관적으로 잡았을 가능성이 있어요.

## 사용자 95

그래 한 번 차례대로 가보자 무엇부터 해야 하는지

## 답변 96

좋아요. 여기서는 더 크게 뛰지 않고, “입력 수 → VAO/VS layout → proxy geometry → SSAO composite” 순서로 쪼개겠습니다. 지금 해야 할 첫 단계는 **stencil에 그릴 대상 수가 제대로 들어오는지** 확인하는 겁니다.

## 답변 97

차례는 이렇게 가는 게 맞습니다.

1. **카운터 확인**
   방금 넣은 overlay에서 `UnitStencil u=<숫자> f=<숫자>`를 봅니다.  
   먼저 Unit Stencil GL4를 reload하거나 매치를 다시 시작해야 새 코드가 반영돼요.

2. **분기**
   `u=0 f=0` 또는 너무 작으면: 렌더링 문제가 아니라 unit/feature tracking 또는 초기화 순서 문제입니다. 이 경우 `VisibleUnitAdded`, `FeatureCreated`, `WG['unittrackerapi']` 쪽을 봅니다.

   `u/f`가 충분히 큰데도 선/삼각형이면: 데이터는 들어오고, 문제는 NoGS의 VAO/VS/proxy geometry layout입니다. 이게 지금 가장 가능성 높아 보여요.

3. **VAO/VS 최소 검증**
   official bbox/instData 계산은 잠깐 무시하고, 모든 instance가 같은 고정 quad를 그리게 합니다.  
   목적은 “per-vertex proxy VBO + per-instance VBO 조합이 제대로 동작하나?” 확인입니다.

4. **bbox 적용**
   고정 quad가 잘 보이면, 그 다음에 `unitModelMinXYZ/unitModelMaxXYZ`를 써서 top face 하나만 그립니다.

5. **official 형상 복원**
   top face가 되면 official GS가 하던 top + camera-facing side faces를 다시 넣습니다.

6. **SSAO로 돌아가기**
   stencil texture가 유닛/feature 위치와 대략 맞게 보이면 debug overlay를 끄고 SSAO 차이를 다시 봅니다.

지금 바로 할 일은 1번입니다. reload 후 overlay의 `u/f` 숫자가 어떻게 나오는지 알려줘. 그 숫자에 따라 다음 패치를 정확히 고르면 됩니다.

## 사용자 98

u = 1, f= 322
그리고 저 빨간색이 맵을 내가 어떤 각도로 바라보냐에 따라 바뀌네. 맵의 지형과 연관이 있나보다. 그럼 작동하는건가?

## 답변 99

오, 이건 중요한 진전입니다. `u=1 f=322`면 instance tracking은 살아 있고, 빨간 조각이 카메라 각도에 따라 바뀌는 것도 shader가 camera-facing 계산을 하고 있다는 뜻입니다. 다만 “작동한다”까지는 아니고, **일부 작동하지만 proxy가 너무 얇거나 잘못 투영되는 상태**로 보는 게 맞습니다.

## 답변 100

부분적으로는 작동하고 있어요.

`u=1, f=322`라면 Unit Stencil이 유닛 1개와 feature 322개를 받아서 instance VBO에 넣고 있습니다. 그리고 빨간색이 카메라 각도에 따라 바뀐다면, NoGS vertex shader가 카메라 방향을 읽고 proxy 면을 바꾸는 계산도 어느 정도 돌고 있다는 뜻이에요.

하지만 “정상 작동”이라고 하기엔 아직 부족합니다. 정상이라면 feature 322개가 있으면 검정 박스 안에 점/선 몇 개가 아니라, 바위/나무 위치에 대응하는 **작은 붉은/회색 덩어리들이 꽤 많이** 보여야 합니다. 지금처럼 선이나 삼각형 위주면 다음 중 하나일 가능성이 큽니다:

- proxy geometry가 너무 얇게 그려짐
- bbox min/max 좌표를 잘못 조합해서 면이 뒤틀림
- screen-space debug overlay에서 1/4 해상도 texture를 확대하며 선처럼 보임
- feature bbox가 실제로 매우 얇거나 일부 좌표가 이상함
- vertex shader의 culling/rotation 조건은 돌지만 면 구성 winding/triangles가 official GS와 다름

맵 지형과 관련 있어 보이는 이유는 feature들이 지형 위에 있고, 카메라 각도에 따라 top/side proxy가 다르게 보이기 때문일 가능성이 커요. 즉 “무언가를 그리고 있다”는 증거는 맞습니다.

다음 단계는 **proxy geometry를 단순화해서 면이 제대로 차는지 확인**하는 겁니다. official 모양 전체를 한 번에 재현하려 하지 말고, 먼저 모든 feature/unit을 카메라-facing fixed billboard 사각형으로 크게 그려보면 됩니다. 그게 박스 안에 덩어리로 보이면 VAO/instance path는 정상이고, official bbox face 구성만 고치면 됩니다.

## 사용자 101

지금은 거대한 판상형 삼각형이야 느낌은 맵의 지형 중에 일부를 저런 삼각형으로 표시하나 싶기도 함.

## 답변 102

그건 “작동한다”보다는 cull을 꺼서 화면 밖/카메라 뒤 feature proxy까지 그려지며 큰 삼각형으로 찢어지는 쪽에 가깝습니다. 저 진단 플래그는 너무 거칠었네요. 이제 다시 cull은 켜고, side face도 잠깐 끄고 **top face만** 그려서 proxy 면 구성이 정상인지 보겠습니다.

## 답변 103

이제 cull은 official 방식으로 되돌리고, top face만 찍는 진단으로 바꿨습니다. 문법 확인만 하고 결과를 볼게요.

## 답변 104

bar-macos-port 스킬로 계속 볼게요. 지금 증상은 “스텐실 텍스처가 살아는 있는데, proxy geometry가 잘못 펼쳐져서 지형 한 조각 같은 큰 면으로 보이는” 쪽에 가까워 보여요.

## 답변 105

같은 override 파일만 보면서 갑니다. 다음 단계는 official 구조는 유지하되, 우리가 만든 NoGS proxy의 “bbox 확장”을 잠깐 끄고, 인스턴스 위치에 아주 작은 고정 top quad만 찍어서 VAO/인스턴싱이 정상인지 분리 확인하는 쪽이 제일 깨끗해 보여요.

## 답변 106

지금 증상이 유지된다면 “side face” 문제만은 아니에요. top face만 남겼는데도 큰 판이 뜨면, 그 다음 의심점은 `unitModelMinXYZ/unitModelMaxXYZ` 값이 VS에서 기대와 다르게 읽히거나, 우리가 GS를 삼각형 리스트로 바꾸는 과정의 VAO/DrawArrays 해석이 어긋나는 경우입니다.

## 답변 107

고정 proxy 진단을 넣었습니다. 이제 bbox와 회전/확장 수식을 완전히 우회하고, 각 unit/feature 위치에 작은 24x24 top quad만 그리게 됩니다.

## 답변 108

문법 검사는 통과했고, 현재 설정은 `debugDisableProxyCull=false`, `debugTopFaceOnly=true`, `debugFixedProxy=true`입니다. 즉 official의 cull/drawFlag는 유지하면서, 실제 그려지는 proxy만 아주 작은 고정 사각형으로 바꾼 상태예요.

## 답변 109

맞아요, 그건 “작동은 한다” 쪽 증거지만, “정상 작동”은 아니에요. `u=1, f=322`와 카메라 각도에 따라 빨간 면이 바뀌는 건 스텐실 텍스처, 인스턴스 목록, 카메라 투영까지는 살아 있다는 뜻입니다. 다만 거대한 판상형 삼각형이면 proxy geometry가 잘못 펼쳐지고 있는 상태예요.

방금 gfx_unit_stencil_gl4.lua에 진단 모드를 추가했습니다.

현재 상태:
- official 구조처럼 CPU는 visible unit/feature와 bbox 업로드만 담당
- GPU에서 stencil proxy를 그림
- 단, 지금은 bbox/회전/확장 수식을 우회해서 각 feature/unit 위치에 작은 고정 top quad만 찍음
- `luac -p` 통과
- BAR user widget symlink도 이 파일을 가리키는 것 확인

이제 게임에서 LuaUI/widget reload 또는 매치 재시작 후 overlay를 봐주세요.

판정은 이렇게 보면 됩니다:
- 큰 삼각형이 사라지고 작은 점/사각형들이 보이면: bbox 또는 face expansion 수식 문제
- 여전히 큰 판상 삼각형이면: VAO/DrawArrays/attribute 해석 문제
- 거의 검정인데 `u/f` 숫자만 정상이라면: cull/drawFlag 조건 쪽 문제

참고한 official BAR 기준도 그대로 이 흐름입니다: 공식 `gfx_unit_stencil_gl4.lua`는 Lua가 unit/feature bbox를 올리고, GPU geometry shader가 point를 stencil proxy 면으로 확장합니다.  
Source: Beyond-All-Reason official gfx_unit_stencil_gl4.lua

## 사용자 110

그리고 전부 검은색 박스에 빨간색으로 보이는데, 여기서 지금 네가 정상작동시 기대하는건 뭐야?

## 답변 111

지금 debug overlay에서 **검은 박스 + 빨간 표시** 자체는 정상 기대값이에요.

이 텍스처는 `GL_R8` 단일 채널 스텐실 마스크라서, 디버그로 화면에 뿌리면 보통 이렇게 보입니다:

- 검정: 아무 unit/feature stencil 없음
- 어두운 빨강: feature, 현재 `stencilColor = 0.5`
- 밝은 빨강: unit, 현재 `stencilColor = 1.0`
- `u=1, f=322`: unit 1개, feature 322개가 stencil 후보로 올라와 있음

다만 제가 지금 기대하는 “정상적인” 모양은 **검은 박스 안에 작은 빨간 점/사각형/짧은 덩어리들이 여러 개 흩어져 있는 상태**예요. 지금은 고정 proxy 진단 모드라서, 각 unit/feature 위치에 작은 top quad만 찍혀야 합니다.

정상이 아닌 모양은:
- 거대한 판상 삼각형
- 화면을 가로지르는 긴 빨간 선
- 카메라 각도에 따라 지형 일부가 큰 삼각형처럼 물드는 것
- feature 하나가 맵 절반을 덮는 것

즉 빨간색은 괜찮고, **크기가 문제**예요. 지금 단계에서 우리가 보고 싶은 건 “빨간색이 있나?”가 아니라 “그 빨간색이 작고 안정적인 object mask처럼 보이나?”입니다.

## 답변 112

스크린샷 기준으로는 아직 비정상이에요. 빨간색 자체가 문제가 아니라, 고정 proxy 모드에서도 저렇게 큰 삼각형/대각선이 나오면 bbox 확장 수식 문제가 아니라 “NoGS로 바꾼 draw path 자체”, 특히 static proxy vertex attribute나 `VAO:DrawArrays` 호출 해석을 의심해야 합니다.

## 답변 113

공식 코드가 원래 `GL.POINTS` 하나를 GS가 12개 vertex로 펼치는 방식이라, 우리가 바꾼 부분의 핵심은 `POINTS -> TRIANGLES`와 VAO에 static proxy VBO를 붙이는 부분이에요. 그래서 이제 공식/현재 코드 안에서 `AttachInstanceBuffer` + instanced `DrawArrays`의 실제 호출 패턴을 확인하고, 그 패턴에 맞춰 좁게 고칠게요.

## 답변 114

스크린샷이 아주 유용했어요. `debugFixedProxy=true`인데도 큰 삼각형이면 “feature bbox가 커서”가 아니라, 인스턴스 draw 호출이 우리가 의도한 순서로 vertex/instance를 먹고 있지 않을 가능성이 높습니다.

## 답변 115

Recoil 예제 쪽은 static quad VBO + instance VBO + index VBO를 붙이고 `DrawElements(GL_TRIANGLES, 6, 0, numCells)`로 그립니다. 우리처럼 인덱스 없이 `DrawArrays(〈개인·작업 식별자〉, 〈개인·작업 식별자〉, usedElements, 0)`를 쓰는 경로보다 이게 더 검증된 경로라, 다음 패치는 작은 quad를 index draw로 바꿔서 VAO 해석을 단순화하는 게 맞습니다.

## 답변 116

방금 엔진 바인딩도 확인했습니다. `VAO:DrawArrays(mode, vertCount, vertexFirst, instanceCount, instanceFirst)` 순서는 우리가 생각한 것과 맞지만, Recoil 예제는 인덱스 VBO로 quad를 안정적으로 그립니다. 지금 현상은 index draw로 바꾸는 게 가장 작은 다음 실험입니다.

## 답변 117

한 가지 더 중요한 차이가 보입니다. official Unit Stencil은 `InstanceVBOTable`을 “vertex buffer로 붙이고 `GL.POINTS`를 usedElements만큼 그리는” 구조예요. 우리는 같은 `InstanceVBOTable`을 instance buffer로 바꿔 붙였는데, 이게 현재 깨지는 지점일 수 있습니다. Recoil 예제의 instance buffer는 직접 만든 VBO라서, 둘을 섞는 게 위험했네요.

## 답변 118

그래서 다음은 더 보수적으로 갑니다. official처럼 `InstanceVBOTable`은 다시 vertex buffer로 붙이고 `GL.POINTS`를 그리되, geometry shader 대신 vertex shader의 `gl_PointSize`로 작은 점/사각형 stencil을 찍어보겠습니다. 이러면 “인스턴스 VBO를 인스턴스 버퍼로 바꾼 것”을 실험에서 제거할 수 있어요.

## 답변 119

점 크기도 엔진에서 지원됩니다. Recoil LuaOpenGL 초기화 쪽에서 `GL_VERTEX_PROGRAM_POINT_SIZE`를 켜고, `GL.POINTS` drawing 경로도 별도로 처리합니다. 그러니 point-sprite 진단은 macOS에서 부담이 작고, official path와도 가장 가깝습니다.

## 답변 120

다만 스크린샷에 작은 점들도 섞여 있어서, 완전히 shader가 죽은 건 아닙니다. “대부분은 맞는데 일부 feature의 uniform index/position이 이상하게 들어가며 near plane에 걸려 큰 삼각형처럼 보이는” 가능성도 있어요. 그래서 point path로 바꾸면 `proxyVertex`를 완전히 제거하고 `instData -> drawPos`만 확인할 수 있습니다.

## 답변 121

이제 같은 override 파일만 패치합니다. 일단 stencil 생성 draw를 `GL.TRIANGLES`에서 `GL.POINTS` 진단으로 바꿔서, 큰 삼각형 원인이 proxy triangle expansion인지 확실히 끊어낼게요.

## 답변 122

패치됐습니다. 이제 debug overlay는 feature/unit 위치를 작은 point sprite로만 찍어야 합니다. 이 상태에서도 큰 삼각형이면 proxy가 아니라 uniform position이나 texture/display 쪽이고, 작은 점들로 바뀌면 triangle expansion 경로가 원인입니다.

## 답변 123

이 스크린샷은 **아직 비정상**이에요. 지금 `debugFixedProxy=true`였기 때문에 원래 기대값은 검은 박스 안에 **작은 빨간 점/작은 사각형들이 흩어진 모습**입니다. 저런 큰 삼각형은 나오면 안 됩니다.

그래서 방금 한 단계 더 좁혔습니다. 현재 gfx_unit_stencil_gl4.lua는 이제:

- `InstanceVBOTable`을 official처럼 다시 vertex buffer로 붙임
- `GL.TRIANGLES` 대신 `GL.POINTS`로 그림
- geometry shader 대체 proxy triangle을 완전히 우회
- vertex shader에서 `gl_PointSize = 5`로 작은 점만 찍음
- `luac -p` 통과
- symlink도 이 파일을 가리키는 것 확인

다시 widget reload 또는 매치 재시작해서 overlay를 봐주세요.

이번 기대값:
- 정상: 검은 박스 안에 작은 빨간 점들이 feature/unit 위치에 흩어짐
- 비정상: 여전히 큰 삼각형/긴 선/판상 면이 보임

이번에 작은 점으로 바뀌면 원인은 triangle proxy expansion/instanced draw 쪽입니다. 여전히 큰 삼각형이면 `instData.y -> UniformsBuffer drawPos`나 texture display 쪽을 봐야 합니다.

## 사용자 124

정상으로 나온다

## 답변 125

좋아요, 이건 꽤 좋은 분기점입니다. 이제 `instData -> drawPos`, visible feature/unit tracking, stencil texture, debug display는 정상이고, 문제는 우리가 만든 triangle proxy instanced draw 쪽으로 거의 확정됐어요.

## 답변 126

이제 “작은 점은 된다”를 기반으로, 점을 그냥 5픽셀 고정으로 두지 않고 bbox 크기와 카메라 거리에서 GPU가 point size를 계산하게 바꾸겠습니다. 공식처럼 CPU는 bbox와 id만 올리고, GPU가 화면상 stencil proxy 크기를 만드는 구조는 유지합니다.

## 답변 127

이제 point sprite가 bbox 기반으로 커졌다 작아져야 합니다. 큰 삼각형은 계속 안 나와야 하고, 대신 가까운/큰 feature는 더 큰 둥근 빨간 덩어리로 보일 수 있어요.

## 답변 128

좋아요. 그러면 원인은 거의 확정입니다.

정상으로 나온다는 뜻:
- `unit/feature tracking` 정상
- `instData.y -> drawPos` 정상
- stencil texture 생성/표시 정상
- 기존 큰 삼각형 문제는 **우리가 만든 instanced triangle proxy 경로** 문제

방금 같은 파일을 한 단계 더 진행해서, 고정 5px 점이 아니라 **bbox 크기 + 카메라 거리 기반 point sprite**로 바꿨습니다. CPU/GPU 역할은 official과 비슷하게 유지했습니다. Lua는 bbox/id만 올리고, GPU가 stencil proxy 크기를 계산합니다.

수정 파일:
gfx_unit_stencil_gl4.lua

검사:
- `luac -p` 통과
- 큰 삼각형 경로는 계속 우회
- 이제 feature/unit이 작은 점이 아니라 크기에 따라 둥근 빨간 덩어리로 보여야 함

다시 widget reload 또는 매치 재시작해서 overlay를 봐주세요. 기대값은 “검은 박스 안에 빨간 둥근 마스크들이 흩어지고, 큰 삼각형은 없음”입니다.

참고한 official 기준:
Beyond-All-Reason gfx_unit_stencil_gl4.lua

## 사용자 129

오케이 밝은 점은 커맨더 또는 내가 생산한 건물임을 확인함.

## 답변 130

네, 이건 우리가 원하던 확인이에요. 밝은 빨강이 unit 계열이고 어두운 빨강이 feature 계열로 분리되는 것도 official의 `stencilColor = 1.0 / 0.5` 의도와 맞습니다.

## 답변 131

확인 좋습니다. 밝은 점이 내 commander/building이면 `stencilColor=1.0` unit path가 맞고, 어두운 빨강은 feature path입니다. 이제 이건 “스텐실 마스크가 의미 있는 물체를 잡고 있다”로 봐도 돼요.

## 답변 132

로그를 짧게 확인했는데, 이 구간에서 Unit Stencil/SSAO의 예전 에러는 안 보이고 대신 PIP 쪽 `gui_pip.lua` VBO nil 에러가 반복되고 있습니다. 이건 SSAO/stencil과 별도 feature family라 지금은 기록만 해두는 게 좋겠습니다.

## 답변 133

다음은 overlay를 끄고 실제 SSAO 소비 경로로 넘기는 단계입니다. 단, `GetUnitStencilTexture()`가 매 프레임 불리는지 확인해야 해서 SSAO 쪽 호출 지점을 먼저 짧게 확인할게요.

## 답변 134

SSAO 쪽은 official 흐름상 렌더 직전에 `getStencilTexture()`를 다시 호출하고 texture unit 7에 바인딩합니다. 그래서 overlay를 꺼도 SSAO가 켜져 있으면 stencil은 계속 갱신되는 구조예요.

## 답변 135

이제 진단 overlay를 꺼서 실제 화면에서 SSAO 차이를 보기 좋게 바꾸겠습니다. point-sprite NoGS 경로는 그대로 유지합니다.

## 답변 136

overlay는 껐고, 내부 모드는 `nogs-gpu-point-sprite`로 표시되게 정리했습니다. 이제 화면에는 검은 디버그 박스가 안 떠야 하고, SSAO가 켜져 있으면 뒤에서 stencil texture는 계속 생성됩니다.

## 답변 137

좋아요. 그러면 Unit Stencil 쪽은 이제 의미 있게 살아났다고 봐도 됩니다.

확인된 것:
- 밝은 빨강: unit path, commander/building 맞음
- 어두운 빨강: feature path
- 큰 삼각형 문제는 사라짐
- CPU는 official처럼 visible unit/feature와 bbox/id만 올리고, GPU가 point-sprite stencil을 생성함

방금 overlay는 꺼뒀습니다. 다시 widget reload 또는 매치 재시작하면 검은 디버그 박스는 안 보여야 하고, SSAO가 켜져 있으면 뒤에서 stencil texture만 계속 생성됩니다.

공식 SSAO도 렌더 직전에 `getStencilTexture()`를 다시 호출하고 texture unit 7에 바인딩하는 흐름이라, overlay를 꺼도 갱신은 됩니다. 참고: official gfx_ssao.lua, official Unit Stencil GL4

이제 SSAO를 껐다 켰을 때는 commander/building/feature 주변의 접촉 그림자나 모델 주변 어두워짐을 보면 됩니다. 참고로 로그에는 현재 PIP 쪽 `gui_pip.lua` VBO nil 에러가 따로 반복되고 있는데, 이건 SSAO/stencil과 별도 문제로 기록해두면 됩니다.

## 사용자 138

적용됐다. 다른 것도 이것과 유사한 문제가 있을 수 있겠네 md 생성해서 일단 기록해두자

## 답변 139

bar-macos-port 흐름으로 기록해둘게요. 범위는 현재 workspace 안의 `reports/`만 보고, 이번 Unit Stencil NoGS 결론과 “유사 문제 후보”를 짧은 md로 남기겠습니다.

## 답변 140

정리 방향은 이렇게 잡겠습니다: “Unit Stencil에서 확인한 패턴”을 독립 md로 만들고, 나중에 Decals/PIP/DPAU를 볼 때 같은 함정을 피하는 체크리스트로 쓰게 하겠습니다. 지금부터 `reports/thread-06d-unit-stencil-nogs-point-sprite-note.md`를 추가할게요.

## 답변 141

기록 파일을 만들었습니다. 이제 문법/내용상 눈에 띄는 오타와 경로를 빠르게 확인하고, 필요하면 핸드오프 문서에 링크만 붙일지 판단하겠습니다.

## 답변 142

파일 자체는 괜찮습니다. 이어서 나중에 handoff만 읽어도 이 메모를 찾을 수 있게, 기존 `thread-06d-graphics-polishing-handoff.md`에 짧은 참조만 추가하겠습니다.

## 답변 143

handoff에는 범위를 넓히는 내용이 아니라 “Unit Stencil에서 얻은 NoGS 포팅 경고를 이 파일에 기록했다” 정도만 남기겠습니다.

## 답변 144

핸드오프에도 참조를 붙였습니다. 마지막으로 새 파일과 handoff의 해당 구간만 다시 확인하고 마무리할게요.

## 답변 145

기록해뒀습니다.

새 문서:
thread-06d-unit-stencil-nogs-point-sprite-note.md

그리고 나중에 06D handoff만 읽어도 찾을 수 있게 여기에도 짧게 참조를 붙였습니다:
thread-06d-graphics-polishing-handoff.md

핵심 기록은 이거예요: `GL.POINTS + geometry shader expansion`을 단순히 `static triangle proxy VBO + AttachInstanceBuffer(InstanceVBOTable.instanceVBO)`로 바꾸면 컴파일은 돼도 draw path가 깨질 수 있다. 비슷한 GS/NoGS 작업은 먼저 `GL.POINTS`로 object-id/uniform-buffer 경로가 정상인지 확인하고, 그 다음 family별 NoGS 대체를 고르자.

검증으로 현재 Unit Stencil override는 `luac -p` 통과했습니다. 참고로 이 workspace root는 git repo로 인식되지 않아서 `git status`는 확인되지 않았습니다.

## 사용자 146

자 다른 것으로 넘어가자 기억이 희미해지기 전에 동일 또는 유사한 경로 쓰는 것들부터 정리해 나가자

## 답변 147

bar-macos-port 기준으로 이어갈게요. 지금은 같은 계열, 즉 “object/instance id 스트림 + GPU 확장 또는 GS 의존”을 먼저 정리하는 게 맞습니다.

## 답변 148

우선순위는 `Selected Units GL4 / DrawPrimitiveAtUnit`이 제일 가깝습니다. Decals도 GS가 있지만, Selected Units는 Unit Stencil과 거의 같은 `InstanceVBOTable.instanceVBO를 vertex stream으로 붙이고 GL.POINTS를 GS가 확장`하는 구조라 기억이 생생할 때 잡기 좋아요.

## 답변 149

로그가 딱 가리키네요. `DrawPrimitiveAtUnit` 계열이 여러 개 동시에 실패합니다: teamPlatters, Ground AO Plates, Ally Selected Units, unitGroups, Rank Icons, DecalsGL4. 이건 개별 widget보다 공통 DPAU/GS 경로부터 보는 게 맞아요.

## 답변 150

더 구체적으로 보면 “선택 표시, 에너지/명령 아이콘, rank icon, team platter, ground AO plates”까지 같은 공통 shader compile 계열에 걸려 있습니다. 이제 official DPAU include와 실제 에러 로그를 나란히 보고, 공통 대체 지점을 잡겠습니다.

## 답변 151

공통 include를 건드리는 작업이라 범위를 딱 적겠습니다. 지금부터 새 override 후보를 `artifacts/thread-06d/dpau-nogs/LuaUI/Include/DrawPrimitiveAtUnit.lua`에 만들고, 검증 후 user-data include 경로에 symlink로 연결할 예정입니다. 이유는 여러 widget이 같은 official include를 통해 동시에 실패하고 있기 때문입니다.

## 답변 152

선택 표시 widget도 이미 `VAO:DrawArrays(GL.POINTS, usedElements)`를 쓰고 있네요. 즉 widget 호출부는 official 그대로 둬도 되고, 문제는 include가 붙이는 shader가 GS를 필요로 한다는 점입니다. 공통 include를 NoGS shader로 바꾸면 여러 DPAU 소비자가 동시에 살아날 가능성이 큽니다.

## 답변 153

DPAU NoGS는 한 번에 “완성형 geometry 대체”로 가지 않고, Unit Stencil처럼 먼저 point-sprite 공통 경로로 컴파일/위치/색/텍스처를 살리는 게 안전합니다. ground plate는 완전한 지면 quad가 아니라 화면 기준 proxy가 될 수 있으니, 이건 1차 복구/진단으로 기록하면서 진행하겠습니다.

## 답변 154

이제 구현은 공통 include 하나입니다. user-data 쪽에는 `〈로컬 파일〉`를 symlink로 연결해서 BAR.app이 mod include 대신 이 NoGS include를 먼저 보게 할 겁니다.

## 답변 155

작성할 NoGS include는 완전한 지면 geometry 복원이 아니라 “공통 DPAU를 다시 컴파일시키고 object-id/텍스처/색 경로를 살리는 1차 point-sprite 대체”입니다. Unit Stencil과 같은 진단 철학으로 가는 거예요.

## 답변 156

공통 NoGS include를 만들었습니다. 이제 Lua 문법을 먼저 보고, user-data include symlink를 연결한 뒤 로그로 compile 〈별도 프로젝트〉가 사라지는지 확인하는 순서입니다.

## 답변 157

문법 검사는 통과했습니다. 이제 user-data include 경로를 만들고 symlink를 겁니다: `〈로컬 파일〉` 입니다.

## 답변 158

하나 더 선제 수정할게요. GLSL preprocessor에서 float 상수 비교는 드라이버마다 까다로울 수 있어서, `BREATHERATE != 0` 비교를 preprocessor가 아니라 일반 GLSL `if`로 바꾸겠습니다.

## 답변 159

좋습니다. 이 수정도 문법 확인하고, 현재 symlink 상태와 활성 override 목록을 한 번 더 확인하겠습니다.

## 답변 160

검증 전이지만, 이 공통 include는 영향 범위가 넓으니 바로 in-progress 메모를 남기겠습니다. 나중에 로그가 바뀌면 이 문서에 “통과/추가 에러”만 이어 붙이면 됩니다.

## 답변 161

DPAU 메모도 만들었습니다. handoff에도 같은 위치를 링크만 추가해서 다음 사람이 바로 찾게 해둘게요.

## 답변 162

handoff까지 연결했습니다. 마지막으로 새 DPAU note와 symlink, Lua 문법 상태만 확인하고 멈추겠습니다.

## 답변 163

좋아, 바로 같은 계열부터 잡았습니다.

지금 적용한 것:
- 공통 DPAU override 생성: DrawPrimitiveAtUnit.lua
- user-data symlink 연결:
  `〈로컬 파일〉`
- 기록 추가: thread-06d-dpau-nogs-point-sprite-note.md
- handoff에도 링크 추가: thread-06d-graphics-polishing-handoff.md

이번 건 Unit Stencil에서 배운 것 그대로입니다. official DPAU는 `InstanceVBOTable.instanceVBO`를 vertex buffer로 붙이고 `GL.POINTS`를 그린 뒤 GS가 확장합니다. 그래서 지금은 호출부는 그대로 두고, GS만 point-sprite NoGS shader로 대체했습니다.

다음 확인:
게임에서 widget reload 또는 매치 재시작 후 로그에서 `maximum output vertices 〈개인·작업 식별자〉 GL_MAX_GEOMETRY_OUTPUT_VERTICES`가 DPAU 계열에서 사라지는지 봐주세요. 화면에서는 selected units, rank/group/energy icons, team platter, ground AO plates가 이상하게 커지거나 빌보드처럼 보일 수 있습니다. 이건 1차 공통 복구/진단이고, 위치/색/텍스처가 맞으면 그 다음에 family별 ground-aligned mesh로 좁혀가면 됩니다.

## 사용자 164

어떤 것들 되살렸지?

## 답변 165

확정으로 되살린 건:

1. **Unit Stencil GL4**
   - geometry shader 실패를 우회
   - unit/feature stencil texture 정상 생성 확인
   - 밝은 빨강 = 내 unit/building, 어두운 빨강 = feature 확인

2. **SSAO의 Unit Stencil 연동 경로**
   - 예전 `gfx_ssao.lua:711 Incorrect arguments to gl.Texture()` 계열은 사라짐
   - SSAO가 `GetUnitStencilTexture()`로 받을 대상이 생김
   - 다만 SSAO의 “눈에 보이는 효과” 자체는 아직 별도 확인 필요

방금 적용해서 **되살릴 후보로 연결한 것들**은 공통 `DrawPrimitiveAtUnit.lua` 계열입니다. 런타임 재시작/리로드 후 확인해야 해요:

- Selected Units GL4
- Resurrection Halos
- Unit Energy Icons
- TeamPlatter
- Ground AO Plates GL4
- Ground AO Plates Features GL4
- Ally Selected Units
- Unit Group Number
- Rank Icons GL4
- Decals GL4의 작은 DPAU shader 쪽

즉 현재까지의 큰 성과는 **Unit Stencil은 확인 완료**, 그리고 **DPAU 공통 geometry shader 실패군을 한 번에 살릴 수 있는 NoGS adapter를 꽂아둔 상태**입니다. PIP/minimap, Advanced Model Shading/CUS, Decals 전체 복원은 아직 별도예요.

## 사용자 166

어떤 것들 되살렸지?

## 답변 167

확정으로 되살린 건 두 개예요.

1. **Unit Stencil GL4**
   - GS 실패 우회 완료
   - unit/feature stencil texture 정상 생성 확인
   - 밝은 빨강 = 내 unit/building, 어두운 빨강 = feature 확인

2. **SSAO의 Unit Stencil 입력 경로**
   - 예전 `gfx_ssao.lua:711 Incorrect arguments to gl.Texture()` 문제는 사라짐
   - SSAO가 받을 stencil texture가 실제로 살아남

그리고 방금 “되살리려고 공통 어댑터를 꽂아둔” 건 **DrawPrimitiveAtUnit/DPAU 계열**입니다. 이건 아직 런타임 재시작 후 확인 필요:

- Selected Units GL4
- Resurrection Halos
- Unit Energy Icons
- TeamPlatter
- Ground AO Plates GL4
- Ground AO Plates Features GL4
- Ally Selected Units
- Unit Group Number
- Rank Icons GL4
- Decals GL4의 작은 DPAU shader 쪽

요약하면: **Unit Stencil은 완료 확인**, **SSAO 연동 경로도 복구**, **DPAU 계열은 공통 NoGS adapter 적용 후 확인 대기**입니다.

## 사용자 168

DPAU 계열 하나씩 설명해줘 그래야 내가 게임에서 뭐가 바뀌었는지 보고 알 듯

## 답변 169

좋아요. 게임에서 눈으로 판별할 수 있게 “어디를 보면 되는지” 중심으로 정리할게요. 헷갈리는 이름들은 official widget 기준으로 한 번 더 확인해서 설명하겠습니다.

## 답변 170

확인됐습니다. 목록 중 일부는 “항상 보이는 것”이 아니라 특정 조건에서만 보여요. 그래서 조건까지 같이 적어드릴게요.

## 답변 171

DPAU 계열은 “유닛/피처 위치에 간단한 도형이나 아이콘을 아주 많이 그리는 공통 경로”라고 보면 돼요. 게임에서 볼 때는 아래처럼 확인하면 됩니다.

**Selected Units GL4**
내가 선택한 유닛 주변의 선택 원/선/플래터입니다. 유닛을 클릭하거나 드래그 선택했을 때 바닥에 반투명 팀컬러 원, 건물에는 모서리 깎인 사각형, 비행기는 삼각형처럼 보이는 게 원래 의도예요.

**Ally Selected Units**
팀원이 선택한 유닛을 표시합니다. 혼자 테스트하면 잘 안 보일 수 있어요. 관전자이거나 아군 플레이어가 유닛을 선택했을 때 그 유닛 주변에 얇은 선택 표시/플래터가 떠야 합니다.

**Unit Group Number**
`Ctrl+1`, `Ctrl+2` 같은 그룹 지정 숫자 아이콘입니다. 그룹에 넣은 유닛 위나 근처에 1, 2, 3 같은 작은 숫자 표시가 보이면 이쪽입니다.

**Rank Icons GL4**
경험치/랭크 아이콘입니다. 전투해서 경험치를 얻은 유닛 위나 옆에 랭크 배지가 떠야 합니다. 초반 커맨더만 있는 상태에서는 잘 안 보일 수 있어요.

**Unit Energy Icons**
에너지 부족/스톨 관련 아이콘입니다. 에너지가 부족해서 특정 건물이나 유닛이 제대로 못 돌 때 빨간 에너지 아이콘이 유닛 위에 뜨는 계열이에요. 경제가 정상일 때는 안 보일 수 있습니다.

**Resurrection Halos**
부활된 유닛 위에 작은 halo 이미지를 띄웁니다. 부활 기능으로 살아난 유닛이 있어야 보입니다. 일반 생산 유닛에는 안 뜹니다.

**TeamPlatter**
유닛 밑에 팀 색깔 플래터를 깔아주는 계열입니다. 보통 기본 비활성일 수 있고, 켜져 있으면 유닛 아래에 팀색 반투명 원/사각형이 보입니다.

**Ground AO Plates GL4**
건물 밑의 바닥 그림자/접지 AO plate입니다. 건물을 지었을 때 바닥에 납작한 그림자 텍스처처럼 깔리는 것. 지금 point-sprite 1차 복구에서는 원래처럼 지면에 딱 붙은 사각형이 아니라 카메라를 보는 proxy처럼 보일 수 있습니다.

**Ground AO Plates Features GL4**
잔해, wreck, heap 같은 feature 밑의 바닥 그림자/AO plate입니다. 전투 후 잔해가 생기거나 맵의 일부 feature에 납작한 어두운 텍스처가 깔리는 쪽이에요.

**Decals GL4 일부**
Decals 전체가 다 DPAU는 아니고, 로그상 작은 shader 쪽 하나가 DPAU/GS 실패군에 걸려 있었습니다. 바닥 자국, scorch, decal류 중 일부가 살아날 수 있지만, Decals 전체 복원은 별도 확인이 필요합니다.

지금 공통 NoGS adapter는 “정확한 최종 모양”보다 먼저 **위치/색/텍스처가 살아나는지** 보는 단계입니다. 그래서 게임에서 볼 때는 “안 뜨던 게 뜨는가”, “유닛/피처 위치를 따라가는가”, “큰 삼각형 같은 깨진 면이 없는가”를 먼저 보면 됩니다.

## 사용자 172

Selected Units GL4, Ally Selected Units
음 이게 원본 BAR와 동일하지 체크해줘. 안 예쁜게 이상하다.

## 답변 173

네, 그 느낌이 맞아요. 지금 `Selected Units GL4`와 `Ally Selected Units`는 “살아난 상태”이지 “원본 BAR와 동일한 미감”은 아닐 가능성이 큽니다. official과 현재 override를 바로 대조해볼게요.

## 답변 174

확인 결과: **원본 BAR와 동일하지 않습니다.**  
위젯 호출부는 official BAR 방식과 거의 같은데, 우리가 꽂은 공통 `DrawPrimitiveAtUnit.lua` NoGS adapter가 아직 **point-sprite 근사**라서 미감이 다를 수밖에 있어요.

차이의 핵심:

- Official BAR는 `GL.POINTS` 하나를 geometry shader가 **월드 좌표의 실제 도형**으로 확장합니다.
- 현재 우리 NoGS adapter는 `gl_PointSize + gl_PointCoord`로 **카메라를 향한 화면형 sprite**를 만듭니다.
- 그래서 선택 원/건물 사각형/비행기 삼각형이 지면에 딱 붙은 원본 느낌이 아니라, 화면에 붙은 도형처럼 보일 수 있습니다.

특히 두 위젯은 차이가 눈에 잘 띄는 쪽입니다.

**Selected Units GL4**
원본은:
- 이동 유닛: 지면 위 원형 ring
- 건물: 지면에 맞춘 모서리 깎인 직사각형
- 비행기: 유닛 방향에 맞춘 삼각형
- stencil 2-pass로 내부/외곽이 예쁘게 분리됨

현재는:
- screen-space point sprite라 지면 투영/회전/건물 비율이 덜 정확함
- `addRadius` 외곽 효과도 원본 GS 방식과 다름

**Ally Selected Units**
원본은 `useHexagons = true`라 아군 선택 표시는 사실상 **육각형/다각형 플래터** 느낌입니다.  
현재 adapter는 `numVertices > 5`를 원형 sprite처럼 처리해서, hexagon 느낌이 사라질 수 있습니다.

즉 “안 예쁜 게 이상하다”가 아니라, 지금 상태에서는 **안 예쁜 게 정상적인 의심**입니다. 이 둘은 공통 point-sprite adapter로 끝내면 안 되고, **Selected/Ally Selected 전용 NoGS mesh 복원**으로 가야 원본 BAR와 가까워집니다.

참고한 official:
- Selected Units GL4
- Ally Selected Units
- DrawPrimitiveAtUnit shader

## 사용자 175

그래 그렇게 해야겠지? 그리고 unit group number는 나오긴 하는데 상하와 좌우가 반전되서 나온다. 상하+좌우 모두 반전된 숫자.
TeamPlatter도 원본과 동일한지 체크 부탁해.
나머지 GL4 3개는 있다가 다시 볼게.

## 답변 176

네, 그렇게 가야 합니다. `Selected Units GL4`와 `Ally Selected Units`는 point-sprite 공통 복구로는 “뜨게 만들기”까지고, 원본 BAR 미감은 전용 NoGS mesh로 가야 맞아요. ಈಗ `Unit Group Number`의 양축 반전은 공통 DPAU UV 쪽 문제로 바로 잡을 수 있어 보여요.

## 답변 177

TeamPlatter도 같은 결론일 가능성이 높습니다. 원본은 유닛 밑의 지면/유닛 방향 기반 platter인데, 현재 공통 point-sprite adapter는 카메라 facing proxy라 완전히 같을 수 없습니다. 그래도 official과 현재 경로를 다시 대조하고, 지금 바로 고칠 수 있는 `Unit Group Number` UV 반전부터 잡겠습니다.

## 답변 178

`Unit Group Number`의 양축 반전은 `gl_PointCoord` 원점이 official GS의 quad UV 순서와 반대로 들어가는 문제로 보는 게 맞습니다. DPAU point-sprite adapter에서 textured sprite 좌표만 양축 보정하겠습니다. TeamPlatter는 텍스처가 아니라 색/형태 문제라 이 UV 보정과 별개예요.

## 답변 179

UV 보정은 아주 작게 넣었습니다. 이제 숫자/랭크/에너지처럼 텍스처를 쓰는 DPAU sprite가 정방향으로 나와야 합니다. syntax와 symlink 확인을 같이 돌릴게요.

## 답변 180

현재 로그 tail에는 관련 새 메시지가 잡히지 않았고, symlink와 Lua 문법은 정상입니다. 보고서에도 `Unit Group Number` 양축 UV 보정과 TeamPlatter 판정을 추가해두겠습니다.

## 답변 181

문서에는 “공통 point-sprite는 TeamPlatter 원본 동일 아님”을 분명히 남길게요. 이걸 남겨둬야 나중에 point-sprite 상태를 완성으로 착각하지 않습니다.

## 답변 182

기록까지 반영했습니다. 마지막으로 파일 상태만 짧게 확인하고 답을 정리할게요.

## 답변 183

맞아요, `Selected Units GL4` / `Ally Selected Units`는 전용 NoGS mesh로 가야 원본 BAR 느낌이 납니다. 지금 공통 point-sprite adapter는 위치 확인용에 가깝고, 예쁜 최종형은 아니에요.

`Unit Group Number`의 상하+좌우 반전은 방금 공통 DPAU adapter에서 고쳤습니다:
DrawPrimitiveAtUnit.lua

`gl_PointCoord`가 official GS quad UV와 양축 반대로 들어가서 `vec2(1.0) - gl_PointCoord`로 보정했습니다. `luac -p` 통과했고, symlink도 그대로 연결되어 있습니다. 리로드 후 숫자가 정방향인지 봐주세요.

TeamPlatter 체크 결과는 **원본 BAR와 동일하지 않습니다**. Official TeamPlatter도 DPAU 계열이라 원래는 GS가 유닛 점을 지면/월드 정렬된 원, 삼각형, 건물용 cornered rectangle로 확장합니다. 현재 공통 adapter는 화면을 향한 point-sprite라 위치/팀색 확인은 되지만, 원본의 지면 정렬/유닛 방향/건물 비율 미감은 재현하지 못합니다.

기록도 업데이트했습니다:
thread-06d-dpau-nogs-point-sprite-note.md

## 사용자 184

그래서 전부 수정했어?

## 답변 185

아니요. 전부 “최종 수정”은 아닙니다.

현재 상태는 이렇습니다.

- **Unit Stencil GL4**: 수정 완료, 정상 확인.
- **SSAO stencil 입력 경로**: 수정 완료, 에러 사라짐.
- **DPAU 공통 compile 실패**: 공통 NoGS adapter를 꽂아서 되살리는 단계까지 적용.
- **Unit Group Number**: 방금 상하+좌우 반전 UV 보정 적용. 리로드 후 확인 필요.
- **Selected Units GL4 / Ally Selected Units / TeamPlatter**: 아직 원본 BAR와 동일하게 수정한 상태는 아님. 지금은 point-sprite 근사라 안 예쁜 게 맞고, 전용 NoGS mesh 복원이 필요함.
- **나머지 GL4 3개**: 아직 안 봄. 사용자가 나중에 보자고 해서 보류.

즉 “뜨게 만든 것”과 “원본처럼 예쁘게 복원한 것”이 다릅니다. 지금 다음으로 해야 할 건 **Selected Units / Ally Selected / TeamPlatter를 공통 point-sprite에서 빼고, 원본 DPAU geometry shader가 하던 ground/world-aligned 도형 확장을 NoGS mesh 방식으로 복원하는 것**입니다.

## 사용자 186

Selected Units GL4 / Ally Selected Units / TeamPlatter: 수정 해줘.

## 답변 187

좋아요. 이제 “뜨게 하기” 단계가 아니라 원본 BAR 쪽 미감에 맞추는 단계로 갑니다. 세 개 모두 같은 DPAU family라, 공통 point-sprite adapter를 실제 world/ground-aligned NoGS mesh adapter로 올리는 방향이 가장 효율적이에요.

## 답변 188

핵심은 widget 3개를 각각 뜯는 게 아니라, 그 셋이 쓰는 공통 `DrawPrimitiveAtUnit.lua`를 point-sprite에서 “static mesh + instance VBO” 방식으로 바꾸는 겁니다. widget 호출부는 계속 official처럼 `GL.POINTS`를 호출하게 두고, 내부 VAO wrapper가 NoGS mesh draw로 변환하게 만들겠습니다.

## 답변 189

이제 실제 패치에 들어갑니다. 공통 DPAU include를 point-sprite shader에서 static mesh instancing shader로 바꾸고, `VAO:DrawArrays(GL.POINTS, usedElements)` 호출은 wrapper가 내부에서 `GL.TRIANGLES` instanced draw로 바꾸게 만들겠습니다.

## 답변 190

`bar-macos-port` 스킬을 써서 진행할게요. 이번 건은 공용 DPAU 경로를 건드리기 때문에, 먼저 현재 override 상태와 official BAR 쪽 호출 방식을 맞춰보고 바로 문법/로그까지 확인하겠습니다.

## 답변 191

공식 쪽을 다시 보니 세 위젯 모두 `DrawPrimitiveAtUnit.lua`가 만든 VBO/VAO를 `GL.POINTS`로 호출하고, official에서는 geometry shader가 그 한 점을 원/삼각형/코너 사각형으로 펼칩니다. macOS 쪽 수정은 그 공용 include 안에서 “점 하나를 메쉬 인스턴스로 펼치는” 방식으로 맞추는 게 제일 범위가 좁습니다.

## 답변 192

현재 override는 Lua 문법은 통과했습니다. 이제 문제는 “보이느냐”보다 “official GS가 만들던 평면 메쉬와 같은 좌표/UV/스텐실 흐름으로 가느냐”라서, 셰이더와 VAO wrapper 쪽을 좀 더 엄밀히 훑고 필요한 보정을 넣겠습니다.

## 답변 193

한 가지 중요한 차이가 있습니다. official은 실제 `UnitPieces` 모델 행렬에서 위치와 Y 회전을 가져오고 GS에서 strip을 emit합니다. 지금 override는 그걸 GS 없이 재현하려고 하는 상태인데, 세 위젯에서 실제로 필요한 것은 circle/triangle/corner-rect 세 가지라 그 셋을 먼저 맞추겠습니다.

## 답변 194

official 확인 결과, 세 위젯은 모두 개별 위젯 파일을 고치는 구조가 아니라 공용 `DrawPrimitiveAtUnit.lua`가 만드는 VAO만 바라봅니다. 그래서 위젯 세 개를 따로 패치하기보다, 공용 adapter가 `GL.POINTS` 호출을 받아 official의 GS strip 결과와 같은 삼각형 메쉬로 바꿔 그려야 합니다.

## 답변 195

여기서 고칠 핵심은 두 가지예요. 첫째, `numVertices=64/6/3/2`를 official GS와 같은 strip 순서에서 삼각형 리스트로 변환해야 하고, 둘째, 위젯이 여전히 `DrawArrays(GL_POINTS, usedElements)`만 호출해도 내부에서 그 인스턴스 수만큼 메쉬가 그려져야 합니다.

## 답변 196

메쉬 변환 자체는 이미 들어가 있고, Lua 문법도 지나갑니다. 다만 official과 차이가 나는 부분을 하나 발견했습니다: 지금 코드는 “확장된 꼭짓점” 기준으로 클리핑해서 화면 가장자리에서 찢긴 삼각형이 생길 수 있습니다. official은 “유닛 중심점”만 클리핑하므로 그쪽으로 맞추겠습니다.

## 답변 197

이제 파일 수정 들어갑니다. 변경은 `artifacts/thread-06d/dpau-nogs/LuaUI/Include/DrawPrimitiveAtUnit.lua` 하나에만 넣고, 위젯 세 개 파일은 그대로 둡니다.

## 답변 198

첫 보정은 들어갔습니다. 이제 Lua 문법, wrapper 서명, official 대비 남은 차이를 다시 체크해서 런타임에서 바로 터질 만한 부분을 잡겠습니다.

## 답변 199

문법 통과했고, wrapper 서명은 Recoil 문서의 `DrawArrays(mode, vertexCount, first, instanceCount, firstInstance)` 형태와 맞습니다. 다음은 런타임 로그에서 실제 shader compile/VAO 오류가 남는지 확인할 차례입니다.

## 답변 200

Recoil 쪽 VAO 문서와 구현도 확인했습니다. `AttachInstanceBuffer + DrawArrays(GL.TRIANGLES, shapeVertexCount, 0, instanceCount, firstInstance)` 조합 자체는 엔진이 지원하는 공식 형태라서, 이 경로는 CPU가 아니라 GPU 인스턴싱으로 처리됩니다.

## 답변 201

또 하나 확인할 점은 삼각형 winding입니다. official GS는 triangle strip으로 뿌리는데, 우리가 `GL.TRIANGLES`로 바꾸면 strip의 짝수/홀수 winding을 직접 맞춰줘야 합니다. 현재 변환은 그 규칙을 따라가지만, 관련 draw 함수의 culling 상태도 확인하고 있습니다.

## 사용자 202

skill, policy 전부 읽고 있지?

## 답변 203

응, 읽고 적용 중이에요. 정확히는 전체 파일을 무작정 다 긁는 방식이 아니라, 이번 작업에 해당하는 `bar-macos-port` 스킬의 핵심 규칙과 그래픽 룰을 열어서 확인했고, 사용자 지시도 같이 고정해서 보고 있습니다: 작업은 `BAR-AppleSilicon-App` 안, 기준은 GitHub official BAR/Recoil, 다른 로컬 경로는 사용하지 않기.

## 답변 204

방금 확인한 정책상 이번 패치의 기준은 “official GS 동작을 유지하되 GS만 제거”입니다. 그래서 지금은 위젯별 색/스타일을 다시 디자인하지 않고, official이 GS에서 만들던 strip 도형을 vertex shader + instanced mesh로 옮기는 쪽으로만 좁혀서 보고 있어요.

## 답변 205

좋은 질문 덕분에 하나 더 확인했습니다. Recoil 내부에서는 `drawPos.w`가 heading이라 임시 회전값으로 쓸 수는 있지만, official DPAU는 `UnitPieces`/transform 행렬에서 중심과 회전을 가져옵니다. 그래서 지금 보정은 한 단계 더 official에 맞춰서, 위치/회전도 official과 같은 경로로 되돌리겠습니다.

## 답변 206

지금 방금 넣은 official transform 보정은 의도는 맞는데, preprocessor 블록은 GLSL에서 엄격해서 바로 문법 확인하겠습니다. 이런 부분은 Lua 문법만으로는 안 잡히니 실제 셰이더 문자열도 눈으로 확인해야 합니다.

## 답변 207

Lua 문법은 계속 통과합니다. 셰이더 블록은 한 군데 더 봐야 해서 이어서 확인하고, `LuaShader.GetQuaternionDefs()` 치환도 같이 넣겠습니다.

## 답변 208

좋아요, 실제 GLSL에서 잡아야 할 오타 하나가 나왔습니다. 지금 바로 고칩니다: `ROTATE_CIRCLES` 분기를 Lua식/GLSL식처럼 쓴 부분을 preprocessor `#else`로 바꾸고, quaternion 정의 치환도 official 방식에 맞춰 넣겠습니다.

## 답변 209

이제 official transform 경로까지 맞춘 상태입니다. 문법은 통과했고, 예전 workspace 내부 로그에서는 이 세 위젯이 전부 GS `max_vertices` 때문에 실패하던 게 확인됩니다; 이번 override는 그 `geometry` 항목 자체를 만들지 않게 바꾼 패치입니다.

## 답변 210

보고서도 바로 갱신하겠습니다. 기존 문서는 “point-sprite 1차 어댑터” 상태로 되어 있어서, 지금 상태인 “NoGS Mesh 어댑터”로 바꿔 두어야 다음 판단이 흔들리지 않습니다.

## 답변 211

DPAU 노트는 새 상태로 바꿨습니다. 이어서 handoff 쪽의 한 줄 요약도 point-sprite에서 mesh adapter로 업데이트하겠습니다.

## 답변 212

문서 갱신까지 끝났고, 마지막으로 방어적인 작은 보정을 하나 넣겠습니다. `LuaShader.GetQuaternionDefs()`가 정상적으로 문자열을 주는 경로가 official/Recoil 쪽 기본이지만, 혹시 nil을 반환해도 Lua 쪽에서 먼저 터지지 않게 처리하겠습니다.

## 답변 213

이제 최종 확인 들어갑니다: Lua syntax, 셰이더 문자열의 핵심 분기, 문서 갱신 상태를 한 번에 확인하고 마무리할게요.

## 답변 214

수정했어요. `Selected Units GL4 / Ally Selected Units / TeamPlatter`는 셋 다 위젯 파일을 따로 고치는 게 아니라 공용 DrawPrimitiveAtUnit.lua 경로를 타서, 그 include를 point-sprite 진단형에서 official GS에 가까운 **GPU instanced mesh NoGS adapter**로 바꿨습니다.

핵심 변경:
- 위젯은 그대로 `DrawArrays(GL.POINTS, usedElements)` 호출.
- 내부 wrapper가 `GL.TRIANGLES` instanced draw로 변환.
- 위치/회전은 official처럼 `UnitPieces / GetModelWorldTransform` 경로 사용.
- 원/비행기 삼각형/건물 corner-rect를 official geometry shader strip 기반으로 재현.
- CPU는 static shape VBO 한 번 생성, 실제 per-unit 확장은 GPU vertex shader가 담당.

확인:
- `luac -p` 문법 검사는 통과했습니다.
- 기록도 DPAU note와 handoff에 갱신했습니다.
- 런타임은 `BAR.app`에서 위젯 reload 또는 match 재시작 후 확인 필요합니다. 볼 것은 예전 `maximum output vertices 〈개인·작업 식별자〉 GL_MAX_GEOMETRY_OUTPUT_VERTICES` 에러가 사라지는지, 그리고 선택 링/ally 선택 표시/TeamPlatter가 ground-aligned 형태로 나오는지입니다.

Official 기준으로 본 파일들:
official DPAU, official DPAU vertex shader, official DPAU geometry shader.

## 사용자 215

개별로 고치는게 낫지 않았을까 하는 생각도 드네 공용이라는게 위험할 수도 있나보다.

## 답변 216

맞아요, 그 걱정이 정확합니다. 공용 DPAU는 “한 번에 세 개를 살리는” 장점이 있지만, 동시에 Unit Group Number, Rank Icons, Energy Icons, Ground AO Plates 같은 다른 소비자까지 같은 렌더 경로를 타서 위험 반경이 넓어집니다.

## 답변 217

맞아. 이 경우엔 네 감각이 맞습니다.

Official BAR가 DPAU를 공용으로 둔 건 맞는데, 그건 **geometry shader 경로가 완성품**이기 때문이에요. 우리는 지금 GS를 NoGS로 대체하는 중이라 아직 모든 DPAU 소비자에 대해 시각 동등성이 검증된 상태가 아니고, 그래서 공용 include를 바꾸면 위험 반경이 커집니다.

내 추천은 이렇게 바꾸는 쪽이에요:

1. 지금 만든 NoGS mesh adapter는 살려둔다.
2. 하지만 공용 `DrawPrimitiveAtUnit.lua` 전체를 덮는 방식은 멈춘다.
3. `Selected Units GL4`, `Ally Selected Units`, `TeamPlatter` 세 위젯만 이 NoGS mesh adapter를 쓰게 좁힌다.
4. 나머지 DPAU 소비자들은 나중에 하나씩 확인한다.

즉 “공용 알고리즘은 재사용하되, 적용 범위는 개별 위젯으로 제한”하는 방식이 제일 안전합니다.  
지금 상태는 너무 넓게 먹히는 방향이라, 여기서 바로 범위 줄이는 쪽으로 정리하는 게 좋겠습니다.

## 사용자 218

그래 그렇게 하자. 나머지도 지금과 통일된 정책으로 가자. 일단 Unit Group Number /Selected Units GL4 / Ally Selected Units / TeamPlatter 정상 같아 보인다.

## 답변 219

좋아요, 그 정책으로 정리하겠습니다. 지금 정상으로 보인 네 소비자만 NoGS mesh 어댑터를 쓰게 좁히고, 공용 include override는 더 이상 전체 DPAU 소비자에게 먹히지 않도록 빼겠습니다.

## 답변 220

`bar-macos-port` 핵심 규칙 다시 확인했습니다. 범위 축소는 workspace 안 artifact에서 만들고, 실제 BAR runtime에 먹이는 symlink만 user-data 쪽을 만져야 합니다. 그 경로는 `〈로컬 파일〉`이고, 지금 활성 override를 걷어내거나 새 scoped override를 연결하기 위해서만 접근하겠습니다.

## 답변 221

먼저 네 위젯의 실제 파일명과 현재 override 연결 상태를 확인하겠습니다. 여기서 목표는 “공용 include 파일명은 official로 되돌리고, scoped include 이름만 우리가 쓰는 것”입니다.

## 답변 222

현재 user-data에는 공용 `LuaUI/Include/DrawPrimitiveAtUnit.lua` symlink만 걸려 있고, 위젯별 override는 아직 없습니다. 이제 official 위젯 네 개를 workspace artifact로 복사해서 include 줄만 scoped 파일명으로 바꿔 연결하겠습니다.

## 답변 223

수정 들어갑니다. artifact 안에는 `DrawPrimitiveAtUnit_NoGS_Mesh.lua`라는 scoped include를 두고, 네 위젯만 그 파일을 include하도록 official 위젯 복사본을 최소 변경하겠습니다.

## 답변 224

디렉터리 준비됐습니다. 이제 official GitHub의 네 위젯을 받아오고, 우리가 만든 NoGS mesh include는 scoped 이름으로 복사합니다.

## 답변 225

세 위젯과 include 복사가 끝났습니다. 이어서 Unit Group Number official 파일을 받아오고, 네 위젯의 include 파일명만 바꿉니다.

## 답변 226

이제 수동 수정은 작은 include 경로 변경뿐입니다. 네 파일 모두 `DrawPrimitiveAtUnit.lua` 대신 scoped `DrawPrimitiveAtUnit_NoGS_Mesh.lua`를 include하게 바꿉니다.

## 답변 227

scoped artifact는 만들어졌습니다. 이제 활성 runtime 연결을 바꿉니다: 공용 `DrawPrimitiveAtUnit.lua` symlink는 제거하고, scoped include와 네 위젯 symlink만 user-data에 연결하겠습니다.

## 답변 228

검증상 scoped 파일 다섯 개는 Lua 문법 통과했습니다. user-data 쪽은 현재 공용 include symlink만 존재하고 위젯 override는 없으니, 이제 그 하나를 제거하고 새 scoped symlink 다섯 개를 겁니다.

## 답변 229

공용 DPAU override symlink는 제거했습니다. 이제 scoped include와 네 위젯만 연결합니다.

## 사용자 230

통일된 정책이라는 건,  Unit Group Number /Selected Units GL4 / Ally Selected Units / TeamPlatter 이걸 처리한 것과 동일하게 하라는거야. skill과 policy 이야기가 아니라.

## 답변 231

맞아, 내가 “policy”라는 말을 너무 넓게 받아썼네요. 여기서 말한 통일된 정책은 작업 방식: **official 위젯을 기준으로 두고, 공용 전체 override가 아니라 정상 확인된 소비자만 scoped NoGS 경로로 좁혀 적용한다**는 뜻으로 정리하겠습니다.

## 답변 232

Unit Group Number symlink까지 연결했습니다. 이제 공용 DPAU override가 사라졌는지, scoped include와 네 위젯만 연결됐는지 확인하겠습니다.

## 답변 233

확인됐습니다. 이제 공용 `DrawPrimitiveAtUnit.lua`는 user-data에서 빠졌고, scoped include와 네 위젯만 연결되어 있습니다. 문서도 이 작업 방식으로 다시 정리하겠습니다.

## 답변 234

문서에는 네가 말한 의미 그대로 적겠습니다. “skill/policy”가 아니라, 앞으로의 DPAU 처리 방식: **정상 확인된 소비자만 scoped include로 살리고, 공용 include는 덮지 않는다** 입니다.

## 답변 235

문서 수정 들어갑니다. `Active user-data symlink`가 아직 옛 공용 include 상태로 적혀 있어서, 실제 scoped 연결 상태와 맞추겠습니다.

## 답변 236

DPAU 노트는 새 작업 방식으로 정리했습니다. handoff 요약도 “공용 mesh adapter”가 아니라 “scoped consumer adapter”로 바꿔 두겠습니다.

## 답변 237

마지막으로 링크 상태와 문법, 문서 반영을 한 번 더 확인하겠습니다. 여기서 통과하면 “네 개만 scoped, 나머지는 아직 untouched” 상태가 됩니다.

## 답변 238

검증 통과했습니다. 문서에 옛 `dpau-nogs` 문법검사 항목이 남아 있어서, active와 legacy가 헷갈리지 않게 문구만 정리하고 마무리하겠습니다.

## 답변 239

정리 완료했습니다. 이제 네 개 scoped consumer만 NoGS mesh를 쓰고, 나머지 DPAU 소비자는 다음에 각각 확인한 뒤 같은 방식으로 넘기는 상태입니다.

## 답변 240

맞아, 내가 그 표현을 너무 넓게 받았어. 네가 말한 “통일된 정책”은 앞으로 DPAU 계열을 다룰 때의 작업 방식이고, 지금 이렇게 정리해뒀습니다.

공용 `LuaUI/Include/DrawPrimitiveAtUnit.lua` user-data override는 제거했습니다. 대신 정상 확인된 네 개만 scoped 경로를 탑니다:

- `Unit Group Number`
- `Selected Units GL4`
- `Ally Selected Units`
- `TeamPlatter`

새 구조는 DrawPrimitiveAtUnit_NoGS_Mesh.lua를 만들고, 네 official 위젯 복사본에서 include 한 줄만 그 scoped 파일로 바꾼 형태입니다. 나머지 DPAU 소비자는 아직 건드리지 않습니다. 다음 DPAU 항목도 이 방식으로, 게임에서 하나씩 확인한 뒤 scoped로 넘기는 식으로 가면 됩니다.

검증:
- scoped include + 네 위젯 `luac -p` 통과
- user-data 공용 `DrawPrimitiveAtUnit.lua` symlink 제거 확인
- scoped include + 네 위젯 symlink 연결 확인
- 문서 갱신: DPAU note, handoff

## 사용자 241

나머지 체크하거나 수정해야될 것들은 뭐가 있지?

## 답변 242

남은 항목을 DPAU 소비자 기준으로 정리해볼게요. 지금은 “네 개 정상 확인 → scoped 적용” 상태라, 다음 목록도 같은 방식으로 하나씩 확인해서 정상/수정/보류로 분류하면 됩니다.

## 답변 243

리스트를 보니 remaining DPAU는 생각보다 성격이 갈립니다. 같은 scoped 방식으로 처리하되, 아이콘류처럼 위험이 낮은 것부터 보고, Ground AO Plates처럼 `POST_GEOMETRY`나 depth/ground pass가 얽힌 것은 뒤로 미루는 게 좋아 보입니다.

## 답변 244

남은 건 크게 두 묶음이에요.

**DPAU 남은 소비자**
우리가 방금 처리한 네 개와 같은 방식으로 갈 후보:

1. 아이콘/빌보드 계열, 먼저 보기 좋음
`gui_unit_energy_icons.lua`, `gui_unit_wait_icons.lua`, `gui_unit_firestate_icons.lua`, `gui_unit_repeat_icon.lua`, `gui_unit_idlebuilder_icons.lua`, `gui_rank_icons_gl4.lua`

2. 단순 플레이트/표식 계열
`gui_resurrection_halos_gl4.lua`, `gui_enemy_spotter.lua`, `api_unit_tracker_gl4.lua`

3. 조심해야 하는 계열
`gui_flanking_icons.lua`: 회전값을 `POST_ANIM`으로 넘겨서 확인 필요.  
`gui_ground_ao_plates_gl4.lua`, `gui_ground_ao_plates_features_gl4.lua`: `POST_GEOMETRY`, `FULL_ROTATION`, depth/glow 전달이 얽혀 있어서 단순 include 교체만으로 끝날 가능성이 낮음.

4. 제외/후순위
`test_DPAT.lua`, `test_dpat_minimal_example.lua`, `api_unit_tracker_tester_gl4.lua`는 테스트/개발용 성격이라 실제 게임 체감 복원 우선순위는 낮습니다.

**DPAU 밖의 그래픽 남은 큰 항목**
로그 기준으로 아직 별도 family로 봐야 할 것들:

- `Health Bars Shader GL4`: DPAU가 아니라 별도 GS 계열일 가능성이 큼.
- `Decals GL4`: 별도 GS replacement 필요.
- `Map Extension Shader2`: 별도 map/terrain extension 계열.
- `Ground AO Plates`: DPAU를 쓰긴 하지만 효과 성격상 별도 검증 묶음으로 빼는 게 안전.

추천 순서는 다음이에요:  
먼저 아이콘/빌보드 계열 6개를 하나씩 scoped로 붙여서 확인하고, 그다음 `ResurrectionHalos`, `EnemySpotter`, `UnitTracker`. `Ground AO Plates`는 마지막에 따로 잡는 게 좋겠습니다.

## 사용자 245

그려 halo는 처리한 줄 알았더니 아니었네. 1,2 처리하고 3번 처리하고, 4번은 뭐지?

## 답변 246

`bar-macos-port` 기준으로 계속 가겠습니다. 여기서 4번은 실제 게임 복원 대상이라기보다 `test_DPAT.lua`, `test_dpat_minimal_example.lua`, `api_unit_tracker_tester_gl4.lua` 같은 테스트/개발용 위젯이라 지금 순서에서는 제외/후순위라는 뜻이에요.

## 답변 247

이제 네가 말한 순서대로 1, 2를 먼저 scoped로 옮기고, 그 다음 3번 후보까지 같은 방식으로 붙여보겠습니다. 핵심은 공용 include는 계속 건드리지 않고, official 위젯 복사본의 include 한 줄만 `DrawPrimitiveAtUnit_NoGS_Mesh.lua`로 바꾸는 방식입니다.

## 답변 248

참고로 `BAR` user-data 쪽을 만지는 이유는 런타임에서 해당 위젯 override가 실제로 로드되게 하기 위해서입니다. 작업 산출물 자체는 계속 `artifacts/thread-06d/dpau-nogs-scoped` 안에 둡니다.

## 답변 249

1번 아이콘 계열 일부를 official에서 받아왔습니다. 나머지 1번과 2번 후보도 이어서 받겠습니다.

## 답변 250

2번까지 대부분 들어왔고, 이제 2번의 `api_unit_tracker_gl4`와 3번 후보 세 개를 official에서 받아옵니다.

## 답변 251

후보 파일들은 모두 official에서 받아왔습니다. 이제 실제 변경은 각 파일의 `DrawPrimitiveAtUnit.lua` include 한 줄만 scoped include로 바꾸겠습니다.

## 답변 252

include 전환은 끝났습니다. 이제 이 후보들이 Lua 문법상 안전한지 먼저 확인하고, 그 다음 user-data symlink를 추가하겠습니다.

## 답변 253

Lua 문법은 전부 통과했습니다. user-data에는 기존 네 개는 유지하고, 새 후보들 symlink만 추가합니다. 공용 `DrawPrimitiveAtUnit.lua`는 계속 비워둡니다.

## 답변 254

새 후보들의 기존 user-data override는 없었습니다. 이제 symlink를 추가하겠습니다.

## 답변 255

symlink 추가가 끝났습니다. 이제 전체 active DPAU scoped 목록, 공용 include 비활성 상태, 문법을 다시 확인하고 문서에 남기겠습니다.

## 답변 256

검증 중에 하나 더 보정할 지점을 찾았습니다. 이제 3번까지 scoped로 넣었기 때문에, official `POST_GEOMETRY` snippet을 완전히 무시하면 `Wait Icons`나 `Ground AO Plates`에서 depth/glow 전달이 빠질 수 있어요. mesh adapter 안에 official geometry-stage snippet 호환 레이어를 추가하겠습니다.

## 답변 257

호환 레이어를 넣었습니다. `POST_GEOMETRY`가 쓰는 `dataIn[0].v_parameters` 같은 official geometry-stage 이름도 vertex-stage mesh adapter 안에서 읽을 수 있게 맞췄습니다. 이제 다시 문법과 active 링크를 확인합니다.

## 답변 258

정적 검증은 통과했습니다. 문서에는 “초기 4개는 정상 확인됨, 새로 붙인 1/2/3 후보는 runtime 확인 대기”로 구분해서 남기겠습니다.

## 답변 259

문서 갱신 중 한 문구가 부정확해서 바로 고칩니다. 새로 붙인 것들은 “확인 완료”가 아니라 “runtime 확인 대기”니까 active scoped 목록이라고 표현하는 게 맞습니다.

## 답변 260

handoff 요약도 같은 구분으로 업데이트하겠습니다.

## 답변 261

마지막 확인만 하고 마무리합니다. 특히 공용 include가 계속 비활성인지, 새 scoped 후보들이 모두 문법 통과했는지 다시 보겠습니다.

## 답변 262

handoff의 본문은 갱신됐는데 상단 `Updated`가 예전 값이라, 기록용 타임스탬프만 맞춰두겠습니다.

## 답변 263

상단 시간만 현재 KST 기준으로 맞춥니다.

## 답변 264

정리와 검증 모두 끝났습니다. 4번은 제외 상태로 기록했고, 1/2/3은 scoped로 연결되어 런타임 체크 대기 상태입니다.

## 답변 265

4번은 실제 게임 복원 우선순위가 낮은 테스트/개발용 위젯들이었어요:

- `test_DPAT.lua`
- `test_dpat_minimal_example.lua`
- `api_unit_tracker_tester_gl4.lua`

그래서 지금은 제외로 기록했습니다.

처리한 것:
- 1번 아이콘/빌보드 계열 scoped 연결
- 2번 halo/marker 계열 scoped 연결
- 3번 cautious 계열도 scoped 연결
- `POST_GEOMETRY` 호환 레이어 추가해서 `Wait Icons`, `Ground AO Plates` 쪽 depth/glow snippet도 먹을 수 있게 보정
- 공용 `DrawPrimitiveAtUnit.lua` override는 계속 제거 상태 유지

검증:
- scoped include + 모든 scoped 위젯 `luac -p` 통과
- user-data 공용 `DrawPrimitiveAtUnit.lua` 없음 확인
- 새 symlink 연결 확인
- 문서 갱신 완료: DPAU note, handoff

이제 게임에서 체크할 때는 halo 포함해서 새로 추가된 애들이 기존 GS 에러 없이 뜨는지 보면 됩니다. 특히 `Ground AO Plates`는 3번 cautious라 시각이 이상하면 따로 잡아야 합니다.

## 사용자 266

그러니깐 저 4번은 뭘 담당하냐고 그리고 1,2,3 내가 뭘 확인하면될까

## 답변 267

맞아, 내가 “테스트/개발용”이라고만 말해서 너무 뭉뚱그렸네요. 4번이 실제로 뭘 담당하는지 파일 기준으로 짧게 확인해서, 1/2/3 체크 포인트까지 게임 안에서 볼 수 있는 식으로 정리해줄게요.

## 답변 268

맞아. 4번 설명이 빠졌네.

**4번이 담당하는 것**
4번은 실제 플레이 UI라기보다 DPAU 개발/테스트용입니다.

- `test_DPAT.lua`: 모든 유닛에 DPAU 도형을 그려서 원/삼각형/건물 코너 사각형이 제대로 나오는지 보는 테스트 위젯. 기본 `enabled = false`.
- `test_dpat_minimal_example.lua`: 위 테스트의 최소 예제판. DPAU 사용법 샘플.
- `api_unit_tracker_tester_gl4.lua`: visible unit add/remove/change 이벤트를 찍고, visible unit tracker용 도형을 그려보는 테스트 위젯. 로그도 찍습니다.

즉 4번은 “게임에서 원래 보이는 효과”가 아니라, DPAU API/렌더링 테스트 장비에 가까워요. 그래서 지금은 안 켜는 게 맞습니다.

**1번에서 확인할 것**
아이콘/빌보드류입니다. 유닛 위에 붙는 작은 아이콘들이 정상인지 보면 돼요.

- 에너지 아이콘
- wait 아이콘
- hold fire / return fire 아이콘
- repeat 아이콘
- idle builder 아이콘
- rank 아이콘

체크 포인트:
- 아이콘이 상하/좌우 반전되지 않는지
- 유닛 머리 위나 지정 위치에 붙는지
- 화면을 돌려도 크기/방향이 이상하게 깨지지 않는지
- 거대한 사각형, 검은 박스, 늘어진 삼각형이 안 생기는지
- 투명도/깜빡임/숨김 상태가 대충 자연스러운지

**2번에서 확인할 것**
halo/marker/단순 platter류입니다.

- Resurrection Halos
- Enemy Spotter
- API Unit Tracker GL4

체크 포인트:
- halo가 원형/플레이트 형태로 정상 위치에 뜨는지
- enemy marker가 유닛 위치와 맞는지
- 팀색/투명도가 이상하게 물들지 않는지
- 선택 링처럼 지형 위에 안정적으로 붙는지
- 카메라 각도 바꿀 때 도형이 찢기거나 한쪽으로 날아가지 않는지

**3번에서 확인할 것**
주의해서 봐야 하는 애들입니다.

- Flanking Icons
- Ground AO Plates
- Ground AO Plates Features

체크 포인트:
- `Flanking Icons`: 방향/회전이 맞는지. 특히 아이콘이 뒤집히거나 반대 방향을 가리키는지.
- `Ground AO Plates`: 유닛 아래 그림자/글로우판처럼 보여야 함. 공중에 뜨거나 유닛 위를 덮으면 문제.
- `Ground AO Plates Features`: 돌/나무/잔해 같은 feature 쪽 plate가 자연스러운지. 검은 사각형이나 과한 밝기/색 번짐이 있으면 문제.

가장 좋은 확인 순서는 1번 → 2번 → 3번입니다. 3번은 이상할 가능성이 제일 높고, 특히 Ground AO 쪽은 따로 다시 잡을 수도 있어요.

## 사용자 269

그래 그럼 1,2,3 수정하자

## 답변 270

좋아, 1/2/3은 이미 scoped로 연결해둔 상태니까 이제 “진짜 수정” 관점에서 한 번 더 다듬겠습니다. 특히 1번 아이콘류와 3번 Ground AO는 `POST_GEOMETRY`, billboard, quad/texture 경로가 섞여 있어서 정적 점검으로 잡을 수 있는 부분을 먼저 보정할게요.

## 답변 271

우선 수정 기준은 계속 “공용 include 전체 교체 금지, scoped consumer별 official 위젯 복사 + include 한 줄 변경”입니다. 지금은 scoped adapter 자체가 1/2/3의 특수 shader snippet을 제대로 받아주는지 확인하는 단계입니다.

## 답변 272

정적 점검에서 실제 보정 포인트가 몇 개 나왔습니다. `api_unit_tracker_gl4`의 `numVertices` 형태, Ground AO의 quad-only 설정, Flanking의 회전 snippet이 adapter와 맞는지 확인하고 필요한 부분만 고치겠습니다.

## 답변 273

1차 검토 결과, 1/2/3은 대부분 adapter가 이미 커버합니다. 다만 Ground AO 계열은 `POST_GEOMETRY`로 넘기던 값을 fragment shader에서 쓰기 때문에 방금 넣은 호환 레이어가 핵심이고, Flanking은 `POST_ANIM`에서 회전값을 덮어쓰는 경로라 그 부분을 유지해야 합니다.

## 답변 274

하나 더 중요한 확인점이 있어요. Feature용 Ground AO도 같은 `DrawPrimitiveAtUnit`을 타는데, official vertex shader가 unit/feature 공통 object uniform을 어떻게 체크하는지 다시 봅니다. 여기서 우리가 임의로 unit-only 판정을 넣었다면 feature plate가 사라질 수 있습니다.

## 답변 275

정리하면 코드 관점에서는 1/2/3이 이미 scoped NoGS 경로에 올라가 있고, 방금 두 번째 정적 점검에서도 추가로 깨질 만한 설정은 안 보입니다. 그래도 작업 기록이 “체크 대기”로만 남아 있으니, 지금 상태를 “1/2/3 수정 적용 완료, 런타임 시각 검증 대기”로 명확히 갱신하겠습니다.

## 답변 276

문서에 “적용 완료 + 런타임 검증 대기” 상태를 반영했습니다. 마지막으로 scoped 파일 전체 문법과 링크 상태만 다시 확인하고 끝낼게요.

## 답변 277

좋아, 1/2/3은 수정 적용 상태로 정리해뒀습니다.

한 일:
- Group 1 아이콘류, Group 2 halo/marker류, Group 3 cautious류 모두 scoped `DrawPrimitiveAtUnit_NoGS_Mesh.lua` 경로에 연결
- 공용 `DrawPrimitiveAtUnit.lua` override는 계속 비활성
- `POST_GEOMETRY` 호환 shim은 유지해서 Ground AO / Wait Icons 쪽 snippet이 작동하게 둠
- Flanking의 `v_rotationY = parameters.y` 회전 override도 adapter 경로에서 유지 확인
- 문서에 “1/2/3 scoped fixes applied”로 반영

검증:
- scoped include + scoped 위젯 전체 `luac -p` 통과
- user-data 공용 `DrawPrimitiveAtUnit.lua` 없음 확인
- scoped include symlink 정상 확인

이제 게임에서 보면 됩니다. 특히 먼저 아이콘류가 뒤집히거나 검은 사각형으로 나오지 않는지 보고, halo가 정상 위치/크기로 뜨는지 본 다음, 마지막으로 Ground AO가 과하게 덮거나 깨지는지 보면 돼요.

## 사용자 278

API Unit Tracker GL4 이건 뭐야? Ground AO Plates: 유닛 아래 그림자/글로우판처럼 보여야 함. 이건 무슨말이야? 그림자 있잖아? 에너지 아이콘 wait 아이콘 hold fire / return fire 아이콘 repeat 아이콘 이것들도 궁금하네

## 답변 279

좋은 질문이에요. 이건 이름만 보면 전부 그래픽 효과처럼 보이는데, 실제로는 “항상 보이는 UI”와 “내부 API/보조 위젯”이 섞여 있어서 헷갈릴 수 있습니다. 파일 기준으로 역할을 딱 나눠서 설명할게요.

## 답변 280

완료했어. 1, 2, 3번은 전부 같은 방식으로 scoped NoGS 경로에 올렸습니다.

처리한 범위:
- 1번 아이콘류: energy, wait, hold fire, return fire, repeat, idle builder, rank icons
- 2번 marker/halo류: resurrection halos, enemy spotter, API Unit Tracker GL4
- 3번 cautious류: flanking icons, ground AO plates, ground AO plates features

추가로 고친 부분:
- `POST_GEOMETRY` 호환 shim 유지/확인: wait icon, ground AO처럼 geometry shader 단계에서 넘기던 depth/glow 값을 NoGS mesh adapter에서도 받게 함.
- Flanking icon의 `v_rotationY = parameters.y` 회전 override가 adapter에서 살아있도록 확인.
- 공용 `DrawPrimitiveAtUnit.lua` override는 계속 제거 상태.

검증:
- scoped include + scoped 위젯 전체 `luac -p` 통과
- user-data 공용 `DrawPrimitiveAtUnit.lua` 없음 확인
- scoped include symlink 정상 확인
- 문서 갱신 완료

이제 게임에서는 1번 아이콘류부터 보고, halo/marker 보고, 마지막에 Ground AO/Flanking을 보면 됩니다. Ground AO가 제일 의심 지점이에요.

## 사용자 281

API Unit Tracker GL4 이건 뭐야? Ground AO Plates: 유닛 아래 그림자/글로우판처럼 보여야 함. 이건 무슨말이야? 그림자 있잖아? 에너지 아이콘 wait 아이콘 hold fire / return fire 아이콘 repeat 아이콘 이것들도 궁금하네
이게 무슨 역할들을 하는지 알아야지

## 답변 282

맞아. 역할을 알아야 제대로 볼 수 있지.

**API Unit Tracker GL4**
이건 거의 “보이는 효과”가 아니라 **다른 GL4 위젯들이 쓰는 내부 추적 API**예요.

역할:
- 현재 보이는 유닛 목록
- 아군 유닛 목록
- 유닛 추가/제거/시야 진입/시야 이탈 이벤트

이걸 정리해서 다른 위젯에게 넘깁니다. 기본값으로는 `debugdrawvisible = false`라서 화면에 뭔가를 그리지 않습니다. 그래서 네가 볼 것은 “무슨 그래픽이 보이나”가 아니라, 이 위젯 때문에 에러가 안 나고 다른 유닛 기반 GL4 위젯들이 정상 동작하는지예요.

**Ground AO Plates**
이건 진짜 그림자랑 다른 겁니다.

엔진 그림자:
- 빛 방향에 따라 생기는 실제 shadow
- 유닛/건물이 지형에 드리우는 그림자

Ground AO Plate:
- 건물/오브젝트 밑에 깔리는 **바닥 접촉 음영 decal**
- “이 건물이 땅에 붙어 있다”는 느낌을 주는 어두운 판/텍스처
- 보통 건물 footprint 아래에 부드럽게 깔림
- 그림자가 켜져 있어도 별도로 존재할 수 있음

그러니까 확인할 때는 건물 아래에 이상한 검은 네모가 뜨는지, 바닥에 자연스럽게 붙는지, 너무 밝거나 색이 번지는지 보면 됩니다.

**Energy Icon**
에너지 부족 경고 아이콘입니다.

역할:
- 에너지를 많이 먹는 무기/건물/유닛이 있는데 팀 에너지가 부족하면
- 해당 유닛 위에 에너지 부족 표시를 띄움

확인:
- 에너지 부족 상황에서 유닛 위에 작은 아이콘이 떠야 함
- 평소에는 안 보일 수 있음

**Wait Icon**
대기 명령 아이콘입니다.

역할:
- 유닛이 wait/pause 상태거나 대기 명령을 받고 있으면
- 유닛 위에 wait 아이콘 애니메이션을 띄움

확인:
- wait 명령을 걸었을 때 유닛 위에 표시
- 명령이 풀리면 사라져야 함

**Hold Fire / Return Fire Icons**
사격 상태 표시입니다.

역할:
- `Hold Fire`: 발포 금지 상태인 유닛 위에 표시
- `Return Fire`: 반격만 하는 상태인 유닛 위에 표시

확인:
- 유닛의 fire state를 바꾸면 해당 아이콘이 유닛 위에 떠야 함
- 기본 `Fire at Will` 상태에서는 보통 안 떠야 함

**Repeat Icon**
반복 명령 표시입니다.

역할:
- 공장이나 반복 가능한 명령을 가진 유닛에서 repeat가 켜져 있으면
- repeat 아이콘을 유닛 위에 표시

확인:
- 공장 repeat 켰을 때 표시
- repeat 끄면 사라져야 함

한 줄로 정리하면:  
`API Unit Tracker`는 내부 추적기, `Ground AO Plates`는 건물/feature 아래 접촉 음영, 나머지 아이콘들은 특정 유닛 상태를 머리 위에 띄워주는 상태 표시입니다.

## 사용자 283

빌드 아이콘에서 진행도 표시해주는게 제대로 동작 안하는 걸로 보이네

## 답변 284

좋아, 이건 DPAU 아이콘류와 다른 계열일 가능성이 큽니다. 스크린샷상 빌드/생산 아이콘 내부의 진행도 또는 큐 상태 표시라서, 먼저 official 위젯에서 어느 파일이 이 UI를 그리는지 찾고 현재 우리 override가 영향을 주는지 확인하겠습니다.

## 답변 285

스킬 기준도 다시 확인했습니다. 지금부터는 기존 DPAU 작업과 섞지 않고, 빌드 아이콘/큐 UI 계열을 별도 소유자로 찾아서 좁게 보겠습니다.

## 답변 286

맞아. 이건 “뭐가 보여야 정상인지”를 알아야 게임 안에서 판단할 수 있어.

**API Unit Tracker GL4**
이건 화면에 예쁘게 뭔가 그리는 위젯이 아니라, 다른 GL4 위젯들이 쓰는 내부 추적기야.  
역할은 “현재 보이는 유닛 / 아군 유닛 목록”을 관리하고, `VisibleUnitAdded`, `VisibleUnitRemoved`, `AlliedUnitAdded` 같은 이벤트를 다른 위젯에 뿌려주는 것.

그래서 정상 확인은 시각 효과가 아니라:

- 관련 위젯들이 유닛 등장/사라짐에 맞춰 정상 갱신되는지
- 콘솔에 shader/〈별도 프로젝트〉가 안 뜨는지
- debug draw를 일부러 켜지 않는 한 화면에 직접 보이는 게 없어야 함

**Ground AO Plates**
내가 전에 “그림자/글로우판”이라고 말한 건 좀 뭉뚱그린 표현이고, 정확히는 “건물/일부 오브젝트 밑에 깔리는 접촉 음영 decal”에 가까워.  
엔진의 실시간 그림자랑 별개야. 이미 그림자가 있어도, 이건 건물 발밑이 바닥에 붙어 보이게 하는 어두운 판/자국 같은 역할을 해.

확인 포인트:

- 건물 바닥 아래에 부드러운 어두운 footprint가 보이는지
- 검은 사각형 통째로 깨져 보이지 않는지
- 카메라 각도에 따라 빨간/녹색/깨진 삼각형이 튀지 않는지
- 건물 크기와 회전에 맞게 decal이 따라가는지

`Ground AO Plates Features`는 같은 개념인데 유닛/건물이 아니라 feature, wreck, map object 쪽에 붙는 판이야.

**Energy Icon**
에너지 부족 상태를 알려주는 아이콘이야.  
에너지를 먹는 유닛/건물/무기가 있는데 팀 에너지가 부족하거나 stall 상태면 위에 표시되는 경고성 아이콘.

확인하려면 일부러 에너지를 부족하게 만들었을 때 관련 유닛 위에 아이콘이 떠야 하고, 에너지 상황이 회복되면 사라져야 해.

**Wait Icon**
`Wait` 명령이 걸린 유닛 위에 뜨는 대기/일시정지 아이콘이야.  
유닛에 wait 명령을 주면 보여야 하고, wait를 해제하면 사라져야 해.

**Hold Fire / Return Fire Icon**
유닛의 fire state 표시야.

- Hold Fire 상태면 hold fire 아이콘
- Return Fire 상태면 return fire 아이콘
- Fire at Will은 보통 기본 상태라 아이콘이 안 보이는 쪽이 자연스러움

즉 전투 상태 버튼을 바꿨을 때 유닛 위 아이콘이 같이 바뀌는지 보면 돼.

**Repeat Icon**
반복 명령이 켜진 유닛/공장 위에 뜨는 아이콘이야.  
특히 공장 repeat 켜고 끌 때 확인하기 좋아. 켜면 repeat 아이콘, 끄면 사라짐.

추가로 우리가 같은 계열에서 손본 것들은 이런 성격이야:

- `Idle Builder Icons`: 놀고 있는 건설 유닛 표시
- `Rank Icons GL4`: 베테랑/랭크 표시
- `Resurrection Halos`: 부활된 유닛에 halo 표시
- `Flanking Icons`: 특정 유닛의 방향/측면 관련 표시
- `Enemy Spotter`: 적 감지/표식 계열 표시

핵심은 이거야:  
`API Unit Tracker`는 기반 API라 직접 볼 게 거의 없고, 나머지는 “특정 상태가 되었을 때 유닛 위나 아래에 뜨는 상태표시/판”들이야. 지금처럼 하나씩 조건을 만들어서 켜지는지, 깨진 삼각형/검은 박스/반전/위치 이탈이 없는지를 보면 된다.

## 사용자 287

진행도가 따로 놀아

## 답변 288

bar-macos-port 스킬을 다시 열고, 이번에는 BuildMenu/FlowUI 진행도 경로를 좁혀볼게요. 증상이 “진행도만 아이콘과 따로 논다”라서 DPAU보다는 FlowUI의 progress 렌더 경로가 유력해 보여요.

## 사용자 289

wait, hold, return, repeat, energy 정상 작동 중

## 답변 290

좋아요, 그 다섯 아이콘은 정상으로 확정해두면 됩니다. 이제 빌드 아이콘의 진행도만 별도 경로로 보고, 로컬 `bar-applesilicon-app` 안의 위젯과 official BAR의 같은 파일을 맞춰보겠습니다.

## 답변 291

진행도는 빌드 메뉴가 `RectRoundProgress`를 호출하고, 실제 그리기는 `FlowUI`가 담당하는 구조입니다. 먼저 official 기준과 현재 적용 중인 override가 어디인지 분리해서 볼게요.

## 답변 292

빌드 진행도는 Lua 쪽 데이터 계산과 GL4 FlowUI의 progress 도형 생성이 둘 다 관여합니다. 지금 증상은 숫자/아이콘은 맞는데 progress만 위치나 방향이 어긋나는 케이스라, `gui_buildmenu.lua`의 좌표 전달과 `flowui_gl4.lua`의 progress geometry를 같이 봐야 합니다.

## 답변 293

중요한 단서가 하나 나왔어요: `BuildMenu`는 진행도 자체를 직접 그리지 않고, `FlowUI.Draw.RectRoundProgress`를 호출합니다. official에는 legacy `gui_flowui.lua` 구현도 있고, mac 쪽은 GL4 `flowui_gl4.lua` 구현을 타는 것으로 보이는데, 둘의 좌표 기준이 다르면 “따로 노는” 현상이 딱 나옵니다.

## 답변 294

또 하나: `RectRoundProgress`의 official legacy 구현은 CPU가 삼각형 fan 좌표를 계산해서 `gl.Shape`로 그립니다. 반면 `flowui_gl4.lua` 구현은 progress 값을 VBO에 넣고 shader가 잘라 그리는 구조라, mac 포팅에서 문제가 생기면 이 경로가 훨씬 의심스럽습니다.

## 답변 295

official BAR의 `gui_buildmenu.lua` 쪽 호출은 로컬 sparse와 동일합니다. 그래서 원인은 “빌드 메뉴가 다른 좌표를 보낸다”보다는 `WG.FlowUI.Draw.RectRoundProgress`가 현재 어떤 구현으로 연결되어 있느냐 쪽으로 좁혀지고 있어요.

## 답변 296

여기서 더 좋은 최소 수정 방향이 보입니다. official 수식은 유지하되 `gl.PushMatrix/gl.Translate/gl.Scale`로 좌표계를 바꾸는 부분만 CPU 좌표로 굽는 방식이면, 다른 FlowUI 사각형/버튼 경로를 건드리지 않고 build progress의 “따로 노는” 부분만 겨냥할 수 있어요.

## 답변 297

이제 파일을 하나 만들겠습니다. 범위는 `artifacts/thread-06d/flowui-progress-nomatrix/〈개인·작업 식별자〉/gui_flowui.lua` 하나이고, official `gui_flowui.lua`를 복사한 뒤 `RectRoundProgress`만 matrix 없는 절대좌표 방식으로 바꿉니다. Runtime 적용은 BAR가 읽는 사용자 LuaUI override symlink가 필요하므로, 그 단계에서는 정확한 외부 경로를 따로 말하고 진행하겠습니다.

## 답변 298

복사는 끝났고, 이제 실제 수정은 그 함수 하나에만 넣습니다. official 수식과 진행 방향은 유지하고, `gl.Translate/Scale`에 맡기던 좌표 변환만 Lua에서 직접 계산하게 만들 거예요.

## 답변 299

작게 하나 잡았습니다: Lua의 local scope 때문에 helper가 `list`를 보기 전에 선언되어 있으면 안 됩니다. 바로 위치만 바로잡고 문법 검사를 돌리겠습니다.

## 답변 300

수정 파일은 준비됐습니다. 지금은 아직 runtime에 연결하지 않았고, workspace 안 artifact만 바뀐 상태예요. 이제 문법과 diff를 확인합니다.

## 답변 301

문법 검사는 통과했고 diff도 함수 하나만입니다. 이제 적용하려면 BAR가 실제로 먼저 읽는 user-data override 위치에 symlink를 걸어야 합니다: `〈로컬 파일〉`. 이건 workspace 밖이지만 런타임 로딩 경로라서 필요한 최소 접점입니다.

## 답변 302

현재 user-data에는 `gui_flowui.lua` override가 없어서 충돌은 없습니다. 이제 workspace artifact를 그 경로에 symlink로 연결합니다. 기존 파일을 덮어쓰는 상황은 아니에요.

## 답변 303

적용까지 됐습니다. 이건 빌드 메뉴가 아니라 `FlowUI` 진행도 함수만 바꾼 override라서, 확인은 게임 재시작 또는 widget reload 후 build 아이콘을 보면 됩니다. 지금 바로 기록도 남겨둘게요.

## 답변 304

정적 검증과 기록까지 완료했습니다. 이 변경은 이미 떠 있는 게임에는 자동 반영되지 않을 수 있으니, 지금 보는 화면에서 확인하려면 LuaUI reload나 BAR.app 재시작이 필요합니다.

## 답변 305

진행도 쪽만 좁게 수정했어.

`Build menu`의 progress 호출은 official BAR와 동일했고, 문제는 `FlowUI`의 `RectRoundProgress`가 `gl.Translate/gl.Scale` matrix 상태에 의존해서 progress fan을 그리는 쪽으로 좁혀졌어. 그래서 official 수식과 방향은 유지하고, 좌표 변환만 Lua에서 절대좌표로 미리 계산하게 바꿨어.

수정 파일:
gui_flowui.lua

적용 symlink:
`〈로컬 파일〉`
-> workspace artifact

기록:
thread-06d-flowui-progress-nomatrix-note.md

검증:
`luac -p` 통과.  
이미 켜져 있는 게임에는 바로 안 먹을 수 있으니 LuaUI reload나 `BAR.app` 재시작 후, build icon 진행도가 아이콘 안에 붙어서 도는지 보면 돼. 여전히 따로 놀면 다음 의심점은 `gl.Shape(GL.TRIANGLE_FAN)` 자체라서 그때는 같은 함수 안에서 `gl.BeginEnd` 방식으로 한 단계 더 좁히면 된다.

Official 기준으로 본 파일:
gui_buildmenu.lua, gui_flowui.lua

## 사용자 306

좌표 변환만 Lua에서 절대좌표로 미리 계산하게 바꿨어.
해상도 변경에도적용되나

## 답변 307

응, 적용돼.

이 수정은 좌표를 고정값으로 저장한 게 아니라, `RectRoundProgress(left, bottom, right, top, 〈개인·작업 식별자〉)`가 호출될 때마다 그 순간 전달받은 좌표로 다시 계산해.

즉 해상도 변경 시 흐름은 이렇게 돼:

1. `gui_buildmenu.lua`의 `ViewResize()`가 새 해상도 기준으로 build cell 좌표를 다시 계산함
2. build progress를 그릴 때 새 `left/bottom/right/top`을 `RectRoundProgress`에 넘김
3. 우리가 바꾼 함수가 그 새 좌표를 절대좌표로 즉석 변환함

그래서 해상도 변경, UI scale 변경, build menu 위치 변경에도 원칙적으로 따라가야 해.

만약 해상도 변경 뒤에 또 따로 논다면 그때는 이번 함수보다는 `Build menu`의 `cellRects` 갱신이나 widget reload 순서 문제를 봐야 해. 이번 수정 자체는 좌표를 캐시하지 않아서 해상도 고정형 문제는 아니야.

## 사용자 308

어떻게 한 번에 고쳤냐? 와

## 답변 309

운이 아주 조금 있었고, 증상이 꽤 정직했어.

“아이콘은 제자리에 있는데 진행도만 따로 논다”는 건 보통 build menu의 cell 계산 전체가 아니라, 진행도만 쓰는 별도 draw helper가 문제라는 뜻이거든. 확인해보니 `gui_buildmenu.lua`는 official이랑 같은 좌표를 넘기고 있었고, progress만 `WG.FlowUI.Draw.RectRoundProgress`로 빠져 있었어.

거기서 official 구현을 보니까 진행도 fan을 만든 다음 `gl.Translate`, `gl.Scale(-1, 1, 1)` 같은 matrix 상태에 맡기고 있더라. 우리 포트에서 이전에도 matrix/texture state 쪽 문제가 있었으니까, “아, 이 녀석이구나” 하고 좌표 변환을 Lua에서 미리 굽게 만든 거야.

즉 한 방이라기보단:

`증상: progress만 분리됨`
→ `BuildMenu 호출 official과 동일`
→ `Progress helper만 특수 경로`
→ `matrix 의존`
→ `절대좌표로 굽기`

이렇게 예쁘게 줄이 잡혔어. 드물게 문제도 자기 이름표를 달고 나타날 때가 있다.

## 사용자 310

그렇군. 자 그럼 고쳤는데 내가 좋아졌다 나빠졌다 이야기 안한 것과 고쳐야 할 것 리스트업 해줘.

## 답변 311

bar-macos-port 기준으로 현재 06D 상태를 정리할게요. 지금은 수정 작업이 아니라 재고 조사라서, reports와 active override만 읽어서 “확정 / 미확정 / 남은 것”으로 나누겠습니다.

## 답변 312

기록상으로는 06D 안에 active override가 꽤 쌓였습니다. 지금부터는 사용자 확인 여부를 기준으로 나누면 흐름이 선명해져요: “정상 확인됨”, “수정은 됐지만 아직 판정 없음”, “아직 손대야 할 큰 항목”.

## 답변 313

정리하면 지금 상태는 이래.

**수정했고 네가 정상 확인한 것**

- `Unit Stencil GL4`: 검은 박스 + 빨간 점/마스크 디버그가 정상 형태로 나옴. 커맨더/생산 건물도 확인됨.
- `Unit Group Number`: 정상 같다고 확인. 숫자 상하좌우 반전 문제도 해결된 상태.
- `Selected Units GL4`: 정상 확인.
- `Ally Selected Units`: 정상 확인.
- `TeamPlatter`: 정상 확인.
- `Energy Icon`: 정상 작동 확인.
- `Wait Icon`: 정상 작동 확인.
- `Hold Fire / Return Fire Icon`: 정상 작동 확인.
- `Repeat Icon`: 정상 작동 확인.

**수정했지만 아직 좋아졌다/나빠졌다 판정 못 받은 것**

- `Build menu` 진행도 표시: 방금 `gui_flowui.lua`의 `RectRoundProgress` 좌표 변환을 수정함. 확인 필요.
- `SSAO`: old Unit Stencil/SSAO 쪽 에러는 사라진 것으로 기록되어 있지만, 네가 “차이가 안 보인다”고 했으니 시각 효과는 아직 미확정.
- `Idle Builder Icons`: DPAU NoGS 경로에 올렸지만 네가 아직 직접 정상 확인 안 함.
- `Rank Icons GL4`: 적용됨, 아직 확인 안 함.
- `Resurrection Halos GL4`: 적용됨, 아직 확인 안 함.
- `Enemy Spotter`: 적용됨, 아직 확인 안 함.
- `API Unit Tracker GL4`: 내부 API라 직접 보이는 건 거의 없음. dependent widget들이 정상 갱신되는지/에러 없는지로 확인해야 함.
- `Flanking Icons`: 적용됨, 아직 확인 안 함.
- `Ground AO Plates GL4`: 적용됨, 아직 확인 안 함.
- `Ground AO Plates Features GL4`: 적용됨, 아직 확인 안 함.

**아직 고쳐야 할 큰 항목**

- `SSAO` 실제 시각 효과: stencil 입력은 살아난 듯하지만, AO가 눈에 띄게 먹는지는 별도 확인 필요.
- `Decals GL4`: geometry shader 실패 계열로 남아 있음.
- `PIP/minimap`: 회색 박스는 해결됐지만, 별도 PIP 에러 `gui_pip.lua 〈개인·작업 식별자〉 vbo nil`가 기록되어 있음.
- `Advanced Model Shading / CUS GL4`: 그래픽 uplift/restoration 남아 있음. 단, 파란 나무/돌 문제는 06C 소유라 여기서 섞으면 안 됨.
- `DPAU 미확인 소비자들`: 위의 idle/rank/resurrection/enemy/flanking/ground AO 쪽은 하나씩 게임에서 확인 필요.
- 현재 user-data symlink로 적용된 수정들을 나중에 앱 번들/소스 쪽으로 정리하는 packaging 단계도 남아 있음.

내 기준으로 다음 순서는 `Build menu 진행도` 방금 고친 것 확인 → `Ground AO Plates` 확인 → `Rank/Idle/Resurrection/Flanking`처럼 조건 만들기 쉬운 DPAU 잔여 확인 → 그 다음 `Decals GL4`가 좋아 보여.

## 사용자 314

Build menu, SSAO, Idle Builder Icons, Rank Icons, Resurrection Halos GL4 전부 적용되었음. Enemy spotter는 어떤 식으로 표현되는지 모르겠고, API unit tracker는 네가 보는게 나을 거 같고, Flanking Icons, Ground AO Plates GL4, Ground AO Plates Features GL4는 어떤지 모르겠다. (어떤 옵션으로 내가 in game에서 끄고 켜고 하면 좋을텐데)

## 답변 315

bar-macos-port 기준으로 이어갈게요. 네가 확인해준 항목은 기록에 반영하고, 남은 5개는 “어떻게 보이는지 / 게임 안에서 어떻게 켜고 끄는지”를 위젯 파일 기준으로 확인해보겠습니다.

## 답변 316

지금 보니 `EnemySpotter`와 `Flanking Icons GL4`는 official에서도 기본 `enabled = false`입니다. 즉 symlink가 있어도 자동으로 항상 보이는 위젯이 아니라, 확인하려면 위젯 선택기에서 따로 켜야 하는 성격이에요.

## 답변 317

BYAR 설정상 더 구체화됐습니다. 현재 `EnemySpotter`, `Ground AO Plates`, `Ground AO Plates Features`, `API Unit Tracker`는 실제 로딩 기록/순서가 있고, `Flanking Icons GL4`만 `0`이라 꺼진 상태로 보입니다.

## 답변 318

확인된 항목은 지금 보고서에 추가해두겠습니다. 이렇게 해두면 다음에 이어서 작업할 때 “아직 미확인인 줄 알고 다시 건드리는” 일이 줄어듭니다.

## 답변 319

빌드 메뉴 진행도도 네가 적용 확인해준 상태로 표시해둘게요. 이건 DPAU가 아니라 FlowUI 쪽이라 별도 노트에 반영합니다.

## 답변 320

좋아, 확인된 것들 기록해뒀어.

현재 남은 애들은 이렇게 보면 돼.

**확인 완료로 이동**

- `Build menu` 진행도
- `SSAO`
- `Idle Builder Icons`
- `Rank Icons GL4`
- `Resurrection Halos GL4`

**EnemySpotter**

현재 BYAR상 켜져 있음. 이름은 `EnemySpotter`.

표현 방식은 “보이는 적 유닛 밑에 팀색 glow ring”이야. 자기 유닛/가이아/장식 유닛은 건너뜀.  
확인법은 적 유닛이 보이는 상태에서 F11 위젯 선택기에서 `EnemySpotter`를 껐다 켜보기. 적 발밑에 아주 옅은 색 고리/빛판이 사라졌다 나타나면 정상.

현재 설정값은:

```text
opacity = 0.23
skipOwnTeam = true
```

그래서 꽤 은은할 수 있어.

**API Unit Tracker**

이건 내가 보는 쪽이 맞아. 현재 BYAR상 로딩됨:

```text
API Unit Tracker DEVMODE GL4 = active
```

보통은 화면에 안 보여야 정상이고, `EnemySpotter`, `Ground AO Plates`, `Ally Selected Units` 같은 애들이 visible unit 목록을 잘 받으면 사실상 동작 중인 거야.

직접 디버그로 보려면 채팅/콘솔에:

```text
/luaui debugapiunittracker draw
```

한 번 치면 debug draw 토글이야. 다시 치면 꺼짐. 이건 확인용이라 켜둔 채로 오래 볼 필요는 없어.

**Flanking Icons GL4**

현재 BYAR상 꺼져 있음:

```text
Flanking Icons GL4 = 0
```

기본 disabled라서 네가 아직 못 보는 게 정상에 가까워.  
표현은 “유닛 주변에 방향성 있는 flanking ring”이고, 설명상 빨강은 받는 피해 +90%, 파랑은 -10% 방향을 나타내는 용도야.

확인하려면 F11 위젯 선택기에서 `Flanking Icons GL4`를 켜고, 전투 중 유닛이 피해를 받는 상황을 만들어야 해. 계속 떠있는 장식보다는 전투/피격 상황에서 의미가 있는 표시야.

**Ground AO Plates GL4**

현재 켜져 있음. 이름은:

```text
Ground AO Plates GL4
```

건물 밑 접촉 음영/footprint decal이야. 확인은 F11에서 이 위젯만 껐다 켜면서 공장, mex, 방어탑 같은 건물 바닥을 보면 돼.  
정상이라면 건물 아래에 붙어 있는 어두운 바닥판/자국이 사라졌다 나타남.

**Ground AO Plates Features GL4**

현재 켜져 있음. 이름은:

```text
Ground AO Plates Features GL4
```

이건 건물이 아니라 wreck/heap/feature 밑 decal이야. 전투 후 잔해, 파괴된 건물, heap 주변에서 F11로 껐다 켜보면 가장 잘 보여. 나무 전체가 아니라 주로 `_dead`, `_heap`, custom decal feature 쪽이 대상이야.

남은 우선순위는 내가 보기엔:

1. `EnemySpotter`를 적 보이는 상태에서 토글 확인
2. `Ground AO Plates GL4` / `Features GL4`를 F11 토글로 비교
3. `API Unit Tracker`는 내가 로그/디버그 상태로 확인
4. `Flanking Icons GL4`는 기본 꺼짐이라 필요할 때만 켜서 전투 중 확인

그 다음 큰 작업으로는 아직 `Decals GL4`, `PIP/minimap`, `Advanced Model Shading/CUS GL4`가 남아 있어.

## 사용자 321

노란색 빨간색 저 박스들은 뭘까

## 답변 322

스크린샷상으론 “아이콘”이라기보다 디버그/NoGS primitive가 사각형으로 새는 모양에 가깝습니다. 바로 후보를 좁혀볼게요: `EnemySpotter`의 glow ring이 네모로 깨진 건지, `API Unit Tracker` debug draw가 켜진 건지 확인하겠습니다.

## 답변 323

색이 팀 색과 맞아 보입니다: 플레이어 빨강, 적 노랑. 사각형으로 보이는 건 정상적인 EnemySpotter의 “glow ring” 형태는 아니어서, 지금은 `EnemySpotter` 또는 `API Unit Tracker debug draw`가 새는 쪽이 가장 유력합니다. 원인을 바로 좁힐 수 있는 토글 순서를 줄게요.

## 답변 324

저 박스들은 정상적인 최종 그래픽은 아니야. 지금 보기엔 둘 중 하나가 거의 확실해.

가장 유력한 건 `EnemySpotter`가 깨져서 팀색 사각형으로 보이는 경우야.  
`EnemySpotter`의 원래 의도는 “적 유닛 밑에 팀색 glow ring”인데, 지금처럼 노란/빨간 네모로 보이면 ring texture/primitive 매핑이 잘못된 상태일 수 있어. 특히 노란색은 적 팀 색이랑 맞아.

두 번째 후보는 `API Unit Tracker`의 debug draw가 켜진 경우야. 이건 원래 내부 확인용이라 켜지면 단순한 solid primitive가 보일 수 있어.

바로 확인하는 순서:

1. 먼저 API tracker debug를 꺼보기

```text
/luaui debugapiunittracker draw
```

이 명령은 토글이라, 지금 켜져 있으면 꺼지고, 꺼져 있으면 켜져.  
쳤을 때 빨간/노란 박스가 사라지면 `API Unit Tracker debug draw`였던 거야.

2. 안 사라지면 F11에서 `EnemySpotter`를 꺼보기

F11 위젯 선택기에서:

```text
EnemySpotter
```

를 disable 해봐.  
사라지면 `EnemySpotter`가 지금 glow ring 대신 깨진 사각형으로 그려지고 있는 거야.

내 예상은 `EnemySpotter` 쪽이 더 강해. 왜냐하면 색이 팀색이고, 저 위치들이 유닛 밑 표시처럼 보이는데, 모양만 ring이 아니라 네모로 깨져 있어.

정상 기대값은:

- `EnemySpotter`: 적 유닛 밑에 은은한 원형/고리형 glow
- `API Unit Tracker`: 평소에는 아무것도 안 보임
- 지금 스샷의 노랑/빨강 박스: 비정상 또는 debug 표시

`EnemySpotter`가 범인이면 다음 수정 대상은 작아. `numvertices = 2`로 들어가는 enemy spotter primitive를 NoGS adapter에서 official처럼 처리 못해서 네모/깨진 형태가 되는 문제일 가능성이 크다.

## 사용자 325

EnemySpotter, Ground AO Plates GL4 동작하는 거 확인됐어. Ground AO Plates Features GL4 이건 확인 안됐는데 아마 같은 경로니깐 잘 되지 않을까? Flanking은 활성화 했는데 아직 잘 모르겠다. 그리고 vehicle, bot lab 등에서 유닛 생산할 때 여전히 progress 가 icon에 표시되는게 안 맞아. 그거 찾아서 제대로 고쳐보자.

## 답변 326

bar-macos-port 기준으로 이어갈게요. 확인된 DPAU 항목은 먼저 기록하고, 진행도는 “어느 위젯이 실제로 그리는지”부터 다시 잡겠습니다. 방금 증상은 vehicle/bot lab 생산 진행도라서, 이전에 본 `Build menu`가 아니라 `Grid menu`/다른 생산 UI일 가능성도 있어요.

## 답변 327

단서가 잡혔어요: 현재 설정에서 `Build menu`와 `BuildBar`는 꺼져 있고, `Grid menu`가 켜져 있습니다. 즉 우리가 고친 `Build menu` 진행도 함수가 아니라, 실제로는 `Grid menu`의 factory/lab build-mode 진행도일 가능성이 큽니다. 이제 그 파일을 official과 대조해서 고치겠습니다.

## 답변 328

정확히 봐야 할 곳은 `gui_gridmenu.lua`입니다. 이 위젯은 factory/lab에서 현재 생산 중인 유닛을 buildpic 셀에 표시하고, 그 셀에 `RectRoundProgress`를 얹습니다. 이전 수정 함수가 bottom/top 좌표 전제를 너무 엄격하게 둔 탓일 수 있어요.

## 답변 329

한 가지 더 중요한 점: 현재 게임에서 `Grid menu`는 `RectRoundProgress` 함수를 로딩 시점에 로컬 변수로 캐시합니다. 그래서 FlowUI만 바꾸면 이미 로드된 Grid menu에는 안 먹거나, 특정 lab-mode 경로는 여전히 예전 함수를 물고 있을 수 있습니다. 이번엔 `gui_gridmenu.lua` 자체에 progress 전용 helper를 넣어서 그 경로를 직접 잡겠습니다.

## 답변 330

수정 범위는 새 scoped `gui_gridmenu.lua` override 하나로 잡겠습니다. official Grid menu 파일을 기반으로, factory/lab 생산 progress overlay를 그리는 한 지점에만 `gl.LoadIdentity()` 보호막을 둘 거예요. 이렇게 하면 R2T/guishader가 남긴 matrix 상태에 progress만 끌려가는 걸 막을 수 있습니다.

## 답변 331

이제 실제 코드는 `drawBuildProgress()` 함수 안만 바꿉니다. 아이콘 셀 계산, 진행도 계산, factory queue 로직은 건드리지 않습니다.

## 답변 332

수정은 들어갔습니다. 이제 문법 검사와 official 대비 diff를 확인하고, runtime symlink 충돌 여부를 본 뒤 적용하겠습니다.

## 답변 333

작은 보강을 하나 더 넣겠습니다. `gl.LoadIdentity()`는 현재 matrix mode에 적용되므로, R2T/helper가 혹시 다른 matrix mode를 남겼을 경우를 피하려고 명시적으로 `GL.MODELVIEW`를 잡겠습니다.

## 답변 334

문법은 다시 확인하고, 이제 runtime 로딩 경로에 symlink를 겁니다. 외부 경로는 BAR가 실제 LuaUI override를 읽는 `〈로컬 파일〉` 하나입니다.

## 답변 335

`gui_gridmenu.lua` runtime override는 아직 없어서 충돌은 없습니다. 이제 symlink 적용 후 기록까지 남기겠습니다.

## 답변 336

적용됐습니다. 이건 이미 로드된 Grid menu에는 바로 반영되지 않을 수 있으니, F11에서 Grid menu를 껐다 켜거나 LuaUI reload/재시작 후 vehicle/bot lab 생산 진행도를 봐야 합니다. 보고서도 갱신할게요.

## 답변 337

DPAU 쪽 확인 기록 반영은 끝났습니다. 이제 Grid menu 진행도 수정 노트를 추가합니다.

## 답변 338

마지막으로 전체 문법과 symlink 상태만 다시 확인합니다.

## 답변 339

좋아. 확인된 것들 먼저 기록 반영했고, 진행도 문제는 다시 잡았어.

이번에 보니 현재 설정은:

```text
Build menu = 0
BuildBar = 0
Grid menu = active
```

그래서 vehicle/bot lab 생산 진행도는 이전에 손본 `gui_buildmenu.lua` 계열이 아니라 `gui_gridmenu.lua` 쪽이었어. Grid menu는 메뉴 본체를 render-to-texture로 캐싱한 뒤, 현재 생산 중인 buildpic 위 progress만 따로 나중에 얹는 구조라 matrix 상태가 새면 progress만 따로 놀 수 있어.

수정한 것:
gui_gridmenu.lua

핵심은 factory/lab 생산 progress overlay를 그릴 때만:

```lua
gl.MatrixMode(GL.MODELVIEW)
gl.PushMatrix()
gl.LoadIdentity()
RectRoundProgress(〈개인·작업 식별자〉)
gl.PopMatrix()
```

로 screen-space matrix를 고정한 거야. 셀 위치 계산, 생산 진행도 계산, queue 로직은 건드리지 않았어.

적용 symlink:
`〈로컬 파일〉`

기록:
thread-06d-gridmenu-progress-screen-matrix-note.md

검증:
`luac -p` 통과.

확인하려면 이미 켜진 게임에서는 F11에서 `Grid menu`를 껐다 켜거나 LuaUI reload/재시작 후, vehicle lab/bot lab에서 유닛 하나 생산해봐. progress가 buildpic 셀 안에 붙어 있어야 정상.

## 사용자 340

응, 같은 큰 계열입니다. 다만 우리가 직접 고친 문제와는 축이 조금 달라요.

이 코드는 요약하면:

gl.MatrixMode(GL.MODELVIEW)
gl.PushMatrix()
gl.LoadIdentity()
RectRoundProgress(〈개인·작업 식별자〉)
gl.PopMatrix()
RectRoundProgress(〈개인·작업 식별자〉)를 그릴 때 현재 MODELVIEW matrix 상태를 잠깐 identity로 초기화해서, 이전 draw call의 카메라/변환/스케일/회전 상태가 UI 사각형에 섞이지 않게 하는 방어 코드입니다.

우리가 다뤘던 것과 비교하면:

Pause Screen 얼룩/패턴 문제: gl_TextureMatrix[0] / screen-copy texcoord 쪽
DrawScreen GL_TEXTURE matrix reset: texture matrix 상태 오염 방지
이 코드: MODELVIEW matrix 상태 오염 방지
그래서 “비슷하냐?” 하면 네, 같은 legacy OpenGL global state hygiene 문제입니다.
하지만 “같은 원인이냐?” 하면 아니요, TEXTURE matrix가 아니라 MODELVIEW matrix입니다.

이게 깨지면 보통 증상은:

UI 위치가 밀림
크기/스케일이 이상함
사각형/프로그레스바가 화면 좌표가 아니라 월드/카메라 좌표 영향을 받음
특정 위젯 이후 다른 위젯 위치가 이상해짐
반대로 우리가 봤던 보라/청록 screen-copy 오염, 텍스처가 다른 곳에서 복사돼 보이는 문제는 보통 TEXTURE matrix, gl_TexCoord, R2T, shader sampling 쪽에 더 가깝습니다.

한 가지 조심할 점은 이 코드가 gl.MatrixMode(GL.MODELVIEW)로 바꾼 뒤 마지막 matrix mode를 원래대로 복구하지 않는다는 겁니다. Push/PopMatrix는 MODELVIEW stack만 복구하지, “현재 matrix mode가 무엇이었는지”는 복구하지 않아요. 대부분 LuaUI DrawScreen에서는 MODELVIEW가 기대값이라 괜찮지만, TEXTURE matrix를 만지는 코드 사이에 끼면 또 상태 오염 후보가 될 수 있습니다.

결론: 우리가 다룬 문제와 같은 OpenGL 상태 누수/복구 계열은 맞고, 특히 UI draw 안정화용 방어 패턴입니다. 다만 이번 보라 패턴류의 직접 원인이라기보다는 MODELVIEW 쪽 형제 문제에 가깝습니다.

참조 한 번 해봐. Thread 06B 에서 비슷한 문제 하나 해결했었어.

## 답변 341

맞아요, 그 지적이 정확합니다. 06B의 상태 복구 패턴을 보고 이번 Grid menu 패치도 “MODELVIEW만 복구하고 matrix mode는 안 돌려놓는” 찜찜함이 남는지 확인해서, 필요하면 더 보수적으로 다듬겠습니다.

## 답변 342

06B 기록상 핵심은 두 가지였어요: `CopyToTexture`는 바인딩/enable 상태 복구, DrawScreen은 `GL_TEXTURE` matrix를 identity로 정규화한 뒤 기존 screen matrix setup을 유지했습니다. 이번 Grid menu는 그 형제 문제고, 네가 말한 matrix mode 복구 주의점이 남아 있어서 Lua API로 더 깔끔히 할 수 있는지 확인 중입니다.

## 답변 343

중요한 확인이 됐습니다. Recoil 쪽 matrix tracker가 Lua callin 종료 시 matrix mode가 `GL_MODELVIEW`가 아니면 에러로 보고, 마지막에 `glMatrixMode(GL_MODELVIEW)`로 정리합니다. 즉 “최종 mode는 MODELVIEW로 끝내라”가 엔진 쪽 기대값이에요. 이번 패치가 MODELVIEW로 끝나는 건 방향이 맞고, 다만 문서에도 그 의도를 적어두는 게 좋겠습니다.

## 답변 344

결론은 “같은 global state hygiene 계열” 맞고, 06B와 한 가지 차이가 있습니다. 06B는 엔진 입구에서 `GL_TEXTURE` matrix를 정규화했고, 이번은 특정 LuaUI progress draw에서 `GL_MODELVIEW`를 정규화합니다. Recoil matrix tracker가 Lua draw callin 시작/종료 기준을 `GL_MODELVIEW`로 삼는 것도 확인했으니, 이 의도를 코드와 노트에 남겨둘게요.

## 답변 345

코드 주석은 짧게 넣었습니다. 이제 노트에도 06B와의 관계를 정확히 남기고 문법 검사를 다시 돌리겠습니다.

## 답변 346

`bar-macos-port` 스킬 기준으로, 06B 기록과 지금 Grid menu 진행도 패치를 같은 축에서 다시 맞춰볼게요. 특히 “이전 matrix mode를 복구하지 않는 게 위험한가?”를 Recoil 쪽 기대값과 함께 확인하겠습니다.

## 답변 347

06B는 단순히 “비슷한 현상”이라기보다, engine이 Lua draw callin 앞뒤로 어떤 GL 상태를 기대하는지까지 같이 봐야 의미가 있네요. 지금은 보고서와 Recoil 기준 코드를 나란히 확인 중입니다.

## 답변 348

핵심은 확인됐습니다. 06B의 `GL_TEXTURE` reset은 screen-copy 샘플링 오염을 막는 쪽이고, 이번 진행도 오버레이는 `MODELVIEW`가 흔들려서 화면 좌표 사각형이 밀리는 쪽이에요. 이제 코드 위치만 정확히 잡아서 결론을 정리하겠습니다.

## 답변 349

봤어요. 결론은 네 말이 맞습니다. 같은 “legacy OpenGL global state hygiene” 계열인데, 06B는 주로 `GL_TEXTURE` / screen-copy texcoord 오염이고, 지금 Grid menu progress는 `GL_MODELVIEW` 오염 쪽입니다.

확인한 Recoil 기준도 이 판단을 지지해요:

- `DrawScreen` 진입 때 `SetupScreenMatrices()`가 `PROJECTION`, `MODELVIEW`를 screen matrix로 세팅함.
- `ResetScreenMatrices()`는 `TEXTURE`, `PROJECTION`, `MODELVIEW`를 identity/reset함.
- `InitMatrixState()` 쪽 주석/체크가 “Lua 호출 전 matrix mode는 `GL_MODELVIEW`여야 한다”는 기대를 갖고 있음.

그래서 지금 gui_gridmenu.lua의 패턴:

```lua
gl.MatrixMode(GL.MODELVIEW)
gl.PushMatrix()
gl.LoadIdentity()
RectRoundProgress(〈개인·작업 식별자〉)
gl.PopMatrix()
```

은 맞는 방향입니다. `Push/PopMatrix`로 `MODELVIEW` stack은 복구하고, 마지막 matrix mode는 일부러 `GL_MODELVIEW`로 남겨두는 게 Recoil 기대값과 맞아요. 임의의 이전 mode로 되돌리려는 쪽이 오히려 DrawScreen/Lua matrix tracker 기대와 충돌할 수 있습니다.

06B와의 관계도 보고서에 정리돼 있습니다. 이제 남은 건 런타임 확인이에요: LuaUI/Grid menu reload 후 차량공장/봇랩에서 유닛 생산 queued 상태로 진행도 오버레이가 아이콘 칸 안에 붙어 있는지 보면 됩니다.

## 사용자 350

아예 icon 위에서 progress가 안 보이게 바뀌었는데/

## 답변 351

좋아요, 이건 바로 되돌려서 “보이게” 만든 다음 더 좁게 잡아야 합니다. 증상상 `LoadIdentity()`가 진행도 오버레이를 안정화한 게 아니라, 현재 DrawScreen의 screen matrix까지 날려서 화면 밖으로 보낸 가능성이 큽니다.

## 답변 352

06B식 reset은 `TEXTURE`에는 맞았지만, 여기서 `MODELVIEW`를 identity로 만들면 pixel 좌표계 자체가 깨질 수 있네요. 공식 Grid menu/FlowUI가 어떤 matrix 전제에서 그리는지 확인하고, 진행도만 사라진 패치를 즉시 수정하겠습니다.

## 답변 353

공식 reference 파일 경로가 대소문자 때문에 한 번 빗나갔습니다. 범위는 그대로 `references/upstream` 안이고, BAR 공식 sparse/reference에서 Grid menu 원본 위치를 다시 찾아서 비교하겠습니다.

## 답변 354

지금 원인이 거의 잡혔습니다. `RectRoundProgress` 자체는 06D에서 이미 절대 화면 좌표로 바꿔둔 상태라, 그 위에 `LoadIdentity()`를 한 번 더 얹은 게 과했습니다. 즉 “progress 위치만 따로 논다”를 잡으려다 progress가 좌표계 밖으로 빠진 겁니다.

## 답변 355

수정 방향은 `gui_gridmenu.lua`를 공식 호출 형태로 되돌리는 겁니다. 다만 지금은 `FlowUI.RectRoundProgress` 자체가 이미 절대 좌표로 안전화되어 있으니, Grid menu 쪽에서는 matrix를 더 만지지 않는 게 맞습니다.

## 답변 356

이제 사라지는 원인은 제거했습니다. 다음으로 문서도 정정해서, 나중에 우리가 “MODELVIEW identity guard”를 정답처럼 다시 꺼내지 않도록 기록을 고쳐두겠습니다.

## 답변 357

문서의 이전 가설도 정정합니다. 여기서 중요한 교훈은 “matrix mode를 `MODELVIEW`로 남기는 건 맞지만, `MODELVIEW` 내용을 identity로 만드는 건 DrawScreen pixel 좌표계와 다르다”입니다.

## 답변 358

패치는 적용됐고 Lua 문법 검사는 다시 돌립니다. 그리고 런타임 symlink가 여전히 이 수정본을 가리키는지도 같이 확인할게요.

## 답변 359

Grid menu 쪽은 이제 공식 호출 형태와 같아졌습니다. 만약 여전히 어긋나면 다음 후보는 Grid menu가 `RectRoundProgress` 함수를 로드한 시점, 즉 FlowUI reload 순서/캐시된 display list 쪽입니다.

## 답변 360

맞아요, 그건 제가 넣은 `gl.LoadIdentity()`가 과했습니다. 바로 제거했습니다.

현재 gui_gridmenu.lua는 다시 공식 Grid menu처럼 `RectRoundProgress(〈개인·작업 식별자〉)`만 호출합니다. 진행도 위치 안정화는 Grid menu에서 matrix를 또 건드리는 방식이 아니라, 이미 고친 gui_flowui.lua의 절대좌표 `RectRoundProgress`가 담당하게 했습니다.

검사도 통과했습니다:

```text
luac -p gui_gridmenu.lua
luac -p gui_flowui.lua
```

이제 LuaUI를 reload하거나 `Grid menu`를 껐다 켠 뒤 다시 차량공장/봇랩 생산 진행도를 봐주세요. 이번엔 적어도 “아예 안 보이는” 문제는 빠져야 합니다. 만약 다시 보이는데 위치가 어긋나면, 다음은 `Grid menu`가 FlowUI 함수를 잡는 로드 순서/캐시 display list 쪽으로 좁히면 됩니다.

## 사용자 361

어긋나있어

## 답변 362

`bar-macos-port` 기준으로 계속 갈게요. “보이지만 어긋남”이면 방금 제거한 `MODELVIEW identity`가 원인은 아니고, Grid menu가 progress를 그리는 좌표계와 아이콘이 실제로 그려지는 좌표계가 서로 다른 상태입니다.

## 답변 363

두 갈래로 좁힐게요. 하나는 공식 Grid menu가 progress display list를 어떻게 캐싱하는지, 다른 하나는 `RectRoundProgress` 절대좌표화가 Grid menu의 R2T/guishader 뒤에서 어떤 좌표계를 기대하는지입니다.

## 답변 364

공식 Grid menu 자체는 현재와 거의 같은 구조입니다. 차이는 이제 `FlowUI.RectRoundProgress`가 전역으로 절대좌표화되어 있다는 점인데, Grid menu 안에는 progress가 두 경로로 그려집니다: 캐시 텍스처 안의 cell draw와, 그 위에 따로 올라가는 dynamic progress display list입니다. 여기서 한쪽만 다른 좌표계로 가면 정확히 “따로 노는” 그림이 나옵니다.

## 답변 365

찾았습니다. Grid menu는 본문 아이콘을 `buildmenuTex`라는 R2T 텍스처 안에 그리고, 그 텍스처는 2배 해상도로 만들어집니다. 그런데 dynamic progress는 R2T 안이 아니라 화면 위에 따로 그려요. 지금 고친 FlowUI의 절대좌표화가 R2T 안에서 쓰이는 progress와 화면 위 progress를 서로 다른 기준으로 만들 가능성이 큽니다.

## 답변 366

정확히는 전역 FlowUI를 바꿔서 모든 `RectRoundProgress` 호출이 영향을 받는 게 위험해졌습니다. Build menu에서는 맞아 보였지만 Grid menu의 R2T 내부 호출과 화면 위 호출이 섞이는 구조라, 이제 범위를 “Grid menu dynamic progress 하나”로 다시 좁히는 게 안전합니다.

## 답변 367

여기서 바로 전역 FlowUI를 다시 만지면 이미 정상이라고 확인한 Build menu까지 흔들 수 있습니다. 그래서 다음 패치는 Grid menu 내부에만 국소화해서, dynamic progress를 display list/R2T 캐시 경로에서 빼고 매 프레임 현재 cell rect 기준으로 직접 그리게 하는 쪽을 먼저 해보겠습니다.

## 답변 368

추가로 하나 더 보입니다. `dlistProgress`는 progress 값이 변할 때만 재생성되지만, 아이콘 본체는 `buildmenuTex`와 hover/highlight 등 다른 redraw 타이밍을 가집니다. 지금처럼 좌표가 민감한 상태에서는 progress display list 캐시를 없애고 즉시 그리는 게 더 좁고 안전한 수정입니다.

## 답변 369

`RenderToTexture` 공식/Recoil 구현도 확인했어요. R2T 진입 시 `PROJECTION`/`MODELVIEW`를 identity로 push한 뒤 Lua callback을 실행하고 pop합니다. 즉 이건 전역 상태 누수라기보다, Grid menu가 만든 R2T 좌표 변환과 나중에 따로 그리는 progress display list의 수명/좌표가 어긋난 문제로 보는 게 맞겠습니다.

## 답변 370

한 가지 후보를 더 분리합니다: `gl.R2tHelper.BlendTexRect(〈개인·작업 식별자〉)`가 끝난 뒤 current matrix mode나 transform이 정상이라고 가정하고 바로 progress display list를 호출하는 구조예요. direct draw로 바꾸면서, 필요하면 `GL.MODELVIEW` mode만 명시하되 `LoadIdentity`는 하지 않는 식으로 아주 약하게 정리할 수 있습니다.

## 답변 371

`R2tHelper` 구현은 Lua 파일로는 노출되지 않고 엔진 쪽 helper처럼 보입니다. 그래서 여기서는 그 내부를 바꾸지 않고, Grid menu 호출부에서 display list 캐시를 없애고 matrix mode만 `MODELVIEW`로 명시하는 작은 패치부터 갑니다. 안 맞으면 다음은 좌표 자체를 `backgroundRect` 기준으로 다시 투영하는 진단 패치를 붙일게요.

## 답변 372

첫 번째 국소 패치가 들어갔습니다. 이제 progress는 display list로 캐시하지 않고 매번 현재 `cellRects[currentlyBuildingRectID]`에서 직접 그립니다. 이건 게임 로직이나 아이콘 배치를 바꾸지 않고, “따로 노는 progress”의 캐시/상태 축만 제거한 겁니다.

## 답변 373

문법은 통과했고 runtime symlink도 수정본을 가리킵니다. 다만 이건 “캐시 축 제거” 패치라 한 번 확인이 필요해요. 어긋남이 그대로면 좌표 변환 공식 자체가 Grid menu의 화면 좌표와 다르게 먹는다는 뜻이라, 다음 패치에서 progress 좌표를 아이콘 그리기와 완전히 같은 함수/좌표로 묶겠습니다.

## 답변 374

Recoil의 screen matrix는 단순 identity가 아니라 `globalRendering->screenProjMatrix`와 `screenViewMatrix` 조합입니다. 그래서 아까 identity로 사라진 게 설명됩니다. 이 상태에서 Lua 쪽이 할 수 있는 안전한 일은 “엔진 screen matrix는 건드리지 않고, Grid menu의 draw 수명만 좁히는 것”입니다.

## 답변 375

어긋남 보고 받고, Grid menu 쪽을 한 단계 더 좁혀서 수정했습니다.

이번 수정은 gui_gridmenu.lua에서 production progress를 `gl.CreateList`/`gl.CallList`로 캐시하지 않고, 매 `DrawScreen`마다 현재 `cellRects[currentlyBuildingRectID]` 기준으로 직접 그리게 바꾼 겁니다. `MODELVIEW`는 mode만 명시하고, `LoadIdentity()`는 쓰지 않았습니다.

검사는 통과했고 symlink도 runtime 파일을 가리키고 있습니다.

```text
luac -p gui_gridmenu.lua
luac -p gui_flowui.lua
```

이제 `Grid menu`를 reload하거나 LuaUI reload 후 다시 봐주세요. 만약 여전히 어긋나면 다음은 캐시 문제가 아니라 좌표 변환 공식 문제라서, progress 좌표를 아이콘 `UiUnit(〈개인·작업 식별자〉)` 호출과 완전히 같은 rect에서 한 함수 안에 묶는 쪽으로 바로 들어가겠습니다.

## 사용자 376

음 여기서 〈별도 프로젝트〉 경로 한 번 참조해봐 거기 어떻게 수정되어있나 그리고 우리도 동일한지 어떤지 봐봐

## 답변 377

좋아요. 이번엔 네가 명시했으니 `〈로컬 파일〉`는 “옛 작업 흔적을 진단 참고로만” 보겠습니다. 기준은 여전히 official BAR/Recoil이고, 〈별도 프로젝트〉를 source of truth로 삼지는 않겠습니다.

## 답변 378

먼저 〈별도 프로젝트〉 안에서 `gui_gridmenu.lua`, `gui_flowui.lua`, 그리고 혹시 build menu 쪽 override가 어디에 있는지 찾겠습니다. 그 다음 우리 현재 runtime symlink 대상과 한 덩어리로 비교할게요.

## 답변 379

흥미로운 단서가 나왔어요. 〈별도 프로젝트〉 쪽에는 `gui_flowui.lua` override가 없고, `gui_gridmenu.lua`만 override되어 있습니다. 즉 거기는 FlowUI 전역 helper를 바꾼 게 아니라 Grid menu 내부에서만 progress 좌표를 보정한 것으로 보입니다.

## 답변 380

〈별도 프로젝트〉의 progress 관련 핵심은 생각보다 작습니다. `RectRoundProgress` 함수 자체는 official 그대로 두고, Grid menu에서 `progressCellRect`를 지역 변수로 잡아서 nil-safe하게 display list를 만드는 정도입니다. 우리 현재 방식과는 동일하지 않습니다.

## 답변 381

〈별도 프로젝트〉와 우리 사이의 핵심 차이는 좌표 보정 공식이 아니라 “어디를 건드렸는가”입니다. 〈별도 프로젝트〉 FlowUI를 전역 수정하지 않았고, Grid menu에서 `cellRect` nil guard와 `progressCellRect` 지역 캡처만 했습니다. 이건 현재 우리가 겪는 “어긋남”을 직접 고치는 코드라기보다는 crash/stale 방어에 가까워 보여요.

## 답변 382

여기서 바로 맞춰볼 수 있는 안전한 방향이 있습니다. 〈별도 프로젝트〉처럼 FlowUI 전역 helper는 official 형태로 둔 셈을 만들되, 이미 정상 확인된 Build menu를 망가뜨리지 않기 위해 `gui_flowui.lua`는 그대로 두고 `gui_gridmenu.lua` 안의 production progress만 official/〈별도 프로젝트〉식 matrix helper를 로컬로 쓰게 하겠습니다.

## 답변 383

즉 우리 현재는 〈별도 프로젝트〉와 동일하지 않습니다. 차이를 줄이는 패치는 “FlowUI 전역 revert”가 아니라 “Grid menu production progress만 official matrix 방식으로 로컬 처리”입니다. 범위를 좁게 유지해서 가겠습니다.

## 답변 384

패치했습니다. 이제 Grid menu의 factory/lab production progress는 전역 `WG.FlowUI.Draw.RectRoundProgress`를 쓰지 않고, Grid menu 안에 둔 official-style matrix helper를 사용합니다. 〈별도 프로젝트〉가 전역 FlowUI를 건드리지 않은 점을 우리 구조에 맞춰 국소적으로 재현한 형태입니다.

## 답변 385

문법 검사는 통과했고 runtime symlink도 이 수정본을 가리킵니다. 이제 보고서에도 〈별도 프로젝트〉 비교 결과를 남겨서, 왜 전역 FlowUI를 되돌리지 않고 Grid menu 로컬 helper로 갔는지 기록하겠습니다.

## 답변 386

기록까지 반영했습니다. 마지막으로 Lua 문법과 현재 문서 위치를 한 번 더 확인하고 마무리할게요.

## 답변 387

봤어요. 결론은 **우리 상태는 〈별도 프로젝트〉와 동일하지 않았습니다.**

〈별도 프로젝트〉 쪽은 `gui_flowui.lua`를 override하지 않고 official `RectRoundProgress` matrix 방식 그대로 두고 있었습니다. Grid menu 쪽만 아주 방어적으로:

- `drawBuildProgress(cellRect)`에 nil/progress guard 추가
- `progressCellRect = currentlyBuildingRectID and cellRects[currentlyBuildingRectID]`로 지역 캡처

정도만 되어 있었어요.

그래서 우리 쪽은 Build menu에서 이미 효과 확인된 gui_flowui.lua는 유지하고, gui_gridmenu.lua에만 official/〈별도 프로젝트〉식 matrix progress helper를 로컬로 넣었습니다. 즉 Grid menu production progress만 〈별도 프로젝트〉/official 방식으로 타게 만든 상태입니다.

검사 통과했습니다:

```text
luac -p gui_gridmenu.lua
luac -p gui_flowui.lua
```

이제 `Grid menu` 또는 LuaUI reload 후 차량공장/봇랩 생산 progress를 다시 봐주세요. 이번 패치가 맞으면 icon 위 progress가 〈별도 프로젝트〉/official 쪽 느낌으로 붙어야 합니다.

## 사용자 388

지금 잘 되거든? 근데 이제 패치를 봤으니깐, 어떤 이유인지 파악이 될 거 아냐? 그거부터이야기 해보자

## 답변 389

응, 이제 이유가 꽤 선명해졌어.

핵심 원인은 **`FlowUI.RectRoundProgress`를 전역으로 바꾼 게 Grid menu에는 맞지 않았던 것**이야.

우리가 Build menu 진행도 어긋남을 고칠 때 `RectRoundProgress` 안의 matrix 변환을 없애고, 좌표를 Lua에서 절대좌표로 미리 계산하게 바꿨잖아. 그건 Build menu 경로에서는 맞았고 네가 정상 확인했어.

그런데 Grid menu는 구조가 다름:

- 아이콘/메뉴 본체는 `buildmenuTex`라는 R2T/cached texture 안에 그림
- 그 texture를 다시 화면에 `BlendTexRect`로 올림
- 생산 progress는 그 위에 별도 overlay로 그림
- 원본 BAR/〈별도 프로젝트〉 이 progress를 official `RectRoundProgress` matrix 방식으로 처리함

즉 Grid menu는 `RectRoundProgress`가 **현재 GL matrix와 함께 동작하는 official 방식**을 전제로 짜여 있었는데, 우리가 전역 FlowUI를 “matrix 없는 절대좌표 방식”으로 바꾸면서 이 경로만 좌표계가 달라진 거야. 그래서 progress가 icon 위에 붙지 않고 따로 놀았던 것.

〈별도 프로젝트〉를 보니 결정적 단서가 있었어:

- 〈별도 프로젝트〉 `gui_flowui.lua`를 안 고쳤음
- official `RectRoundProgress` matrix 방식을 그대로 씀
- Grid menu 쪽에는 nil-safe/current progress 방어 정도만 있음

그래서 이번 패치는 `FlowUI` 전체를 되돌리지 않고, **Grid menu production progress만 로컬 `RectRoundProgressMatrix`로 official 방식에 가깝게 되살린 것**이야. Build menu에서 확인된 전역 FlowUI fix는 유지하고, Grid menu만 자기에게 맞는 방식으로 분리한 셈.

정리하면:  
**Build menu는 no-matrix 절대좌표가 맞았고, Grid menu는 R2T/cached texture 구조 때문에 official matrix 방식이 맞았다.**  
우리가 공용 helper를 고쳐서 한쪽을 고치자 다른 쪽이 틀어진 전형적인 케이스였어.

## 사용자 390

build menu랑 grid menu랑 command menu랑 뭐가 다른거야? 헷갈린다.

## 답변 391

헷갈릴 만해. 이름들이 전부 비슷한데 역할이 달라.

**Build Menu**  
`gui_buildmenu.lua` 계열. 선택한 건설 유닛/공장이 **무엇을 만들 수 있는지** 보여주는 건설 UI야. 예를 들면 commander 선택했을 때 mex, solar, lab 같은 build option 아이콘이 나오는 쪽. 우리가 처음 고친 “빌드 아이콘 위 progress”는 이쪽 경로였어.

**Grid Menu**  
`gui_gridmenu.lua`. 이것도 결국 **무엇을 만들지 고르는 건설 UI**인데, Build Menu의 대체/현대식 버전이라고 보면 돼. 3x4 또는 2x6 grid, hotkey, category, factory/lab production 표시가 들어간다. 지금 네 설정은 `Build menu = 0`, `BuildBar = 0`, `Grid menu = active`라서 차량공장/봇랩 생산 progress 문제는 이쪽 문제였어.

**Command Menu / Order Menu**  
`gui_ordermenu.lua` 또는 엔진 native command panel 쪽. 이건 “무엇을 만들까?”가 아니라 선택한 유닛에게 **무슨 명령을 내릴까?** 쪽이야. Move, Attack, Patrol, Stop, Guard, Repair, Repeat, Fire State 같은 명령 버튼들이 여기에 해당해.

한 줄로 나누면:

```text
Build Menu / Grid Menu = 건설 목록, 생산 목록
Command Menu / Order Menu = 유닛 명령 목록
```

그리고 예전에 회색 박스로 잡았던 건 BAR LuaUI의 예쁜 command/order UI가 아니라, 아래에 남아 있던 **native Spring/Recoil command panel frame** 쪽이었어. 그래서 `ctrlpanel.txt`로 처리했던 거고, Grid menu progress랑은 다른 축이야.

이번 progress 문제는 “건설 UI” 중에서도 네가 실제로 켜 둔 게 Grid menu였기 때문에 Grid menu 쪽에서 고친 거야.

## 사용자 392

그러면 우린 실제로 build menu는 안 쓰고 grid menu를 쓰는건가?

## 답변 393

응, 지금 네 설정 기준으로는 **실제로 쓰는 건 Grid menu**야.

우리가 확인했던 상태가:

```text
Build menu = 0
BuildBar = 0
Grid menu = active
```

라서 일반적인 건설 아이콘/공장 생산 UI는 `gui_gridmenu.lua`가 담당하고 있어. 그래서 차량공장/봇랩 생산 progress 어긋남도 Grid menu에서 나온 거고, 방금 맞춘 것도 Grid menu 쪽이야.

다만 `gui_buildmenu.lua`가 완전히 의미 없어지는 건 아니야. 옵션을 바꾸거나 다른 UI preset에서 Build menu를 켜면 다시 쓸 수 있고, BAR 안에는 Build menu, BuildBar, Grid menu가 대체 가능한 건설 UI 계열로 같이 남아 있어. 현재 네 플레이 상태에서는 Grid menu가 주역이라고 보면 돼.

## 사용자 394

그래 그럼 미리 다 고쳐놓으면 편하겠네 원인을 잘 알았으니

## 답변 395

맞아요. 다만 이제 배운 교훈이 “공용 helper를 한 번에 바꾸면 다른 메뉴가 흔들릴 수 있다”였으니, 이번엔 미리 고치되 **사용 경로별로 분리해서** 정리하겠습니다. 먼저 `RectRoundProgress`를 쓰는 UI들을 전부 찾아서 Build menu, Grid menu, BuildBar, Command/Order menu 중 어디가 영향을 받는지 확인할게요.

## 답변 396

핵심 목표는 전역 `FlowUI` 수정의 부작용을 줄이는 겁니다. 이미 정상인 Grid menu는 유지하고, 비활성 UI라도 나중에 켰을 때 같은 문제가 나지 않게 Build menu/BuildBar 쪽을 같은 원칙으로 점검하겠습니다.

## 답변 397

감이 잡혔습니다. “미리 다 고치기”의 방향은 전역 FlowUI를 계속 바꿔두는 게 아니라, `RectRoundProgress`를 쓰는 메뉴별로 필요한 방식만 로컬화하는 겁니다. 즉 Grid menu는 official matrix 방식, Build menu는 네가 확인한 no-matrix 방식, BuildBar/OrderMenu는 지금 evidence 없으면 official 방식을 유지하는 쪽이 가장 덜 위험합니다.

## 답변 398

이제 파일을 만집니다. 방향은 이렇습니다: `FlowUI.RectRoundProgress`는 official matrix 방식으로 되돌리고, 별도 `RectRoundProgressNoMatrix` helper를 추가합니다. 그리고 `gui_buildmenu.lua`만 그 no-matrix helper를 쓰게 해서, Grid/BuildBar/OrderMenu가 공용 helper 변화에 휘말리지 않게 하겠습니다.

## 사용자 399

그래 그리고 command menu에 글자들 왜 이렇게 흐릿하게 보이냐?

## 답변 400

좋은 포인트예요. 그 흐릿함도 같은 큰 가족일 가능성이 높습니다. Command/Order menu는 글자를 직접 화면에 찍는 게 아니라 R2T 텍스처에 그린 뒤 다시 화면에 올리는 구조라, 텍스처 해상도나 필터링이 낮으면 글자가 흐려질 수 있어요. 지금 진행 중인 progress 정리 끝낸 뒤 바로 `gui_ordermenu.lua`의 R2T 해상도/블렌드 경로를 같이 보겠습니다.

## 답변 401

Command menu 쪽도 단서가 나왔습니다. `gui_ordermenu.lua`는 텍스트가 들어간 `ordermenuTex`를 `GL.ALPHA` FBO로 만들고, 해상도 배율이 `vsy < 1400`일 때만 2배예요. 네 화면이 그 조건을 넘으면 1배 텍스처라 글자가 흐려질 수 있습니다. 이건 progress와 별개지만 같은 R2T 품질 축입니다.

## 답변 402

FlowUI는 이제 다시 official 기본 동작을 보존하고, no-matrix는 별도 이름으로만 노출합니다. 다음은 Build menu override가 그 별도 helper를 쓰도록 바꿔서, Build menu fix를 공용 helper에 기대지 않게 분리합니다.

## 답변 403

Command/Order menu 흐릿함은 별도 패치로 잡겠습니다. 원인은 현재 코드상 거의 `ordermenuTex`의 R2T 텍스처 배율입니다: Build/Grid content texture는 대체로 2배인데, Order menu content texture는 화면 높이에 따라 1배로 내려가서 글자 edge가 부드럽게 번질 수 있어요. official 경로를 받아서 텍스트가 들어가는 content texture만 2배 고정으로 바꿉니다.

## 답변 404

패치 전에 확인해보니 Order menu도 official 현재 코드가 같은 조건부 2x 경로를 갖고 있습니다. 여긴 command/order 텍스트 품질만 건드리는 좁은 수정으로 갑니다.

## 답변 405

`Order menu`는 enabled=true라 바로 active 경로입니다. 배경 텍스처는 그대로 두고, 글자/아이콘이 들어가는 `ordermenuTex`만 2배 고정으로 바꾸겠습니다.

## 답변 406

이제 runtime user-data symlink를 설치합니다. 새로 추가되는 건 `gui_buildmenu.lua`와 `gui_ordermenu.lua` 두 개고, 둘 다 `〈로컬 파일〉` 안의 scoped override를 가리키게 됩니다.

## 답변 407

설치됐습니다. 이제 네 개 파일을 함께 문법 체크하고, “전역 helper에서 메뉴별 helper로 정책 변경”과 “Order menu 텍스트 R2T 2x”를 보고서에 남기겠습니다.

## 답변 408

문법은 네 파일 모두 통과했습니다. 이제 보고서를 현재 정책에 맞게 고쳐둘게요. 특히 기존 FlowUI 보고서는 “전역 RectRoundProgress를 no-matrix로 바꿨다”라고 되어 있었는데, 지금은 “official 기본은 보존하고 Build menu만 별도 no-matrix helper를 쓴다”가 정확합니다.

## 답변 409

FlowUI/Build menu 쪽 기록은 정정했습니다. Grid menu 보고서도 “fixed FlowUI helper”라는 표현이 이제는 애매하니, Grid menu는 로컬 official-style helper를 쓴다고 정리하겠습니다.

## 답변 410

이제 Command/Order menu 흐릿함 패치 기록을 새로 추가합니다. 이건 progress와 달리 글자 R2T 해상도 문제라 따로 추적하는 게 나중에 덜 헷갈립니다.

## 답변 411

정리 패치가 끝났습니다. 마지막으로 전체 syntax, active symlink, 핵심 diff 위치를 다시 확인해서 런타임 확인만 남겨둘게요.

## 답변 412

맞아. 그래서 지금 “미리 고쳐놓기”를 메뉴별 정책으로 정리해서 적용했어.

Progress 쪽은 이제 이렇게 분리했어:

```text
FlowUI RectRoundProgress = official matrix 방식 유지
FlowUI RectRoundProgressNoMatrix = Build menu가 명시적으로 opt-in
Grid menu current-build progress = Grid menu 내부 local matrix helper
BuildBar = official 방식 유지
Order/Command menu = RectRoundProgress 안 씀
```

즉 공용 helper를 바꿔서 한쪽 고치고 다른 쪽 깨지는 구조를 끊어놨어.

Command menu 글자 흐림은 별도 원인이 맞아. gui_ordermenu.lua가 command text를 `ordermenuTex`라는 `GL.ALPHA` R2T 텍스처에 한 번 그린 뒤 화면에 blit하는데, official은 `vsy < 1400`일 때만 2x 텍스처고 그 이상이면 1x야. macOS/고해상도 경로에서는 그게 글자 edge를 흐리게 만들 가능성이 큼.

그래서 command text가 들어가는 `ordermenuTex`만 항상 2x로 바꿨어. 배경 텍스처는 그대로 둠.

적용된 runtime overrides:

```text
gui_flowui.lua
gui_buildmenu.lua
gui_gridmenu.lua
gui_ordermenu.lua
```

검사 통과:

```text
luac -p gui_flowui.lua
luac -p gui_buildmenu.lua
luac -p gui_gridmenu.lua
luac -p gui_ordermenu.lua
```

LuaUI reload/restart 후 확인할 것: Grid menu 생산 progress가 그대로 맞는지, Command/Order menu 글자가 더 또렷해졌는지.

## 사용자 413

애매하게 여전히 흐릿흐릿들 한 거 같거든〈개인·작업 식별자〉

## 답변 414

스크린샷 보니까 command menu만이 아니라 Unit Stats/하단 정보 패널까지 전반적으로 “텍스트가 텍스처 위에서 한 번 부드럽게 번진” 느낌이 있네요. 방금 2x만으로 충분하지 않은 걸 보면, 단순 해상도보다 `R2T 텍스처 필터링`이나 `font-in-FBO` 계열을 같이 봐야 합니다.

## 답변 415

이제는 “어느 위젯 하나” 문제가 아니라 `텍스트를 FBO/R2T에 그린 뒤 다시 blit하는 패널들` 공통 문제로 보입니다. Order menu, Unit Stats, Build/Grid menu가 각각 어떻게 텍스처를 만들고 어떤 format/filter를 쓰는지 나란히 보겠습니다.

## 답변 416

2x를 넣었는데도 애매하면, 다음 후보는 두 가지입니다. 하나는 텍스처 해상도가 아니라 `font outline/antialias` 자체가 부드럽게 보이는 경우, 다른 하나는 R2T에 그릴 때 좌표/크기가 반 픽셀 또는 비정수로 들어가서 글자가 두 번 보간되는 경우예요. 스크린샷의 Unit Stats까지 비슷한 걸 보면 둘 다 같이 의심됩니다.

## 답변 417

Command menu의 텍스트 위치 계산을 보니 center 좌표와 font size가 대부분 소수점으로 들어갑니다. FBO에 그린 뒤 다시 blit하면 이게 한 번 더 보간돼서 “2x인데도 살짝 흐릿한” 모양이 나올 수 있어요. 그래서 다음 패치는 텍스처 배율보다 더 직접적으로, 텍스트 좌표와 font size를 픽셀 그리드에 맞추는 쪽입니다.

## 사용자 418

그리고 다시 progress 쪽은 문제 생김

## 답변 419

오케이, 그럼 방금 한 “공용 helper를 official로 되돌리는 정리”가 다시 progress를 건드린 겁니다. 일단 진행도는 네가 이미 정상 확인한 상태가 더 중요하니, progress 쪽은 바로 마지막 정상 구조로 되돌리고, command text 흐림은 별도 경로로 남겨두겠습니다.

## 답변 420

이번 교훈은 명확해요. “미리 정리”는 좋지만, 이미 유저 확인이 끝난 progress 경로를 다시 정책 변경으로 흔들면 안 됩니다. 그래서 progress는 방금 전 정상 확인된 `FlowUI no-matrix + Grid menu local matrix` 조합으로 돌립니다.

## 답변 421

원인은 지금 거의 확정입니다. 방금 정리하면서 `FlowUI.RectRoundProgress` 기본을 official matrix 방식으로 되돌렸는데, Grid menu 안에는 current-build 외에도 active builder construction progress 같은 다른 progress 호출이 아직 공용 helper를 타고 있습니다. 그래서 progress는 마지막 정상 확인 조합으로 되돌립니다.

## 답변 422

진행도 쪽은 바로 되돌렸습니다. 이제 `WG.FlowUI.Draw.RectRoundProgress` 자체가 다시 no-matrix 버전이고, `RectRoundProgressNoMatrix`도 같은 함수를 가리킵니다. 즉 방금 전 정상 확인됐던 progress 조합으로 복구했습니다.

## 답변 423

`bar-macos-port` 스킬을 적용해서 이어갈게요. 지금 progress는 방금 건드린 FlowUI 공용 헬퍼 쪽이 다시 흔들린 케이스로 보여서, 먼저 “마지막으로 정상 확인된 조합”으로 되돌아갔는지 코드 기준으로 확인하겠습니다.

## 답변 424

사용자 입장에서는 “방금 좋아졌는데 왜 또 깨지지?”가 맞고, 코드 레벨에서는 공용 FlowUI 헬퍼를 official 기본 형태로 바꿔보는 순간 Grid/Build 쪽의 좌표 전제가 다시 어긋난 겁니다. 그래서 공용 헬퍼를 다시 마지막 정상 계열로 두고, 필요한 곳만 local matrix helper를 쓰는 쪽으로 되돌아갔는지 확인 중이에요.

## 답변 425

현재 파일 기준으로는 `FlowUI = no-matrix`, `GridMenu = progress 전용 local matrix helper` 조합이 살아 있습니다. 이건 이전에 네가 “지금 잘 되거든?”이라고 확인했던 조합과 같은 방향이고, 방금 문제를 만든 “공용 helper 의미 변경”은 되돌려진 상태예요.

## 답변 426

한 가지 더 보입니다. 지금 `GridMenu`의 progress 전용 helper는 자체적으로 `PushMatrix/Translate/Scale/PopMatrix`를 하지만, “현재 MODELVIEW가 이미 identity인지”는 보장하지 않아요. 그래서 이전 UI draw가 MODELVIEW에 변환을 남기면 progress가 다시 밀릴 수 있고, 네가 말한 Thread 06B의 `LoadIdentity` 방어 코드가 정확히 여기에도 필요한 모양입니다.

## 답변 427

공식 reference 경로는 이 파일명이 그대로 있지 않은 것 같아서 위치를 먼저 찾겠습니다. 범위는 workspace 안의 `references/upstream`만 보겠습니다.

## 답변 428

참고로 이 workspace의 `references/upstream`에는 현재 `gui_flowui.lua`만 잡히고, `gui_gridmenu.lua` 공식 사본은 없습니다. 이건 로컬 다른 경로를 뒤지지 않고, 필요하면 GitHub official raw로만 확인하는 식으로 유지하겠습니다.

## 답변 429

지금은 Grid menu의 동적 progress만 좁게 고치겠습니다. 공용 FlowUI 의미는 더 이상 건드리지 않고, progress를 그리는 바로 그 순간에만 MODELVIEW를 identity로 고정해서 이전 draw call의 변환이 섞이지 않게 할게요.

## 답변 430

패치는 Grid menu의 progress draw call 한 군데만 감쌌습니다. 이제 문법 확인하고, 기록 문서도 현재 정책이 틀리게 적힌 부분을 바로잡겠습니다.

## 답변 431

문서에 방금 되돌린 정책과 반대 내용이 남아 있네요. 이건 나중에 같은 실수를 반복하게 만드는 기록 오염이라, 현재 사실에 맞게 짧게 고쳐둘게요.

## 답변 432

기록은 “공용 helper는 official, Build만 opt-in no-matrix”라고 되어 있었는데 현재 실제 코드는 그 반대에 가깝습니다. `FlowUI.RectRoundProgress` 자체는 no-matrix 유지, Grid progress만 local matrix helper로 official 경로를 재현하는 상태라 그에 맞춰 수정합니다.

## 답변 433

좋습니다. 이제 Grid menu 기록에서 “LoadIdentity는 제거됐다”는 옛 결론을 현재 패치와 맞게 고칩니다. 핵심은 identity를 전역 정책으로 쓰는 게 아니라, 동적 progress를 화면에 직접 얹는 그 한 순간에만 쓰는 것입니다.

## 답변 434

마지막으로 통합 메모의 정책 요약도 맞춰둘게요. 그래야 다음 이슈, 특히 command menu 흐릿함 쪽을 볼 때 progress 쪽 판단이 섞이지 않습니다.

## 답변 435

이제 progress 쪽은 다시 문법 확인까지 한 번 더 돌리고 끝내겠습니다. 이후 네가 게임에서 확인할 포인트는 “vehicle/bot lab 생산 중 검은 progress 조각이 아이콘 안에 붙어 있고, 각도 바꿔도 따로 떠다니지 않는지”입니다.

## 답변 436

Progress 쪽 다시 잡았습니다.

원인은 두 겹이었어요. 공용 `FlowUI.RectRoundProgress` 의미를 바꾸는 실험이 Grid/Build 전제를 다시 흔들었고, Grid menu의 동적 progress는 `MODELVIEW` 상태가 남아 있으면 아이콘에서 밀릴 수 있었습니다.

지금 적용한 상태:

- `FlowUI`는 마지막 정상 확인된 no-matrix 쪽으로 유지
- `Grid menu`의 lab/factory 생산 progress만 local matrix helper 사용
- 그 progress를 그리는 순간에만 `gl.PushMatrix() / gl.LoadIdentity() / gl.PopMatrix()`로 감쌈  
  gui_gridmenu.lua

문서 기록도 현재 정책에 맞게 고쳤습니다. 문법 확인도 통과했습니다.

게임에서는 LuaUI reload/restart 후 vehicle/bot lab에서 유닛 생산하면서 progress가 아이콘 안에 붙어 있는지 보면 됩니다. 이게 정상으로 돌아오면 다음은 command menu / unit stats 흐릿한 글자 쪽으로 이어가면 됩니다.

## 사용자 437

여전히 progress가 안 보인다.

## 답변 438

확인. 그러면 내가 방금 넣은 `LoadIdentity` 방어는 이 경로에선 역시 너무 강합니다. 이전 기록에도 “이걸 넣으면 progress가 사라질 수 있다”가 있었는데, 내가 다시 그 함정을 밟았네요. 바로 되돌리고, 마지막으로 보이던 조합으로 복귀시키겠습니다.

## 답변 439

이제 `Grid menu`는 다시 `gl.MatrixMode(GL.MODELVIEW); drawBuildProgress(〈개인·작업 식별자〉)`만 남겼습니다. 이 상태가 “보이던” 쪽이고, 위치 문제는 helper 내부/좌표 계산에서 잡아야지 DrawScreen 전체 matrix를 identity로 밀면 안 되는 걸로 확정하겠습니다.

## 답변 440

문서도 방금 실제 코드와 어긋난 부분이 남아 있어서 고칩니다. `LoadIdentity`는 이 경로에서 금지/주의 대상으로 기록해둘게요.

## 답변 441

통합 메모도 같은 방향으로 맞춰둡니다. 지금부터는 progress가 “안 보임”이면 `LoadIdentity`가 원인 후보 1순위로 확정이고, “보이는데 밀림”이면 local helper/좌표 쪽을 볼 겁니다.

## 답변 442

활성 symlink도 이 override를 보고 있는지 확인하겠습니다. 만약 symlink가 맞는데도 안 보이면 다음 단계는 `currentlyBuildingRectID`가 잡히는지/`opts.progress`가 들어오는지 아주 작은 debug overlay를 임시로 넣어서 확인하는 게 맞습니다.

## 답변 443

지금 코드/문서/활성 symlink는 맞습니다. 다음에 만약 reload 후에도 계속 안 보이면, 그때는 matrix가 아니라 `currentlyBuildingRectID`나 `rect.opts.progress`가 비어 있는지 확인해야 합니다. 즉 “그릴 수 있는데 안 보이는가”와 “아예 그릴 대상이 안 잡히는가”를 분리해야 해요.

## 답변 444

공식 BAR 쪽도 다시 확인하겠습니다. 이 workspace에는 `gui_gridmenu.lua` 공식 사본이 없어서, 로컬 다른 경로는 보지 않고 GitHub official raw만 읽겠습니다.

## 답변 445

공식 확인 결과, official Grid menu는 `dlistProgress`를 만들어서 progress를 호출합니다. 우리 쪽은 그 display list 캐시를 제거하고 매 프레임 직접 그리게 바꾼 상태입니다. 이 직접 draw 자체는 문제 없을 수 있지만, 지금 “안 보임”이면 먼저 official 호출 형태로 되돌리는 게 맞겠습니다.

## 답변 446

조금 더 보니, official은 progress display list를 `redrawProgress` 때만 다시 만들고 `currentlyBuildingRectID`가 있으면 계속 `gl.CallList`합니다. 우리가 이걸 제거한 변경이 오히려 DrawScreen 상태 영향을 더 받게 만든 가능성이 있습니다. official 흐름으로 되돌리되, helper만 Grid 전용 local matrix helper로 유지하겠습니다.

## 답변 447

이제 수정은 두 군데입니다: `redrawProgress` 때 `dlistProgress`를 삭제/재생성하고, 화면 draw에서는 official처럼 `gl.CallList(dlistProgress)`만 호출하게 합니다. 이러면 progress geometry가 만들어지는 시점과 blit 뒤 표시 시점이 다시 official 구조와 가까워집니다.

## 답변 448

문법 통과했습니다. 이제 progress 표시 흐름은 official과 다시 거의 같습니다. 차이는 `drawBuildProgress` 안에서 shared FlowUI helper 대신 Grid 전용 local matrix helper를 쓰는 점만 남겼습니다.

## 답변 449

통합 메모도 “direct draw”가 아니라 “official display-list lifecycle”로 다시 고쳐둘게요. 지금은 이상하게 넓히지 않고 official 구조로 되돌린 게 핵심입니다.

## 답변 450

이 상태에서 다시 한 번 전체 관련 Lua 문법 체크를 돌립니다. progress가 그래도 안 보이면 다음 패치는 그리기 방식을 더 바꾸기보다, 아주 작은 debug 표시로 `currentlyBuildingRectID/progress`가 실제 들어오는지 먼저 확인하는 쪽이 정확합니다.

## 답변 451

맞아. 방금 내가 넣었던 `LoadIdentity`가 이 경로에서는 progress를 숨기는 쪽으로 작동한 게 맞습니다.

지금은 다시 official Grid menu 구조에 가깝게 돌렸습니다:

- `DrawScreen` 직접 progress draw 실험 제거
- official처럼 `dlistProgress`를 `redrawProgress` 때 재생성하고 `gl.CallList(dlistProgress)`로 표시
- 단, progress fan 자체는 Grid 전용 `RectRoundProgressMatrix` 유지
- `LoadIdentity`는 제거

수정 위치:
gui_gridmenu.lua

문법 체크는 통과했고 symlink도 활성 override를 보고 있습니다. LuaUI reload/restart 후 다시 vehicle/bot lab 생산 progress 확인해줘. 그래도 안 보이면 다음은 그리기 문제가 아니라 `currentlyBuildingRectID`나 `opts.progress`가 실제로 들어오는지 debug overlay로 바로 확인하겠습니다.

## 사용자 452

이제 보이는데 깨져있다. 〈별도 프로젝트〉에서 우리 힌트를 받았잖아 그걸 잘 어레인지 해서 적용하자.

## 답변 453

좋아, “보이는데 깨짐”이면 이제 데이터는 들어오고 있고, 남은 건 〈별도 프로젝트〉에서 봤던 것처럼 표시 경로를 official에 최대한 붙이는 문제입니다. 이번엔 `LoadIdentity` 같은 강한 방어는 안 쓰고, 〈별도 프로젝트〉 힌트인 “cellRect를 안전하게 잡고, official dlist lifecycle을 유지”하는 쪽으로 정리하겠습니다.

## 답변 454

`bar-macos-port` 기준으로 좁게 갑니다. 참조는 네가 명시한 〈별도 프로젝트〉의 `gui_gridmenu.lua`만 보고, 적용은 현재 workspace의 thread-06d override 안에서만 할게요.

## 사용자 455

이미 그리고 해봤잖아?

## 답변 456

맞아, 이미 해봤습니다. 방금 내가 말한 건 같은 길을 다시 말한 거라 방향이 틀렸어요. 지금 상태가 “보이는데 깨짐”이면 〈별도 프로젝트〉의 dlist 생명주기 문제가 아니라, 우리가 만든 `RectRoundProgressMatrix` 자체나 FlowUI 공용 no-matrix와의 충돌을 봐야 합니다.

## 답변 457

다음 수순은 반복이 아니라 원인 분리입니다. `GridMenu`에서 dlist는 official로 유지하고, progress fan을 만드는 함수만 official FlowUI 원본과 바이트 수준으로 비교해서 우리가 만든 local helper가 실제로 같은지 확인하겠습니다.

## 답변 458

지금 “보이는데 깨짐”은 좋은 단서예요. `currentlyBuildingRectID`/`progress`는 들어오고 있고, 문제는 그 값을 어떤 좌표계에서 fan으로 바꾸느냐입니다. 이전에 정상으로 보였던 조합은 `LoadIdentity`도 아니고 〈별도 프로젝트〉 dlist만도 아니어서, 그 조합을 정확히 되살리는 쪽으로 갈게요.

## 답변 459

〈별도 프로젝트〉와 현재 차이가 하나 더 있습니다. 〈별도 프로젝트〉 progress 전에 highlight overlay가 없고, 우리는 `drawHighlights()`를 progress 바로 앞에 끼워 넣었습니다. 이 함수가 blending/matrix 상태를 남기면 progress fan이 “깨져 보이는” 딱 그 형태가 나올 수 있어서, 거기 상태 복구를 확인하겠습니다.

## 답변 460

내가 방금 출력 구간을 잘못 잡아서 `drawHighlights` 본문을 못 봤습니다. 바로 정확한 구간만 보겠습니다.

## 답변 461

여기서 실제로 새로 해볼 조합이 하나 있습니다. 〈별도 프로젝트〉처럼 dlist lifecycle은 유지하되, macOS 쪽 힌트인 matrix-mode hygiene만 붙입니다: `LoadIdentity`는 쓰지 않고, progress dlist를 만들고 호출하기 직전에 `MODELVIEW` 모드만 보장합니다. 이건 전에 실패한 “identity”나 “direct draw”와 다른 조합입니다.

## 답변 462

패치했습니다. 차이는 명확합니다: 〈별도 프로젝트〉의 `progressCellRect` guard를 가져오고, 우리 포트에서 필요한 `gl.MatrixMode(GL.MODELVIEW)`만 더했습니다. 이제 문법 확인하고, 현재 블록을 다시 보여드릴게요.

## 답변 463

문법은 통과했습니다. 이 패치는 “이미 해본 것”과 다르게 `LoadIdentity`도 없고 direct draw도 아니며, dlist는 〈별도 프로젝트〉/official처럼 두되 matrix mode만 MODELVIEW로 고정합니다. 기록도 이 조합으로 갱신해둘게요.

## 답변 464

마지막으로 관련 파일 전체 문법을 다시 확인합니다. 이 상태에서 테스트 결과가 “여전히 깨짐”이면 다음 후보는 matrix mode가 아니라 `RectRoundProgressMatrix`의 negative scale 자체라서, 그때는 Grid progress도 Build처럼 baked-coordinate fan으로 전환하는 게 맞습니다.

## 답변 465

맞아, 같은 걸 다시 하자는 건 아니었어. 이번 패치는 그 반복이 아니라 조합을 바꿨습니다.

현재 적용한 건:

- 〈별도 프로젝트〉처럼 `progressCellRect`를 먼저 안전하게 잡음
- official/〈별도 프로젝트〉처럼 `dlistProgress` lifecycle 유지
- `LoadIdentity`는 쓰지 않음
- 대신 progress 호출 직전에 `gl.MatrixMode(GL.MODELVIEW)`만 보장

수정 위치:
gui_gridmenu.lua

문법 체크 통과했습니다. 이걸 reload해서 보면 돼요. 만약 여전히 “보이는데 깨짐”이면 그때는 `MODELVIEW mode` 문제가 아니라 `RectRoundProgressMatrix`의 `gl.Scale(-1, 1, 1)` 경로 자체가 MoltenVK에서 깨지는 쪽이라, Grid progress도 Build menu처럼 baked-coordinate fan으로 바꾸는 게 다음 수순입니다.

## 사용자 466

왜 이렇게 헤메? 우리 여기서 성공했던 기록이 바로 위에 있잖아? 그 기록 찾아봐.

## 답변 467

맞아. 내가 방금 너무 좁은 현재 코드만 붙잡고 돌았고, 이미 성공했던 조합을 먼저 고정했어야 했습니다. 지금은 workspace 안의 `reports`와 thread-06d 기록에서 “정상 확인” 문구와 당시 조합을 찾겠습니다.

## 답변 468

찾았습니다. 성공 기록은 내가 방금 붙잡은 `dlistProgress + progressCellRect`가 아니었어요. 바로 위 흐름의 “지금 잘 되거든?” 시점은 `FlowUI no-matrix` 유지 + `GridMenu` 전용 `RectRoundProgressMatrix` + `DrawScreen`에서 직접 `drawBuildProgress(〈개인·작업 식별자〉)` 호출, 그리고 `LoadIdentity` 없음 / dlist 재사용 없음 이 조합입니다.

## 답변 469

즉 내가 지금 되살려야 할 건 〈별도 프로젝트〉의 dlist 구조가 아니라, 우리가 성공 확인했던 “직접 draw + local matrix helper” 상태입니다. 바로 그 조합으로 되돌리겠습니다.

## 답변 470

되돌렸습니다. 이번 복원 기준은 “visible/working으로 확인된 조합”이고, 내가 추가했던 dlist/progressCellRect/LoadIdentity 계열 실험은 빼냈습니다. 문법 확인하고 기록도 ‘성공 기준’ 중심으로 다시 고치겠습니다.

## 답변 471

문법 통과했고 코드도 성공 조합으로 돌아왔습니다. 보고서가 지금 반대로 적혀 있어서, 이 기록 오염도 바로 고칩니다. 다음엔 이 부분을 다시 헷갈리지 않게 “성공 기준”을 문서 최상단 정책으로 박아둘게요.

## 답변 472

문서에서 제일 위험한 문장이 발견됐습니다. “direct-draw experiment also did not restore visibility consistently”라고 적혀 있는데, 실제 바로 위 성공 기록은 direct draw 조합입니다. 이게 내가 헤맨 원인 중 하나예요. 지금 바로 바로잡겠습니다.

## 답변 473

패치 컨텍스트가 한 줄 달라 실패했습니다. 문서 자체를 망가뜨리지 않게 작은 조각으로 나눠서 고치겠습니다.

## 답변 474

문서의 문제 구간을 확인했습니다. 59-85줄이 성공 조합을 반대로 기록하고 있었고, 135-145줄의 현재 정책도 틀렸습니다. 고칩니다.

## 답변 475

통합 메모도 같은 잘못된 정책을 갖고 있어서 맞춥니다.

## 답변 476

이제 코드와 문서가 같은 말을 하는지 최종 확인합니다. 특히 `dlistProgress`가 DrawScreen progress 경로에 다시 끼어들지 않는지 보겠습니다.

## 답변 477

맞아. 내가 기록을 제대로 안 잡고 같은 주변을 돌았습니다. 찾은 성공 기록은 이거였어요:

`FlowUI no-matrix` 유지 + `GridMenu` 전용 `RectRoundProgressMatrix` + `DrawScreen`에서 직접:

```lua
gl.MatrixMode(GL.MODELVIEW)
drawBuildProgress(cellRects[currentlyBuildingRectID])
```

즉, 성공 조합은 `dlistProgress`도 아니고 `progressCellRect` guard도 아니고 `LoadIdentity`도 아니었습니다.

그 상태로 되돌렸습니다:
gui_gridmenu.lua

보고서도 잘못 적혀 있던 부분을 고쳤습니다. 문법 체크 통과했습니다. 이제 reload 후 확인하면 “성공했던 바로 그 조합”으로 돌아가 있을 거예요.

## 사용자 478

여전히 안 맞아. 여전히 프로그래스가 안 맞아.

## 답변 479

좋아, 그러면 “성공 기록 복원”도 현재 네 화면에서는 충분하지 않다는 뜻입니다. 이제 추측으로 dlist/matrix 조합을 더 돌리지 않고, 실제 원인을 한 단계 낮춰서 보겠습니다: progress fan을 아예 MODELVIEW matrix에 의존하지 않는 screen-space 좌표로 GridMenu 안에서 직접 만들겠습니다.

## 답변 480

지금까지 실패한 패턴을 보면 공통점이 있어요: progress wedge를 만들 때 `gl.Translate/Scale(-1,1)` 같은 MODELVIEW 변환에 계속 의존했습니다. Build menu에서 이미 효과가 있었던 방식처럼, Grid의 current-build progress도 그 변환을 좌표 계산 안에 구워 넣어서 `gl.Shape`에는 절대 screen 좌표만 넘기겠습니다.

## 답변 481

수정은 한 함수 범위로 제한합니다. `RectRoundProgressMatrix`를 더 이상 matrix helper로 쓰지 않고, Grid 전용 screen-space helper로 바꾼 뒤 호출부도 이름을 맞춥니다.

## 사용자 482

4:27 PM
음 여기서 〈별도 프로젝트〉 경로 한 번 참조해봐 거기 어떻게 수정되어있나 그리고 우리도 동일한지 어떤지 봐봐
4:28 PM

Worked for 3m 33s
좋아요. 이번엔 네가 명시했으니 〈로컬 파일〉 “옛 작업 흔적을 진단 참고로만” 보겠습니다. 기준은 여전히 official BAR/Recoil이고, 〈별도 프로젝트〉를 source of truth로 삼지는 않겠습니다.

먼저 〈별도 프로젝트〉 안에서 gui_gridmenu.lua, gui_flowui.lua, 그리고 혹시 build menu 쪽 override가 어디에 있는지 찾겠습니다. 그 다음 우리 현재 runtime symlink 대상과 한 덩어리로 비교할게요.


Explored 2 searches, 1 list, ran 2 commands
흥미로운 단서가 나왔어요. 〈별도 프로젝트〉 쪽에는 gui_flowui.lua override가 없고, gui_gridmenu.lua만 override되어 있습니다. 즉 거기는 FlowUI 전역 helper를 바꾼 게 아니라 Grid menu 내부에서만 progress 좌표를 보정한 것으로 보입니다.


Explored 2 files, ran 2 commands
〈별도 프로젝트〉의 progress 관련 핵심은 생각보다 작습니다. RectRoundProgress 함수 자체는 official 그대로 두고, Grid menu에서 progressCellRect를 지역 변수로 잡아서 nil-safe하게 display list를 만드는 정도입니다. 우리 현재 방식과는 동일하지 않습니다.


Explored 2 searches, ran 2 commands
〈별도 프로젝트〉와 우리 사이의 핵심 차이는 좌표 보정 공식이 아니라 “어디를 건드렸는가”입니다. 〈별도 프로젝트〉 FlowUI를 전역 수정하지 않았고, Grid menu에서 cellRect nil guard와 progressCellRect 지역 캡처만 했습니다. 이건 현재 우리가 겪는 “어긋남”을 직접 고치는 코드라기보다는 crash/stale 방어에 가까워 보여요.


Explored 2 files, 2 searches, ran 1 command
여기서 바로 맞춰볼 수 있는 안전한 방향이 있습니다. 〈별도 프로젝트〉처럼 FlowUI 전역 helper는 official 형태로 둔 셈을 만들되, 이미 정상 확인된 Build menu를 망가뜨리지 않기 위해 gui_flowui.lua는 그대로 두고 gui_gridmenu.lua 안의 production progress만 official/〈별도 프로젝트〉식 matrix helper를 로컬로 쓰게 하겠습니다.

즉 우리 현재는 〈별도 프로젝트〉와 동일하지 않습니다. 차이를 줄이는 패치는 “FlowUI 전역 revert”가 아니라 “Grid menu production progress만 official matrix 방식으로 로컬 처리”입니다. 범위를 좁게 유지해서 가겠습니다.


Edited 1 file
패치했습니다. 이제 Grid menu의 factory/lab production progress는 전역 WG.FlowUI.Draw.RectRoundProgress를 쓰지 않고, Grid menu 안에 둔 official-style matrix helper를 사용합니다. 〈별도 프로젝트〉가 전역 FlowUI를 건드리지 않은 점을 우리 구조에 맞춰 국소적으로 재현한 형태입니다.


Explored 1 file, ran 3 commands
문법 검사는 통과했고 runtime symlink도 이 수정본을 가리킵니다. 이제 보고서에도 〈별도 프로젝트〉 비교 결과를 남겨서, 왜 전역 FlowUI를 되돌리지 않고 Grid menu 로컬 helper로 갔는지 기록하겠습니다.


Edited 1 file
기록까지 반영했습니다. 마지막으로 Lua 문법과 현재 문서 위치를 한 번 더 확인하고 마무리할게요.


Explored 1 file, 1 search, ran 2 commands
봤어요. 결론은 우리 상태는 〈별도 프로젝트〉와 동일하지 않았습니다.

〈별도 프로젝트〉 쪽은 gui_flowui.lua를 override하지 않고 official RectRoundProgress matrix 방식 그대로 두고 있었습니다. Grid menu 쪽만 아주 방어적으로:

drawBuildProgress(cellRect)에 nil/progress guard 추가
progressCellRect = currentlyBuildingRectID and cellRects[currentlyBuildingRectID]로 지역 캡처
정도만 되어 있었어요.

그래서 우리 쪽은 Build menu에서 이미 효과 확인된 gui_flowui.lua (line 438)는 유지하고, gui_gridmenu.lua (line 2607)에만 official/〈별도 프로젝트〉식 matrix progress helper를 로컬로 넣었습니다. 즉 Grid menu production progress만 〈별도 프로젝트〉/official 방식으로 타게 만든 상태입니다.

검사 통과했습니다:

luac -p gui_gridmenu.lua
luac -p gui_flowui.lua
이제 Grid menu 또는 LuaUI reload 후 차량공장/봇랩 생산 progress를 다시 봐주세요. 이번 패치가 맞으면 icon 위 progress가 〈별도 프로젝트〉/official 쪽 느낌으로 붙어야 합니다.

## 사용자 483

이게 우리 당시 대화야.

## 답변 484

맞아. 이 기록이 기준입니다. 방금 내가 screen-space helper로 가려던 건 이 대화에서 합의한 방향과 어긋납니다. 지금 바로 그 변경은 되돌리고, 당시 결론인 “Grid menu production progress만 local official-style matrix helper” 상태가 실제 코드에 정확히 남아 있는지 맞추겠습니다.

## 답변 485

지금 손댈 범위는 `gui_gridmenu.lua`의 progress helper 하나입니다. Build menu/FlowUI 쪽은 건드리지 않겠습니다.

## 답변 486

기록을 다시 보니 내가 놓친 핵심이 있습니다. 당시 대화의 “〈별도 프로젝트〉식”은 local matrix helper만이 아니라, DrawScreen 쪽도 `progressCellRect`를 지역 캡처해서 `dlistProgress`로 그리는 official/〈별도 프로젝트〉 흐름이었습니다. 지금 코드는 내가 direct draw로 바꿔놔서 그 기록과 정확히 같지 않습니다. 그 차이를 바로 맞춥니다.

## 답변 487

이제 구조는 네가 붙여준 당시 결론과 맞습니다: FlowUI 전역은 유지, Grid production progress는 local official matrix helper, DrawScreen은 〈별도 프로젝트〉처럼 `progressCellRect` 캡처 + `dlistProgress` 호출입니다. 문법과 현재 블록을 확인합니다.

## 답변 488

코드가 〈별도 프로젝트〉 블록과 같은 형태로 돌아온 것을 확인했습니다. 내가 바로 전 보고서를 direct draw 정책으로 바꿔놨기 때문에, 기록도 다시 현재 코드와 당시 대화 내용에 맞춰 고치겠습니다.

## 답변 489

보고서의 59-83줄과 통합 메모가 지금 코드와 반대로 되어 있었습니다. 바로 정리합니다.

## 답변 490

통합 메모도 같은 정책으로 맞춥니다.

## 답변 491

이제 마지막으로 Lua 문법과 현재 코드/기록의 핵심 줄을 확인합니다.

## 답변 492

맞아. 네가 붙여준 당시 대화 기준으로 다시 맞췄습니다.

내가 방금 잘못 가려던 `screen-space helper` 변경은 되돌렸고, 지금은 그때 결론 그대로입니다.

- `FlowUI` 전역 no-matrix는 유지
- `Grid menu` production progress만 local official-style `RectRoundProgressMatrix` 사용  
  gui_gridmenu.lua
- DrawScreen은 〈별도 프로젝트〉처럼 `progressCellRect` 캡처 + `dlistProgress` lifecycle 사용  
  gui_gridmenu.lua
- `LoadIdentity` 없음

보고서도 그 상태로 다시 고쳤고, 관련 Lua 문법 체크도 통과했습니다.

이번엔 “당시 대화의 실제 결론”에 맞춘 상태라, LuaUI reload 후 다시 progress 위치를 봐주세요.

## 사용자 493

좋아 해결됐다; 빨리 기록해놔 성공한 조합으로.

## 답변 494

해결 확인된 조합으로 바로 기록하겠습니다. 이번 기록은 “나중에 다시 헷갈리지 않게” 성공 조합과 실패 조합을 같이 못 박아둘게요.

## 답변 495

현재 문서는 이미 거의 맞는데, “사용자 확인 완료”가 아직 없습니다. 지금 그 사실을 검증 섹션과 정책 섹션에 명시해서, 이 조합을 성공 기준으로 잠그겠습니다.

## 답변 496

좋습니다. verification이 아직 “needed”로 되어 있어서 성공 확인으로 바꿉니다.

## 답변 497

통합 메모에도 “성공한 조합”을 명시합니다.

## 답변 498

성공 기록은 들어갔습니다. 마지막으로 문서에서 성공 조합과 verification 문구가 제대로 남았는지 확인만 하겠습니다.

## 답변 499

기록 완료했습니다. 성공 조합으로 명시해뒀어요.

핵심 기록 위치:

- thread-06d-gridmenu-progress-screen-matrix-note.md
- thread-06d-menu-progress-and-ordermenu-r2t-note.md

성공 조합은 이렇게 박아뒀습니다:

`Grid local official-style RectRoundProgressMatrix` + `〈별도 프로젝트〉/official progressCellRect + dlistProgress lifecycle` + `no LoadIdentity`.

그리고 “2026-06-06 사용자 확인 완료, factory/lab production progress alignment solved”로 verification도 바꿨습니다.

## 사용자 500

저걸 어떻게 해야 다이어트 시킬 수 있을까 코드 봐봐.

## 답변 501

`bar-macos-port` 기준으로 보겠습니다. 지금 “다이어트” 대상은 Grid menu 안에 복붙된 `RectRoundProgressMatrix` 덩어리로 이해했어요. 먼저 현재 코드에서 이 함수가 어디서 어떻게 쓰이는지, 그리고 기존 FlowUI helper와 얼마나 중복되는지 확인하겠습니다.

## 답변 502

지금 구조를 보니 “다이어트” 자체는 가능합니다. 다만 방금 성공한 조합이라, 바로 줄이다가 다시 깨뜨리는 것보다 어떤 줄을 줄일 수 있는지 먼저 분리해서 말할게요. 핵심은 GridMenu 안의 60줄짜리 `RectRoundProgressMatrix`가 official FlowUI helper 복사본이라는 점입니다.

## 답변 503

좀 더 정확히 보면 줄일 수 있는 후보는 두 가지뿐입니다. `dlistProgress`/`progressCellRect` 쪽은 〈별도 프로젝트〉 성공 조합이라 줄이면 안 되고, 줄일 수 있는 건 “복붙된 progress wedge 생성 코드”뿐입니다.

## 답변 504

봤어. 다이어트 대상은 딱 하나야.

현재 살찐 부분은 gui_gridmenu.lua의 `RectRoundProgressMatrix` 60줄짜리 복붙입니다. 반대로 progressCellRect + dlistProgress는 성공 조합의 핵심이라 건드리면 안 됩니다.

제일 좋은 다이어트 방향은:

1. `gui_flowui.lua`에 progress fan 생성 공통 함수를 하나 둔다.
2. 그 위에 두 wrapper를 만든다:
   - `RectRoundProgressNoMatrix`: Build menu용, 지금 성공한 baked screen-space 방식
   - `RectRoundProgressMatrix`: Grid menu용, official/〈별도 프로젝트〉식 matrix 방식
3. `gui_gridmenu.lua`에서는 60줄 helper를 삭제하고:
   ```lua
   local RectRoundProgressMatrix = WG.FlowUI.Draw.RectRoundProgressMatrix
   ```
   이것만 쓰게 한다.

즉, **GridMenu를 줄이려면 helper를 FlowUI로 올려야 하고**, 진짜 다이어트하려면 FlowUI 안에서도 “fan 계산”을 공통화해야 해요. 단순히 Grid에서만 줄이면 코드 위치만 옮기는 거고, 전체 코드량은 별로 안 줄어듭니다.

내 추천은 지금 바로 성공 조합을 흔들지는 말고, 다음 패스로 “FlowUI에 matrix/no-matrix dual helper + shared fan builder”를 만드는 방식입니다. `LoadIdentity`, direct draw, dlist 제거는 실패 조합으로 기록됐으니 다이어트 대상이 아닙니다.

## 사용자 505

다이어트해서 얻을 이익이 뭐냐

## 답변 506

지금 단계에서는 이익이 크지 않습니다.

얻는 이익은 주로:

- `gui_gridmenu.lua`에서 복붙 60줄 제거
- official `RectRoundProgress` 알고리즘 변경 시 한 곳만 수정
- Build/Grid progress 정책을 FlowUI에 명시해서 기록성이 좋아짐
- 나중에 다른 메뉴가 progress helper를 필요로 할 때 재사용 가능

하지만 단점도 있어요:

- 방금 성공한 조합을 다시 건드림
- FlowUI 공용 API가 늘어나서 영향 범위가 넓어짐
- Build menu와 Grid menu의 다른 전제가 다시 섞일 위험이 있음
- 지금 버그 해결에는 추가 이득이 없음

내 판단은: **지금은 다이어트하지 않는 게 낫습니다.**  
성공 조합을 고정해두고, 나중에 같은 progress helper가 세 번째로 필요해질 때 그때 공통화하는 게 더 안전해요.

## 사용자 507

그래 이제 남은 고쳐야 할 거 리스트 업 부탁해

## 답변 508

`bar-macos-port` 기준으로 지금까지의 06D 기록을 보고 남은 항목을 정리할게요. 방금 해결된 Grid progress는 완료 목록으로 빼고, 실제로 “아직 확인/수정 필요”인 것만 추려보겠습니다.

## 답변 509

보고서상 남은 건 꽤 선명합니다. 완료된 것과 미확인/수정 필요를 분리해서, 다음에 건드릴 순서까지 같이 정리하겠습니다.

## 답변 510

남은 건 이렇게 보면 될 것 같아요.

**우선순위 높음**

1. `Command/Order menu` 글자 흐릿함  
   이미 `ordermenuTex` 2x는 넣었지만, 네가 보기엔 아직 애매했습니다. 다음은 R2T 해상도만이 아니라 font size/좌표 정수 스냅, FBO blit/filter 쪽을 봐야 합니다.

2. `Unit Stats / i panel` 글자 흐릿함  
   본문이 안 나오는 문제는 예전 fix로 해결됐지만, 지금은 “선명도” 문제입니다. Order menu와 같은 R2T/font-cache 계열일 가능성이 큽니다.

3. `Ground AO Plates Features GL4` 확인  
   `Ground AO Plates GL4`는 확인됐고, Features 쪽은 아직 미확인입니다. wreck/heap/feature footprint/contact AO 같은 표시가 맞는지 봐야 합니다.

4. `Flanking Icons GL4` 확인  
   활성화해도 아직 눈에 잘 안 보인다고 했고, BYAR order상 기본 disabled라 조건을 만들어서 확인해야 합니다.

5. `API Unit Tracker GL4` 확인  
   보통 debug/devmode성이라 네가 보기 어렵습니다. 이건 내가 코드/옵션 경로를 보고 확인하는 쪽이 맞습니다.

**중간 우선순위**

6. DPAU scoped consumer 로그 확인  
   지금 시각적으로 많이 살아났지만, scoped consumer들에서 예전 `maximum output vertices`류 에러가 완전히 사라졌는지 로그로 한 번 정리해야 합니다.

7. `Build menu` progress 회귀 확인  
   현재 우리는 Grid menu를 쓰고 있고 Grid progress는 해결됐습니다. Build menu는 꺼져 있으니 당장 문제는 아니지만, 나중에 켜면 빠르게 회귀 체크만 하면 됩니다.

**06D 바깥 또는 보류**

8. 파란/빨간 feature/tree 이슈  
   이건 06C 소유로 기록되어 있습니다. 06D에서 새로 재현되면 관찰만 기록하고 넘기는 게 맞습니다.

9. `ctrlpanel.txt` candidate sync  
   현재 앱에는 fix가 있지만, 후보/재빌드 경로 동기화는 별도 provenance 작업입니다. 그래픽 polishing 본류는 아닙니다.

지금 바로 이어가면 나는 `Command/Order menu 글자 흐릿함`부터 보는 게 제일 자연스럽다고 봅니다. Grid progress처럼 UI/R2T 상태 문제일 가능성이 높고, 네가 바로 화면으로 판정할 수 있어요.

## 사용자 511

1,2 해결됐고, 아마 3도 됐을거야 그리고 기본 diasbled면 4도 됐어. 5는 내가 신경 쓸 수 없고 이제 끝난거로 쳐. 내가 나중에 3번 기회되면 보고 너한테 이야기 할게

## 답변 512

좋아, 그 기준으로 06D 남은 항목을 닫겠습니다. 특히 `Order menu/Unit Stats 선명도`, `Ground AO Features`, `Flanking`, `API Unit Tracker`를 “사용자 기준 종료”로 기록해둘게요.

## 답변 513

두 문서만 고치면 충분합니다. `thread-06d-menu-progress...`에는 1/2 완료를, `thread-06d-dpau...`에는 3/4/5 종료 기준을 반영하겠습니다.

## 답변 514

메뉴/텍스트 쪽은 닫았습니다. 이제 DPAU 남은 시각 확인 항목을 사용자 기준 종료로 바꾸겠습니다.

## 답변 515

이제 기록이 “남은 것 없음 / 3번은 watch-only”로 제대로 바뀌었는지 확인하고 마무리하겠습니다.

## 사용자 516

7번 grid menu가 기본이니 됐어. 그리고 6번은 로그 한 번 확인해줘. 마지막 실행한 로그 보면 될거야. 8, 9는 여기서 신경 쓸 일은 아닌 거 같다.

## 답변 517

좋아. 7번은 “Grid menu가 기본이라 06D에서는 종료”로 기록하고, 6번은 마지막 실행 로그에서 DPAU 쪽 예전 `maximum output vertices`류 에러가 남았는지 확인하겠습니다. 로그는 먼저 기록에 남은 경로를 보고, 필요하면 마지막 `infolog.txt`만 좁게 읽을게요.

## 답변 518

마지막 엔진 로그는 `〈로컬 파일〉`로 보입니다. 여기에 DPAU/GS 관련 오류가 남았는지 좁게 검색하겠습니다.

## 답변 519

마지막 `infolog.txt`는 2026-06-06 18:07:38 생성이고, 결론부터 말하면 예전 `maximum output vertices` 문자열이 아직 있습니다. 이제 이게 scoped DPAU 소비자에서 난 건지, 아직 06D 밖/미대상 GL4에서 난 건지 컨텍스트를 확인하겠습니다.

## 답변 520

로그 컨텍스트상 `maximum output vertices`는 아직 있지만, 06D에서 scoped NoGS로 옮긴 소비자들이 아니라 `Health Bars GL4`, `Map Edge Extension`, `DecalsGL4` 쪽입니다. 이건 “6번은 확인 완료: scoped DPAU 소비자 로그는 통과, 별도 GS 계열은 남음”으로 기록하는 게 맞아 보여요.

## 답변 521

이제 문서에 6번 로그 확인 결과를 반영하고, 7번은 “Grid menu 기본이라 06D 종료”로 바꾸겠습니다. 남아 있는 `Health Bars/Map Edge/Decals` GS 에러는 DPAU scoped consumer 문제가 아니라 별도 future graphics family로 적겠습니다.

## 답변 522

메뉴 쪽 7번은 닫았습니다. 이제 DPAU 로그 확인 결과를 추가합니다.

## 답변 523

기록 반영했습니다. 마지막으로 문서 상태와 로그 판정 문구만 확인하고 정리하겠습니다.

## 답변 524

정리 완료했습니다.

마지막 `infolog.txt` 확인 결과:

- scoped DPAU NoGS 소비자 쪽에서 새로 막히는 로그는 안 보입니다.
- `maximum output vertices`는 아직 남아 있는데, 출처가 06D에서 닫은 scoped DPAU 항목이 아니라 별도 GL4/GS 계열입니다:
  - `Health Bars GL4`
  - `Map Edge Extension`
  - `Decals GL4`

그래서 6번은 “로그 확인 완료, scoped DPAU 기준 active blocker 없음”으로 기록했습니다.

7번도 `Grid menu`가 기본이므로 06D에서는 종료로 기록했습니다. 8, 9는 여기서 신경 쓰지 않는 것으로 두었습니다.

수정한 기록:
- thread-06d-dpau-nogs-point-sprite-note.md
- thread-06d-menu-progress-and-ordermenu-r2t-note.md

## 사용자 525

자 그러면 
Health Bars GL4
Map Edge Extension
Decals GL4
이건 내가 06E에서 할 작업이니깐 hq-status.md 에게 06D에서 있던 일을 보고 해줘 또 같이 올리면 좋을 md도 만들거나 하고.

## 답변 526

좋아. `bar-macos-port` 기준으로 06D 종료 보고를 `hq-status.md`에 반영하고, 06E에서 바로 이어받기 좋은 별도 handoff md를 만들겠습니다. 먼저 `hq-status.md`의 현재 Thread 06 계열 상태와 06D 기록을 확인할게요.

## 답변 527

`hq-status.md`에는 아직 06D가 Current Thread State 표에 없고, Axis도 06C 중심으로 남아 있네요. 여기에 06D 완료 요약과 06E 예정 범위를 추가하고, 별도 06E handoff md에는 최신 로그 근거와 작업 경계까지 담겠습니다.

## 답변 528

타임스탬프는 현재 시스템 시간으로 맞춰 넣겠습니다. 그 다음 hq와 handoff를 같이 수정할게요.

## 답변 529

이제 `hq-status.md`를 수정합니다. 내용은 크게 세 가지예요: 06D 완료 행 추가, 06E planned 행 추가, 그리고 즉시 06E 범위를 `Health Bars GL4 / Map Edge Extension / Decals GL4`로 좁히는 handoff 링크 추가입니다.

## 답변 530

상단 출처 목록은 반영됐습니다. 다음은 06D/06E 상태표와 포커스 섹션을 업데이트하겠습니다.

## 답변 531

상태표에 06D 완료와 06E 예정이 들어갔습니다. 이어서 Axis B/C의 오래된 “06C later pass” 표현을 현재 흐름에 맞춰 좁혀둘게요.

## 답변 532

이제 06E handoff md를 새로 만들겠습니다. 06D에서 닫힌 것과 06E에서 볼 세 direct-GS family를 분리해서, 다음 스레드가 바로 시작해도 헷갈리지 않게 적어둘게요.

## 답변 533

handoff md가 생겼습니다. 이제 `hq-status.md` 안의 오래된 “06D owns...” 문구도 06D 완료/06E 인계 상태로 조금 정리하겠습니다.

## 답변 534

이 섹션은 06D 시작 규칙이라 그대로 두면 다음에 헷갈립니다. 06D 완료와 06E 시작 규칙으로 바꿉니다.

## 답변 535

`hq-status.md` 정리는 끝났고, 새 06E handoff도 만들었습니다. 마지막으로 링크/문구가 서로 맞는지 확인하겠습니다.

## 답변 536

검증 중 하나 더 보였습니다. `hq-status.md` 하단에 예전 “렌더 실패면 06C로 라우팅” 문장이 남아 있어서, 현재 구조에 맞게 “활성 그래픽 스레드로 라우팅, 06E는 direct-GS 세 가족”으로 고쳐둘게요.

## 답변 537

이 부분도 현재 06E 계획과 맞춰둡니다.

## 답변 538

최종 점검으로 `hq-status.md`와 새 handoff의 stale routing 문구가 남았는지 확인합니다.

## 답변 539

최종 점검에서 Axis A boundary에만 “Thread 06C”라는 오래된 라우팅 표현이 하나 남았습니다. 이것도 active graphics lane으로 바꿉니다.

## 답변 540

이제 정말 마지막으로 남은 06C/06E 라우팅 표현만 검색해보고 마무리할게요.

## 답변 541

하나 더 남았습니다. Thread 05 표의 과거 요약 안에 “06C로 라우팅”이라고 되어 있는데, 지금은 06E가 이어받으니 그 문장만 현재형으로 바꾸겠습니다.

## 답변 542

좋습니다. 이제 stale 라우팅 표현은 정리됐는지 한 번 더 확인합니다.

## 답변 543

정리해서 올렸습니다.

수정한 것:

- hq-status.md
  - 06D를 `complete-user-accepted-scoped-graphics-polishing`으로 보고
  - 06E를 `planned-direct-gs-family-restoration`으로 추가
  - 06E 범위를 `Health Bars GL4`, `Map Edge Extension`, `Decals GL4`로 명시
  - 06D에서 닫은 DPAU/menu/text 작업은 다시 열지 말라고 기록
  - 06C는 blue feature/tree monitor 쪽으로만 남김

- 새 handoff 문서 생성:
  thread-06e-direct-gs-handoff-from-06d.md

06E 문서에는 최신 `infolog.txt` 기준으로 남은 direct-GS 에러를 박아뒀습니다:

- `gui_healthbars_gl4.lua`: max output vertices `64`
- `map_edge_extension2.lua`: max output vertices `12`
- `gfx_decals_gl4.lua`: max output vertices `40`

그리고 추천 순서는 `Map Edge Extension` -> `Health Bars GL4` -> `Decals GL4`로 적었습니다. 06D는 이제 손 놓고, 06E에서 저 세 가족만 차례대로 보면 됩니다.

## 사용자 544

progress 표시가 회귀 가능한 상황인지 진단해줘

## 답변 545

`bar-macos-port` 기준으로, progress 표시가 어떤 조건에서 다시 깨질 수 있는지 코드/활성 override 기준으로 진단하겠습니다. 핵심은 “성공 조합이 여러 파일에 걸쳐 있어서 한쪽만 바뀌면 회귀 가능한가”를 보는 거예요.

## 답변 546

진단 결과: **현재 이 머신/현재 user-data 상태에서는 안정적이지만, 패키징/정리/업데이트 단계에서는 회귀 가능성이 꽤 있습니다.**

성공 조합이 한 파일짜리 fix가 아니라 세 가지 조건에 걸쳐 있어요.

- `gui_gridmenu.lua`: Grid production progress만 local `RectRoundProgressMatrix` 사용  
  gui_gridmenu.lua

- `gui_gridmenu.lua`: DrawScreen은 `progressCellRect + dlistProgress` lifecycle 유지  
  gui_gridmenu.lua

- `gui_flowui.lua` / `gui_buildmenu.lua`: Build menu 쪽 no-matrix 경로는 별도로 유지  
  gui_flowui.lua  
  gui_buildmenu.lua

**회귀 가능한 상황**

1. `gui_gridmenu.lua` override symlink가 제거되거나 official 파일로 돌아가면 회귀 가능성이 큽니다. official Grid menu가 현재 patched FlowUI no-matrix helper를 타면 다시 어긋날 수 있어요.

2. `RectRoundProgressMatrix`를 지우고 `WG.FlowUI.Draw.RectRoundProgress`를 다시 쓰면 회귀 가능성이 큽니다. 이게 우리가 성공 조합에서 일부러 분리한 지점입니다.

3. `dlistProgress + progressCellRect`를 direct draw로 바꾸면 회귀 가능성이 있습니다. 실제로 우리가 헷갈렸던 부분이고, 최종 성공은 〈별도 프로젝트〉/official dlist 형태였습니다.

4. `gl.LoadIdentity()`를 progress draw 주변에 넣으면 거의 확실히 깨집니다. 이전 테스트에서 progress가 사라졌습니다.

5. BAR.app clean rebuild / clean-machine / user-data 정리 때 위험합니다. 지금 fix는 `〈로컬 파일〉` symlink override로 살아 있습니다. 패키징된 앱 자체에 영구 반영된 상태는 아닙니다.

**현재 상태**

현재 symlink는 살아 있고 성공 조합을 가리킵니다. 그래서 지금 당장 회귀된 상태는 아닙니다. 다만 06E나 이후 정리에서 “user-data override 정리”, “FlowUI 다이어트”, “Grid menu official 재동기화”, “BAR.app 번들 반영”을 할 때는 반드시 progress smoke check가 필요합니다.

짧게 말하면: **현재는 안정, 구조적으로는 회귀 가능. 특히 패키징/정리 때 위험.**

## 사용자 547

특히 패키징/정리 때 위험. 이거 피하려면 어떻게 해야되지 그리고 왜 패키징/정리 과정을 우리가 하는거지?

## 답변 548

패키징/정리 때 위험한 이유는 지금 성공 상태가 **BAR.app 안에 들어간 정식 상태**가 아니라, user-data symlink override에 기대고 있기 때문이에요.

현재는 대략 이런 상태입니다:

```text
〈로컬 파일〉 Support/BAR/data/LuaUI/Widgets/gui_gridmenu.lua
  -> artifacts/thread-06d/〈개인·작업 식별자〉/gui_gridmenu.lua
```

즉, 내 컴퓨터의 현재 프로필에서는 잘 되지만, 나중에:

- user-data override를 정리하거나
- 깨끗한 프로필로 실행하거나
- BAR.app만 다른 곳에 옮기거나
- candidate/app 번들을 새로 만들면

이 override가 빠지면서 official 파일로 돌아가고 progress가 회귀할 수 있습니다.

피하는 방법은 이 순서가 안전합니다.

1. **accepted override manifest 만들기**  
   “이 파일들은 삭제하면 안 되는 성공 조합”이라고 sha/hash까지 기록합니다. 특히:
   - `gui_flowui.lua`
   - `gui_buildmenu.lua`
   - `gui_gridmenu.lua`

2. **BAR.app 번들 또는 candidate assets에 먼저 반영**  
   user-data symlink를 지우기 전에, 같은 내용이 앱이 읽는 bundled/candidate 경로에 들어가야 합니다.

3. **clean user-data 테스트**  
   symlink를 바로 삭제하지 말고 잠깐 disabled 이름으로 바꾼 뒤, BAR.app이 bundled copy만으로 progress를 정상 표시하는지 봅니다.

4. **통과 후에만 user-data override 정리**  
   bundled/candidate 쪽이 확인되기 전에는 symlink를 제거하면 안 됩니다.

5. **progress smoke check를 release checklist에 넣기**  
   “Grid menu 기본, vehicle/bot lab 생산 progress가 buildpic 안에 붙어 있는지”를 필수 체크로 둡니다.

우리가 패키징/정리를 해야 하는 이유는 최종 목표가 “지금 내 컴퓨터에서 user-data override로 돌아가는 상태”가 아니라 **BAR.app 하나가 재현 가능하게 작동하는 상태**이기 때문입니다.

지금 상태는 개발/진단으로는 좋아요. 하지만 release나 clean-machine 검증 기준에서는 부족합니다. user-data symlink, `〈로컬 파일〉` 절대경로, 이전 thread artifact 의존성이 남아 있으면 다른 환경에서 바로 깨질 수 있어요.

짧게 말하면:

**지금은 성공 조합을 user-data로 고정한 상태. 나중엔 이 성공 조합을 BAR.app/candidate 안으로 승격해야 함. 그 전까지 user-data 정리하면 안 됨.**
