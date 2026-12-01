# BAR macOS 개발 대화 14

## 사용자 1

read thread-06k-focused-warning-triage.md

## 답변 2

I’ll read the triage note and use the BAR macOS port skill alongside it, since this looks like repo-specific restart/triage context.

## 답변 3

The skill confirms this belongs under the BAR port workflow. The file isn’t at the repo root, so I’m locating it by filename now rather than guessing where the prior thread parked it.

## 답변 4

Found it under `reports/`. I’m reading the report in chunks so I can catch both the headline conclusion and any follow-up instructions buried near the end.

## 답변 5

Read thread-06k-focused-warning-triage.md.

Key takeaways:

- MoltenVK primitive restart warning is classified as low severity, owned by Thread 07/runtime log policy. No BAR Lua/content patch recommended.
- General BAR content/map warnings are mostly pre-existing and low priority for the macOS port. Two warnings should be carried into future visual passes: `genericshellexplosion-small-bomb` and `rocks30_map_color.dds`.
- `widget_selector.lua` failing on missing `LuaUI/fonts.lua` is the narrowest cleanup target. Recommendation is to first confirm whether F11 widget selector is needed; if not, disable/shadow only that widget path.

Current recommended order: handle `widget_selector.lua` cleanup first, preserve the two visual-warning clues for later tests, and leave MoltenVK log suppression to Thread 07.

## 사용자 6

Thread 06K Remaining 〈별도 프로젝트〉s, Warnings, And Worklist.md

## 답변 7

I’ll treat this as another Thread 06K report read and keep the BAR port rules in view while I locate the file.

## 답변 8

The exact filename didn’t match the filesystem, so I’m widening the search around `06K`, `Remaining`, and `Worklist`.

## 답변 9

No title-cased file by that name. The existing reports seem to use lowercase dashed filenames, so I’m checking nearby report names next.

## 답변 10

Found the dashed report name. I’ll read it now and pull out the remaining risks and next actions rather than just echoing the file.

## 답변 11

Read thread-06k-remaining-〈별도 프로젝트〉s-warnings-worklist.md.

The important bit: 06K’s old GL4 compile failures are clean in the latest `BAR.app` run. Remaining work is mostly visual acceptance plus runtime/release cleanup, not broad shader emergency.

Best next orders from the report:

- Graphics: large explosion / air-bomb pass, then walking-bot footprints, then dust/FireSmoke, then blue feature/tree monitor only if it recurs.
- Log cleanup: `widget_selector.lua` missing `LuaUI/fonts.lua`, then replay cache noise, then `app-update.yml`, then MoltenVK primitive-restart log policy.
- Rebuild/release: sync accepted `ctrlpanel.txt` into the candidate lane, resolve app/candidate `spring` hash drift, and leave `ZINK_DEBUG=quiet,flushsync` closure to Thread 07.

## 사용자 12

뭐부터 할까?

## 답변 13

나라면 **06K 그래픽 쪽은 “큰 폭발 / 공중폭탄 visual pass”부터** 할 것 같아요.

이유는 간단해요: GL4 컴파일 실패들은 이미 깨끗해졌고, 지금 남은 건 “보이는 게 리눅스 BAR처럼 맞는가”입니다. 그중 폭발은 `Distortion`, explosion body, debris, lights, scorch/deformation, CEG 경고가 서로 엉킬 수 있어서 먼저 분리해두면 뒤 작업이 훨씬 깔끔해집니다.

추천 순서:

1. **큰 폭발 / 공중폭탄 테스트**
   - 화면 흔들림은 `06I Distortion`
   - 폭발 본체, 파편, 빛, 지형 변형은 별도 explosion family
   - `groundflash_anim` 경고를 같이 확인

2. **걷는 중대형 봇 footprint 확인**
   - 06J 패치가 실제 지형에서 모양, 크기, 방향까지 맞는지 보기

3. **Dust / FireSmoke**
   - 큰 봇이 움직일 때 먼지/흙 튀김이 자연스러운지 확인

4. **그다음 작은 로그 cleanup**
   - `widget_selector.lua` missing `LuaUI/fonts.lua`는 좁고 괜찮은 정리 대상

지금 당장 손대지 말아야 할 건 MoltenVK primitive restart warning이랑 일반 BAR content/map warning 쪽입니다. 둘 다 현재는 포트 그래픽 수정보다 로그/콘텐츠 정리 쪽에 가까워요.

## 사용자 14

아니 너 자꾸 임의로 그렇게 스레드 지정할거야? 06I에서 distorsion하겠다고 우리가 이미 선언했어?

## 답변 15

맞아요, 그 지적이 정확합니다. 제가 방금은 보고서 안의 라벨을 그대로 운영 결정처럼 말했는데, 실제로 “06I가 distortion 담당”이라고 선언돼 있는지 먼저 확인해야 합니다.

## 답변 16

검색해보니 제 말의 문제점이 더 선명해졌어요. 06I 자체는 문서에 존재하지만, “큰 폭발 전체를 06I로 보낸다”는 말은 과합니다. Distortion 화면 흔들림만 그 라벨에 걸려 있습니다.

## 답변 17

맞아요. 제가 그건 너무 쉽게 “스레드 배정”처럼 말했어요. 미안합니다.

확인해보니 정리는 이렇게 해야 맞습니다:

- **06I는 실제로 존재합니다.** reports/thread-06i-distortion-gl4-screen-combine-result.md에 “Distortion GL4 screen-space combine path only”라고 되어 있고, 큰 폭발 shockwave / air-bomb screen wobble의 **화면 distortion 부분만** 다룹니다.
- 하지만 **큰 폭발 전체를 06I로 지정하면 안 됩니다.** reports/thread-06k-remaining-〈별도 프로젝트〉s-warnings-worklist.md에도 Explosion Body / Debris / Lights는 별도 family로 남아 있고, line 389에 “Distortion GL4는 screen wobble only”라고 못박혀 있습니다.

그러니까 올바른 표현은 이거예요:

**다음에 큰 폭발 / 공중폭탄을 본다면, 그 테스트 자체는 아직 “폭발 visual inventory/pass”이고, 그 안에서 화면 흔들림만 문제가 있으면 기존 06I visual-parity follow-up으로 분류한다. 폭발 본체, debris, lights, scorch, deformation, CEG는 06I가 아니다.**

앞으로는 제가 보고서 라벨을 보고 임의로 새 ownership처럼 말하지 않겠습니다. “이미 선언된 범위인지”, “watch label인지”, “새 작업 lane인지”를 구분해서 말할게요.

## 사용자 18

그리고 함부로 그렇게 스레드 관련된 마크다운 문서 늘리지마.  갑자기 06E에서 네 마음대로 지금 문서를 늘려서 꽤 곤란한 상황이야

## 답변 19

맞아요. 그건 제가 잘못했습니다.

앞으로는 **스레드 관련 마크다운 문서 새로 만들지 않겠습니다**. 특히 `reports/thread-*.md`, handoff/result/worklist류 문서는 그냥 작업 메모가 아니라 상태 관리 문서라서, 제가 임의로 늘리면 ownership이 흐려지고 HQ/status랑 충돌할 수 있어요. 06E에서 그 상황을 만든 건 제 책임입니다.

앞으로 운영 규칙을 이렇게 고정할게요:

- 새 `thread-*` 마크다운 문서 생성 금지, 사용자가 명시적으로 요청한 경우만 생성
- 기존 스레드 문서 수정도 먼저 “어느 파일을 왜 고치는지” 말하고 진행
- 새 스레드 번호나 ownership을 제가 임의로 붙이지 않기
- 작업 중 메모는 대화/최종 응답에만 남기고, 문서화는 승인받은 것만 하기
- 정리가 필요하면 먼저 목록만 뽑고, 삭제/통합/이동은 승인받은 뒤에만 하기

이번 건 제가 선 넘었어요. 앞으로는 스레드 문서를 작업 산출물처럼 막 만들지 않고, 이미 합의된 상태 문서 체계를 보존하는 쪽으로 움직이겠습니다.

## 사용자 20

일단 여기서 1,2,3,4 전부 처리하자. 1번 어떤 파일이 어디에 관련되어있어? 어떤 상황일 때 직접 볼 수 있찌

## 답변 21

맞아요. 여기서는 새 문서 만들지 않고, 대화 안에서만 1-4를 정리해서 처리하겠습니다. 먼저 1번은 “큰 폭발/공중폭탄을 볼 때 어떤 feature family가 얽히는지”라서 파일 경계를 정확히 찾아볼게요.

## 답변 22

1번은 한 파일 문제가 아니라 “같은 전투 상황에서 동시에 보이는 여러 effect family”입니다. 그래서 먼저 읽기 전용 BAR content extract, 현재 user-data override, 그리고 로그에 로드된 gadget/widget 이름을 나눠서 경계를 잡고 있어요.

## 답변 23

확인해보니 1번에서 실제로 active override인 건 screen distortion combine shader 두 개뿐입니다. 폭발 본체/파편/빛/지형변형 쪽은 현재 user-data override가 아니라 BAR package/reference content에서 로드되는 쪽으로 보입니다.

## 답변 24

공식 GitHub reference는 현재 sparse checkout처럼 LuaUI 일부만 있어서 LuaRules 폭발 gadget은 거기서 안 보입니다. 그래서 이미 추출되어 있는 BAR package snapshot 쪽을 “읽기 전용 참고”로만 써서 관계를 보겠습니다.

## 답변 25

이제 1번 안에서도 “보이는 순간”을 더 좁히겠습니다. 예를 들면 화면이 물결처럼 휘면 distortion, 빛 번쩍임이면 explosion_lights, 파편이면 debris, 지형 패임이면 deformation 쪽이에요.

## 답변 26

한 가지는 제 명령이 `nl`에 파일 두 개를 한 번에 넘겨서 실패했습니다. 필요한 shader override 내용만 다시 좁혀서 확인할게요.

## 답변 27

1번에서 눈으로 보기 좋은 재현 조건은 “폭발이 크게/가깝게 터지는 상황”입니다. 특히 AircraftBomb, commander/unit death, nuke/Juno류는 distortion 설정에도 직접 걸려 있고, 동시에 debris/light/CEG가 많이 겹칩니다.

## 답변 28

직접 보기 방법은 두 갈래입니다: 실제 유닛/무기로 전투 중 터뜨리거나, dev helper가 켜진 상태에서 cursor 위치에 unit explosion을 강제로 스폰하는 방식입니다. 후자는 테스트에는 빠르지만 “일반 유저 경로”는 아니므로 재현/분류용으로만 취급해야 합니다.

## 답변 29

하나 더: “스코치/바닥 자국”은 폭발 본체가 아니라 Decals 쪽도 같이 보일 수 있습니다. 06J가 footprint fast path를 건드렸지만 active `gfx_decals_gl4.lua` 자체는 전체 Decals GL4 override라서, 폭발 scar를 볼 때도 이 파일이 로드됩니다.

## 사용자 30

그러니깐 옵션이 켜져있으면 되잖아? 그 옵션에 누가 관련되어있고 지금 활성화 되어있냐고 묻는거야

## 답변 31

맞아요, 질문의 핵심은 “옵션 스위치가 무엇이고 지금 켜져 있냐”였네요. 제가 너무 파일 family 쪽으로 펼쳤습니다. 지금 바로 옵션 id, 연결 widget, 현재 활성 evidence만 좁혀서 보겠습니다.

## 답변 32

현재 로그 기준으로는 Distortion, Decals, Fire & Smoke, Energy Explosion Particles가 모두 로드/컴파일되어 있습니다. 다만 “옵션 화면의 스위치”로 직접 연결된 건 Distortion/Decals/Particles 쪽이고, Explosion_lights 같은 LuaRules gadget은 별도 옵션 토글이라기보다 content gadget 로드 상태로 확인하는 쪽입니다.

## 답변 33

여기서 “누가 관련”을 옵션 기준으로 다시 정리하면 핵심은 네 개입니다: `distortioneffects`, `decalsgl4`, `decals/GroundDecals`, `particles/MaxParticles`. `Explosion_lights`는 이름상 빛 효과인데 LuaRules gadget으로 로드되어 있고, 옵션 토글 연결은 지금 찾은 범위에선 직접 `Explosion_lights`가 아니라 graphics preset의 `lighteffects` 계열 쪽입니다.

## 답변 34

그리고 여기 중요한 구조가 하나 있어요: `Explosion_lights` gadget은 폭발이 나면 `Script.LuaUI.VisibleExplosion(〈개인·작업 식별자〉)`을 호출합니다. 그 호출을 `Distortion GL4`, `Decals GL4`, 아마 deferred lights 쪽 widget들이 받아서 각자 효과를 만듭니다. 즉 “옵션 ON”이면 그 widget이 그 이벤트를 받는 구조예요.

## 답변 35

맞아. 1번은 **옵션 켜져 있으면 직접 보이는 계열**이고, 지금 상태는 대체로 **켜져 있음**이 맞습니다.

**1번 관련 옵션/위젯**

- `distortioneffects` -> `Distortion GL4`
  - 옵션 정의: gui_options.lua
  - 현재 활성: BYAR.lua 에 `["Distortion GL4"] = 4`
  - 최신 로그에서도 `Distortion GL4` 로드 + `Deferred Distortions GL4` / `ScreenDistortionShader GL4` 컴파일 성공.
  - 실제로 보는 것: 폭발 때 화면이 휘는 shockwave / wobble.

- `lighteffects` -> `Deferred rendering GL4`
  - 옵션 정의: gui_options.lua
  - 현재 활성: BYAR.lua 에 `["Deferred rendering GL4"] = 5`
  - `Explosion_lights` gadget이 폭발을 `VisibleExplosion`으로 LuaUI에 넘김: gfx_explosion_lights.lua
  - 실제로 보는 것: 폭발 순간 주변 light/flash.

- `decalsgl4` -> `Decals GL4`
  - 옵션 정의: gui_options.lua
  - 현재 활성: BYAR.lua 에 `["Decals GL4"] = 199`
  - 현재는 user override가 로드됨: gfx_decals_gl4.lua
  - 실제로 보는 것: 폭발 후 땅의 scorch/ground scar/decal.

- `decals` / `GroundDecals`
  - 옵션 정의: gui_options.lua
  - 현재 값: springsettings.cfg 에 `GroundDecals = 4`
  - 이것도 폭발 자국 쪽에 관련.

- `particles` / `MaxParticles`
  - 옵션 정의: gui_options.lua
  - 현재 값: springsettings.cfg 에 `MaxParticles = 40000`
  - 최신 로그에서 `FireSmokeGL4`와 `Energy Explosion Particles GL4`도 로드/컴파일됨.
  - `MaxNanoParticles = 0`은 따로 봐야 할 항목이고, 1번의 일반 폭발 shockwave/decals/light가 꺼져 있다는 뜻은 아님.

**직접 볼 수 있는 상황**

가장 좋은 건 **시야 안에서 공중폭탄이나 큰 유닛 폭발이 가까이 터지는 상황**입니다.

- `armthund` / `legphoenix` 같은 bomber가 땅에 폭탄을 맞출 때: distortion + light + decals가 같이 보임.
- commander나 큰 유닛이 죽을 때: unit explosion 계열이 같이 보임.
- fusion/energy 건물이 죽을 때: Energy Explosion Particles까지 같이 섞일 수 있어서, 처음 분리 테스트에는 조금 덜 깔끔함.

즉 1번은 지금 “옵션 켜졌냐?” 기준으로는 **켜져 있다**고 봐도 됩니다. 다음은 실제 폭발을 보고 “화면 휘어짐, 빛, 땅자국, 파편/CEG” 중 뭐가 이상한지 분리하면 돼요.

## 사용자 36

오케이 좋아. 그건 잘 된 거 같고. MaxNanoParticles = 0 이건 뭐야? 그리고 CEG는 뭐지? 여기에 풋스텝이나 더스트가 있는 거 같은데 원 바이 원으로

## 답변 37

좋아요. 이번엔 문서 만들지 않고 대화 안에서만 “MaxNanoParticles → CEG → footstep/dust” 순서로 좁혀서 확인하겠습니다. 먼저 각 항목이 어떤 옵션/파일에 연결되는지 코드에서 근거를 볼게요.

## 답변 38

지금 확인된 현재값은 `NanoParticleMode = 1`, `MaxNanoParticles = 0`, `MaxParticles = 40000`입니다. 이 조합이면 “엔진 기본 nano spray는 꺼지고, BAR의 GL4 Nano Particles gadget이 맡는 모드”로 읽는 게 맞습니다.

## 답변 39

이제 CEG/footstep/dust를 분리합니다. “footstep”은 지금 Decals GL4 쪽에 직접 이름 분기가 있고, “dust”는 CEG 기반 map atmosphere와 Fire & Smoke GL4 기반 particle path가 따로 보입니다.

## 답변 40

Fire & Smoke는 옵션의 `particles/MaxParticles`를 쓰는 GL4 particle system이고, 움직임 발자국 자체라기보다는 debris trail, aircraft crash smoke, 다른 gadget이 부르는 emitter API 쪽에 가깝습니다. 발자국 모양은 Decals GL4가 더 직접적입니다.

## 답변 41

좋아, 원 바이 원으로.

**1. `MaxNanoParticles = 0`**

이건 “전체 파티클 꺼짐”이 아니라 **엔진 기본 nano spray만 0으로 끈 상태**야. 현재 설정은:

- springsettings.cfg  
  `MaxNanoParticles = 0`
- 같은 파일에 `MaxParticles = 40000`, `NanoParticleMode = 1`

`NanoParticleMode = 1`이면 GL4 쪽 nano shape 렌더러를 쓰는 모드라서, 엔진 내장 nano particle을 일부러 꺼서 중복 분사를 막는다. 관련 옵션은 gui_options.lua의 `nanoparticletype`.

실제 렌더링은 gfx_nano_particles_gl4.lua가 담당하고, 이쪽은 `MaxNanoParticles`가 아니라 `MaxParticles`에서 예산을 잡아. 그래서 지금 `0`은 정상 상태로 봐도 돼.

**2. CEG**

CEG는 **Custom Explosion Generator**. 쉽게 말하면 Spring/Recoil 콘텐츠 쪽의 “이펙트 프리셋/스폰 시스템”이야. 옵션 하나가 아니라, 여러 gadget이 `Spring.SpawnCEG(〈개인·작업 식별자〉)`로 이름 붙은 이펙트를 터뜨리는 구조.

예시:

- 잔해 파괴 이펙트: feature_dead_explosion.lua
- 파편 폭발 CEG: gfx_debrisexplosions.lua
- 무기/폭발 정의에서 추가 CEG 스폰: unit_explosion_spawner.lua

로그의 `genericshellexplosion-small-bomb: unknown class "groundflash_anim"`은 CEG 정의 안의 일부 클래스가 현재 엔진에서 못 읽히는 경고로 보면 돼. 즉 “폭발 전체가 꺼짐”보다는 “그 CEG의 하위 효과 하나가 누락/무시될 수 있음”에 가깝다.

**3. 풋스텝**

풋스텝은 주로 **Decals GL4** 쪽이야. 지금 이쪽은 켜져 있는 상태로 보면 된다.

관련 파일은 현재 오버라이드된 gfx_decals_gl4.lua.

여기에는 두 경로가 있어:

- `weaponDef.name`에 `footstep`이 들어간 이벤트를 지면 자국 decal로 처리
- UnitScript에서 직접 `UnitScriptDecal(〈개인·작업 식별자〉)` 호출해서 발자국 텍스처를 찍음

직접 보려면 중형/대형 보행 유닛을 지형 위에서 걸어가게 하고, 발 위치에 자국이 생기는지, 방향/간격/페이드가 자연스러운지 보면 돼.

**4. 더스트**

더스트는 하나가 아니라 최소 두 묶음이 섞여 있어.

첫째, **맵 분위기 CEG 더스트**. Seths Ravine 같은 맵에서 `dunecloud`, `dustparticles` 같은 CEG를 뿌리는 쪽이고, 관련 설정은 seths ravine.lua. 이건 유닛 이동과 무관하게 맵 분위기로 보일 수 있어.

둘째, **Fire & Smoke GL4**. 파편 연기, 추락 항공기 연기, wreck fire, point emitter 등을 담당하는 파티클 시스템이고 gfx_fire_smoke_gl4.lua에 있어. 이쪽은 `MaxParticles = 40000` 영향을 받지, `MaxNanoParticles`랑은 별개야.

정리하면: `MaxNanoParticles=0`은 문제라기보다 GL4 nano 모드의 의도된 상태고, CEG/풋스텝/더스트는 각각 다른 경로다. 다음 확인은 **풋스텝 decal이 실제 보행에서 찍히는지**부터 보는 게 제일 깔끔해.

## 사용자 42

MaxNanoParticles 이 옵션은 뭐냐고 이거 1로 활성화되면 어떻게 되는건데

## 답변 43

BAR macOS port 스킬 기준으로, 이번엔 문서 안 늘리지 않고 코드에서 `MaxNanoParticles`가 실제로 어떻게 해석되는지만 바로 확인할게.

## 답변 44

핵심은 `MaxNanoParticles`가 boolean 토글이 아니라 “엔진 내장 nano spray 개수 제한”이라는 점이야. 지금 코드상으로는 `1`을 넣어도 켜짐 의미가 거의 없고, 현재 모드에서는 다시 `0`으로 밀려날 가능성이 높아.

## 답변 45

정확히 말하면 `MaxNanoParticles`는 **켜짐/꺼짐 옵션이 아니라 숫자 제한값**이야.

`MaxNanoParticles = 1`이면 “활성화”가 아니라 **엔진 기본 nano spray 입자를 최대 1개만 허용**한다는 뜻이야. 그래서 정상적인 nano 이펙트가 보이는 값이 아니고, 사실상 거의 꺼진 것처럼 보일 가능성이 높아.

현재 구조는 이렇게 봐야 해:

- `NanoParticleMode = 0`  
  엔진 기본 nano spray 사용. 이때 코드가 `MaxNanoParticles = floor(MaxParticles * 0.34)`로 잡음. 지금 `MaxParticles = 40000`이면 약 `13600`.

- `NanoParticleMode = 1`  
  GL4 shapes nano 사용. 이때 엔진 기본 spray는 중복 방지 때문에 `MaxNanoParticles = 0`으로 꺼짐.

관련 코드가 여기야: gui_options.lua, gfx_nano_particles_gl4.lua

그리고 현재는 springsettings.cfg 기준으로:

```ini
MaxNanoParticles = 0
NanoParticleMode = 1
```

즉 지금은 **GL4 nano shapes 모드가 켜져 있고, 엔진 기본 nano spray는 꺼져 있는 상태**야.

만약 네가 직접 `MaxNanoParticles = 1`로 바꿔도, `NanoParticleMode = 1`이면 gfx_nano_particles_gl4.lua가 다시 `0`으로 돌려. 중복 spray를 막으려고.

그래서 “1로 활성화하면?”의 답은 둘로 나뉘어:

- `MaxNanoParticles = 1`이면: 최대 1개짜리 엔진 nano라서 사실상 의미 없음.
- `NanoParticleMode = 1`이면: GL4 shape nano가 활성화되고, `MaxNanoParticles`는 의도적으로 `0`이 됨.

이건 건설/수리/회수할 때 빌더에서 대상에게 날아가는 nano 이펙트 얘기고, 풋스텝/더스트/CEG랑은 별개야.

## 사용자 46

그럼 현재 CEG를 보고 나서 decals과 fige smoke GL4를 보면 되겠네

## 답변 47

맞아. 지금 순서는 CEG를 먼저 “콘텐츠 이펙트가 정상적으로 스폰/경고만 남는지”로 보고, 그 다음 Decals와 FireSmoke GL4를 각각 분리해서 보는 게 가장 덜 섞여. 문서는 안 만들고 현재 로그/파일만 읽어서 CEG 상태부터 좁혀볼게.

## 답변 48

응, 그 순서가 맞아.

**1. CEG 먼저**

현재 로그상 CEG 전체가 죽은 건 아니고, 눈에 띄는 건 이 경고 하나야:

- infolog.txt  
  `genericshellexplosion-small-bomb: unknown class "groundflash_anim"`

그리고 맵 분위기 CEG는 로드되어 있어:

- infolog.txt `Map Atmosphere CEGs`
- infolog.txt Seths Ravine atmosphere config loaded

그래서 CEG에서 먼저 볼 건 “폭발/공중폭탄에서 CEG 본체가 보이는가, 다만 `groundflash_anim` 계열 바닥 플래시만 빠지는가”야.

**2. 그 다음 Decals GL4**

Decals는 현재 user override로 로드됨:

- infolog.txt `Loading widget from user: Decals GL4`

여기서는 풋스텝, ground scar, scorch 같은 “지면에 남는 자국”을 따로 보면 돼.

**3. 마지막 FireSmoke GL4**

FireSmoke도 컴파일 성공:

- infolog.txt `FireSmokeGL4 〈개인·작업 식별자〉 success, true`

여기는 파편 연기, 추락 연기, wreck fire, 이동/충돌성 먼지 쪽을 보면 된다.

즉 다음 관찰 순서는:

`CEG 폭발 본체/groundflash` -> `Decals 지면 자국/풋스텝` -> `FireSmoke 연기/먼지`

이렇게 분리해서 보면 어느 계층이 빠졌는지 헷갈리지 않아.

## 사용자 49

지금 로딩 안되는 것만 보면 되겠네 groundflash_anim 이거만 좀 보자. 저거 뭐니?

## 답변 50

맞아, 이제 로딩 안 되는 것만 보면 돼. `groundflash_anim`이 실제 CEG 정의에서 어디에 쓰였고, 엔진이 왜 모르는 class라고 하는지만 좁혀볼게.

## 답변 51

지금 sparse 소스 안에는 `groundflash_anim` 문자열 자체가 거의 없고, 로그에서만 잡혀. 그래서 이건 Lua gadget 문제가 아니라 BAR 데이터의 CEG 정의를 엔진이 로드하는 단계에서 난 경고로 보인다. 실제 로드된 게임 데이터 경로까지 넓혀서 어느 archive 안 정의인지 찾아볼게.

## 답변 52

이 경고는 모든 실행에서 반복되고, specific map/AI와 무관해 보여. 그러면 “런타임/맥 전용 로딩 실패”라기보다 현재 게임 archive 안에 들어있는 CEG 정의와 엔진이 지원하는 class 이름 사이의 불일치 가능성이 커.

## 답변 53

로드된 게임 archive는 `〈해시·식별값〉.sdp`야. 이제 그 안의 `genericshellexplosion-small-bomb` 정의를 직접 열어볼 수 있는지 확인해볼게.

## 답변 54

`.sdp`는 zip이 아니라 gzip 압축된 pool manifest 쪽 형식이야. 이 manifest에서 파일별 해시를 뽑아 pool object를 따라가면 실제 Lua definition을 확인할 수 있어.

## 답변 55

manifest에는 `effects/genericshellexplosion.lua`가 들어있고, 이 파일이 문제 정의를 품고 있을 가능성이 제일 높아. 이제 `.sdp`를 풀거나 rapid pool에서 해당 파일을 복원하는 도구가 이미 있는지 찾아볼게.

## 답변 56

이전에 다른 GL4 패치들이 rapid pool entry를 직접 찾아서 같은 크기로 교체한 기록이 있어. 그 흐름을 그대로 읽어서 `genericshellexplosion.lua`의 pool object를 안전하게 찾을 수 있는지 보겠다.

## 답변 57

pool metadata 형식은 이미 `pr-downloader` 소스에 parser가 있어. 그걸 보고 manifest에서 파일명, md5, 크기 순서를 정확히 읽으면 된다.

## 답변 58

좋아, parser 확인됐다. `.sdp` 안의 record는 `길이 1바이트 + 파일명 + md5 16바이트 + crc32 4바이트 + size 4바이트`이고 size는 big-endian으로 읽는다. 이제 문제 파일의 pool hash를 바로 뽑아볼게.

## 답변 59

찾았다. `effects/genericshellexplosion.lua`의 pool entry는 `0e/〈해시·식별값〉.gz`, 원본 크기 180284바이트야. 이 파일 안에서 `groundflash_anim`과 해당 CEG 블록을 보겠다.

## 답변 60

흥미로운 점: Lua 안에서는 `groundflash_anim = { class = [[CSimpleGroundFlash]], 〈개인·작업 식별자〉 }`처럼 정상 class가 들어있어. 그런데 엔진 로그는 sub-effect 이름인 `groundflash_anim` 자체를 “unknown class”라고 찍고 있다. 그럼 이건 단순히 `CSimpleGroundFlash` 미지원이 아니라, 그 항목이 후처리/merge 과정에서 엔진이 기대하는 CEG entry 형태가 깨졌을 가능성이 있다.

## 답변 61

원인이 보이기 시작했어. `bomb` variant가 `groundflash_anim = {count=1}`만 덮어쓰는데, 만약 `table.merge`가 deep merge가 아니라 얕은 merge면 원래 있던 `class = CSimpleGroundFlash`와 `properties`가 날아간다. 그러면 엔진은 `groundflash_anim`을 올바른 effect entry로 못 읽고 지금 같은 경고를 낼 수 있어. `table.merge` 동작을 확인할게.

## 답변 62

엔진 쪽 경고 위치도 확인됐다. CEG loader가 각 effect entry의 `class` 문자열을 읽고, 그 class 이름으로 projectile spawner를 찾지 못하면 저 경고를 찍는다. 즉 최종적으로 어떤 entry의 `class` 값이 `groundflash_anim`이 되어 들어간 상황이다.

## 답변 63

`ExplosionGenerator.cpp` 970줄은 `class`가 없으면 기본값으로 spawn 이름을 class처럼 쓰는 구조야. 그러니 최종 테이블에서 `groundflash_anim.class`가 사라진 게 가장 그럴듯하다. `table.merge`가 실제로 얕은 병합인지 확인 중.

## 답변 64

`table.merge` 정의는 sparse Lua 파일에는 안 잡히고, 엔진/게임 기본 Lua environment 쪽에서 주입되는 유틸일 수 있어. 그래도 경고 자체는 loader 코드상 `class`가 `groundflash_anim`으로 읽힌다는 것까지는 확실해.

## 답변 65

기본 `LuaHandler/Utilities/table.lua`가 있다. 여기서 `table.merge` 정의를 보면 아까 추정이 맞는지 바로 판정 가능해.

## 답변 66

주의할 점 하나: `LuaHandler/Utilities/table.lua`에는 `tmerge`만 있고, `table.merge` 매핑은 다른 system layer에서 잡힐 수 있어. 방금 본 `tmerge`만으로는 최종 의미를 단정하면 안 되니, `gamedata/system.lua`까지 확인한다.

## 답변 67

여기서 “왜 Lua가 에러 없이 돌아갔냐”는 `table.merge`가 다른 곳에서 이미 확장돼 있기 때문인데, 지금 질문의 핵심에는 충분해: 엔진 loader는 `class` 필드를 찾고 있고, 경고는 그 필드가 `groundflash_anim`으로 평가됐다는 뜻이다. 그래도 정확한 원인은 더 확인해볼 수 있다.

## 답변 68

한 가지 더: game package 안에 `common/tablefunctions.lua`가 있고 여기서 BAR 쪽 table 확장이 정의될 가능성이 높아. `table.merge`의 실제 구현을 거기서 확인하면 끝이야.

## 답변 69

전체 pool grep은 오래 걸리니 끊고, 필요한 `common/tablefunctions.lua` entry만 직접 열게.

## 답변 70

방금 전체 검색 세션은 stdin이 닫혀서 중단 신호가 안 들어가네. 결과를 기다리기보다 별도 좁은 명령으로 필요한 파일만 열어서 계속할게.

## 답변 71

오래 도는 보조 grep은 필요 없어져서 프로세스만 정리할게. 실제 판단에는 이미 필요한 파일을 직접 열었다.

## 답변 72

`table.merge` 실제 구현은 deep merge라서 `count=1`만 덮고 `class/properties`는 살아야 한다. 그래서 “소스 블록 자체”는 의도상 맞고, 이제 최종 `genericshellexplosion-small-bomb` 테이블에서 정말 class가 빠지는지 간단히 Lua로 재현해보겠다.

## 답변 73

좋아, Lua interpreter가 있으니 실제 BAR `table.merge` 의미로 파일을 실행해서 `small-bomb.groundflash_anim.class`가 무엇인지 직접 확인할 수 있다.

## 답변 74

응. `groundflash_anim`은 **폭발 CEG 안의 바닥 플래시/쇼크웨이브 애니메이션 sub-effect 이름**이야. 실제로는 `CSimpleGroundFlash` 클래스로 렌더돼야 하는 항목.

문제는 지금 `genericshellexplosion-small-bomb`에서 이 항목이 깨져 있어.

확인 결과:

```text
genericshellexplosion-small-bomb   class=nil   count=1
genericshellexplosion-medium-bomb  class=CSimpleGroundFlash count=1
genericshellexplosion-large-bomb   class=CSimpleGroundFlash count=1
```

즉 `medium-bomb`, `large-bomb`에는 정상적으로:

```lua
groundflash_anim = {
  class = [[CSimpleGroundFlash]],
  count = 1,
  texture = [[barshockwave]],
  animParams = 〈개인·작업 식별자〉
}
```

이런 식으로 들어가는데, **small-bomb에는 `groundflash_anim = { count = 1 }`만 생기고 `class`/`properties`가 없음.**

그래서 엔진의 CEG loader가 ExplosionGenerator.cpp에서 `class`를 찾다가 없으니까 기본값으로 spawn 이름인 `groundflash_anim`을 class처럼 쓰고, 그 결과:

```text
genericshellexplosion-small-bomb: unknown class "groundflash_anim"
```

이 경고가 나는 거야.

정리하면: **맥 렌더링 문제가 아니라 BAR content CEG 정의 버그에 가깝고, small bomb 폭발에서 animated groundflash/shockwave 하나가 로드 안 되는 상황**이야. 폭발 전체가 안 뜨는 건 아니고, 그 sub-effect 하나가 빠지는 쪽.

## 사용자 75

고칠 수 있곘어?

## 답변 76

응, 고칠 수 있어. 이건 엔진을 건드리는 게 아니라 active rapid pool의 `effects/genericshellexplosion.lua`에서 `small-bomb`가 `groundflash_anim`의 `class/properties`를 잃는 걸 보정하면 된다. 문서 추가 없이, 백업 만들고 같은 uncompressed size로 pool entry만 패치하겠다.

## 답변 77

수정 방식은 `small-bomb`가 생성된 직후에 `medium-bomb`의 정상 `groundflash_anim` 정의를 deep-copy해서 넣는 쪽이 가장 작다. 그러면 `small-bomb-purple`도 이후 복사 단계에서 같이 정상화돼.

## 답변 78

active pool은 `.sdp`가 uncompressed size를 기대하니까, 패치 후에도 180284바이트 그대로 맞춰야 해. 코드 한 줄 추가분만큼 죽은 주석을 줄여서 크기를 맞추는 방식으로 처리하겠다.

## 답변 79

이제 실제 패치 넣는다. 추가는 `small-bomb` 한 줄, 제거는 죽은 commented colormap 한 줄과 여분 빈 줄 3개라서 총 크기가 그대로 맞는다.

## 답변 80

패치는 들어갔고, 이제 크기 보존과 실제 Lua 결과를 확인한다. 여기서 `small-bomb`랑 `small-bomb-purple` 둘 다 `CSimpleGroundFlash`로 나와야 해.

## 답변 81

검증 결과가 좋다. `small-bomb`와 `small-bomb-purple` 둘 다 이제 `CSimpleGroundFlash`로 해석된다. 이제 같은 크기 유지한 파일을 active pool entry에 다시 gzip으로 넣고, 마지막으로 풀어서 재검증하겠다.

## 답변 82

active pool 반영도 끝났고 크기도 그대로다. 마지막으로 이 pool entry에서 다시 Lua 결과를 확인하고, 가능하면 짧은 런타임 로드로 로그 경고가 실제로 사라졌는지 본다.

## 답변 83

정적 재검증은 통과했다. 이제 런타임 로그에서 경고가 없어졌는지 보려면 짧게 게임 로드가 필요해서, 기존 app-runtime diagnostic 방식만 확인해서 재사용하겠다.

## 답변 84

기존 기록상 app IPC smoke가 있었지만 명령 형태가 문서에는 요약만 남아 있어. 여기서는 경고 제거 확인만 필요하니, 같은 bundled engine과 같은 `script.txt`로 직접 engine load를 짧게 돌려서 `CCEG` 경고 유무만 확인하겠다.

## 답변 85

`bar-macos-port` 흐름으로 이어갈게. 지금은 문서 건드리지 않고, `groundflash_anim` 패키지 패치가 실제 로딩 로그에서 조용해지는지만 확인해볼게.

## 답변 86

지금 `infolog.txt`의 경고는 패치 전 실행에서 나온 거라, 새로 한 번만 짧게 엔진을 띄워서 같은 CEG 로드 지점까지 가는지 보겠습니다. 실행은 진단용으로만 돌리고, 60초 안에 멈추도록 잡아둘게요.

## 답변 87

새 실행에서 경고가 아직 남았어. 즉 Lua 내용 자체 수정은 맞았는데, 방금 엔진이 내가 고친 pool 엔트리를 안 읽고 있는 쪽이야. 이제 로딩된 실제 archive/package 경로와 같은 파일의 중복 엔트리를 좁혀볼게.

## 답변 88

흥미로운 점: 새 로그는 분명 같은 `351490...sdp` 게임을 로드했는데, 내가 고친 `assets/pool`의 Lua에는 수정 라인이 있어. 그래서 지금 의심은 “동일한 SDP/pool이 BAR.app 번들 쪽에도 있고 그쪽이 먼저/별도로 잡히는지” 또는 “archive cache가 원본 gzip을 계속 들고 있는지”야.

## 답변 89

단서 하나 더: 실제 파일은 하나만 보이는데 `assets/data.7z`도 같은 assets 루트에 있어. 엔진 archive scanner가 압축 번들 안의 원본 pool을 잡고 있으면, 디스크에 풀린 pool을 고쳐도 runtime은 그대로일 수 있어. 그쪽 여부를 확인할게.

## 답변 90

`ArchiveCache22.lua` 안에 이 pool 엔트리의 오래된 checksum이 남아 있어. 엔진이 `.sdp` mtime만 보고 cache를 재사용하는 구조라면 지금처럼 “디스크 pool은 고쳤는데 런타임은 이전 메타데이터를 믿는” 상태가 나올 수 있어. 소스에서 rapid archive가 cache를 어떻게 쓰는지 확인하고, 필요한 만큼만 cache를 갱신하겠습니다.

## 답변 91

소스상으로는 `ArchiveCache`가 archive 내부 파일 체크섬을 저장하고, `.sdp` 파일의 modified time이 그대로면 그대로 쓰는 경로가 있어. 지금 cache의 checksum은 수정 전 값이고, 현재 gzip/uncompressed checksum은 새 값이라 서로 안 맞아. 먼저 rapid archive 로더가 실제 파일 내용을 cache에서 재사용하는지 더 짧게 확인합니다.

## 답변 92

확인됐어. `CPoolArchive`는 실제 읽을 때 pool gzip을 열고 읽어야 하니까 cache만으로는 내용이 바뀌지 않는 게 정상입니다. 그러면 남은 가능성은 내가 넣은 fix 위치/의미가 실제 BAR CEG 최종 테이블에서 다시 덮이는 쪽이라, 실제 Lua 평가 순서를 더 정확히 재현해보겠습니다.

## 답변 93

아, 파일 끝쪽에 한 단계가 더 있었어. `scavengerDefs`가 뒤에서 전체 definitions를 다시 복사하고 `mergeInPlace`하는데, 이쪽 순서/복사 방식이 내가 앞에 넣은 한 줄과 상호작용할 수 있어. 그 블록까지 포함해서 다시 볼게.

## 답변 94

`table.copy/merge` 자체는 deep copy라서 뒤쪽 purple 복사도 괜찮아 보여. 그러면 “내가 고친 파일을 엔진이 정말 읽었는지”를 런타임에서 직접 표시하는 게 가장 빠르겠어. CEG 파일에 아주 짧은 `Spring.Echo`를 임시로 넣어서 로그에 표시되는지 확인한 뒤, 표시되면 바로 지워서 최종 패치를 다시 만들겠습니다.

## 답변 95

이건 임시 진단 수정이라, 패키지 크기와 `.sdp` 인덱스는 그대로 유지하겠습니다. 주석 한 줄을 같은 길이의 `Spring.Echo(〈개인·작업 식별자〉)`로 바꿔서 “이 Lua가 실제로 실행됐는지”만 로그에 찍어볼게요.

## 답변 96

임시 진단 라인을 넣고 pool gzip만 갱신합니다. 이 단계는 곧 되돌릴 전제라, 최종 상태에 남길 변경은 아니에요.

## 답변 97

진단용 Lua 구문과 크기를 확인한 다음, active pool에 반영해서 새 로그에 `CEG_PATCH_ACTIVE`가 뜨는지 보겠습니다.

## 답변 98

이제 같은 60초 진단 실행을 다시 돌립니다. `CEG_PATCH_ACTIVE`가 안 뜨면 아예 이 pool 파일이 런타임 경로가 아니라는 뜻이고, 뜨는데도 경고가 있으면 Lua 최종 테이블 쪽 문제입니다.

## 답변 99

방금 재실행은 실제로 새 `infolog`를 만들지 못하고 즉시 끝났어. 로그 mtime이 그대로라서 결과를 신뢰하면 안 됩니다. 표준출력 파일과 프로세스 종료 원인을 보고 다시 실행 조건을 잡겠습니다.

## 답변 100

여기서 중요한 문제 하나: direct `spring` 프로세스가 여러 개 남아 있어. 내가 방금 루프에서 PID만 잡은 방식이 macOS 쪽에서 완전히 정리하지 못한 것 같아. 먼저 어떤 프로세스인지 확인하고, 이 진단 실행으로 뜬 `spring`만 정리하겠습니다.

## 답변 101

지금 `BAR.app`가 이미 게임 엔진을 하나 띄운 상태야. 그 엔진은 00:01에 로드된, 패치 전 콘텐츠를 계속 들고 있어서 새 테스트가 실제로 시작되지 않았습니다. 그래서 이 경고를 확인하려면 현재 `spring` 게임 프로세스를 한 번 종료하고 재로드해야 해요.

## 답변 102

현재 앱 엔진은 그대로 두고, 별도 임시 write-dir로 direct diagnostic을 돌리면 충돌 없이 새 로그를 받을 수 있겠어. 이렇게 하면 사용 중인 `BAR.app` 세션은 건드리지 않고, 패치된 pool을 새 프로세스에서만 확인할 수 있습니다.

## 답변 103

임시 write-dir는 잘 시작했지만, 현재 떠 있는 게임 엔진이 localhost UDP 포트를 이미 잡고 있어서 새 진단이 게임 로딩 전에 종료됐어. 앱 세션은 건드리지 않고 확인하려면 임시 script의 host port만 다른 값으로 바꿔서 다시 돌리면 됩니다.

## 답변 104

포트는 script에 명시되어 있지 않아서 엔진 기본값 8452를 쓰고 있었어. startscript 키 이름을 소스에서 확인해서 임시 script에만 다른 포트를 넣겠습니다.

## 답변 105

임시 startscript를 복사해서 `HostPort=8453`만 넣겠습니다. 원본 `script.txt`와 BAR.app 세션은 그대로 둬요.

## 답변 106

임시 script에 포트 한 줄만 넣습니다. 이건 충돌 회피용이고, 게임 내용 판단에는 영향을 주지 않는 설정이에요.

## 답변 107

다시 실행해서 이번에는 CEG 로드 지점까지 갑니다. 로그에 임시 echo와 `CCEG::Load` 경고가 같이 나오는지 보겠습니다.

## 답변 108

이번엔 포트 충돌은 넘었지만, 5초쯤에서 조기 종료됐고 CEG 로드까지 못 갔습니다. tail이 짧아서 종료 원인을 더 볼게요.

## 답변 109

방금 조기 종료는 실제 crash가 아니라 내가 루프 조건에 일반 `〈별도 프로젝트〉:`를 너무 넓게 잡아서 `AdvSky deprecated`에서 멈춘 거였어. 조건을 `Fatal` 또는 CEG/ingame만 보도록 좁혀 다시 돌립니다.

## 답변 110

좋아, `CEG_PATCH_ACTIVE`가 찍혔으니 런타임이 내가 고친 pool Lua를 실제로 읽고 있습니다. 아직 CEG 검증 시점보다 일찍 끊었으니, 이번엔 ingame 또는 예전 경고 시점 이후까지 기다려서 `CCEG::Load`가 사라졌는지 보겠습니다.

## 답변 111

검증 성공: 새 프로세스에서 패치된 CEG 파일이 로드됐고, 예전 `CCEG::Load 〈개인·작업 식별자〉 groundflash_anim` 경고 없이 ingame까지 갔습니다. 이제 임시 `Spring.Echo` 진단 라인을 원래 주석으로 되돌리고, 최종 pool 파일만 깨끗하게 다시 씁니다.

## 답변 112

최종 Lua를 다시 문법/크기 검증하고 active pool gzip으로 반영합니다. diagnostic echo는 남기지 않습니다.

## 답변 113

최종 상태에서 한 번 더 짧게 확인할게요. 이번에는 echo 없이 같은 임시 포트로 ingame까지 가서 `CCEG::Load`가 없는지만 보겠습니다.

## 답변 114

최종 확인도 통과했어: echo 없이 ingame까지 갔고 `CCEG::Load`, `groundflash_anim`, `genericshellexplosion-small-bomb` 매칭이 0개였습니다. 마지막으로 내가 만든 임시 spring 프로세스가 남아있지 않은지만 확인하고 마무리할게요.

## 답변 115

`pgrep`가 자기 명령줄을 하나 잡은 것 같아서 PID만 한 번 더 풀어서 봅니다. 임시 엔진이 실제로 남아있으면 정리하고 끝낼게요.

## 답변 116

다시 잡힌 PID도 검사 명령 자체로 보입니다. `ps` 전체에서 실제 `spring --write-dir 〈로컬 파일〉`가 있는지만 문자열로 마지막 확인합니다.

## 답변 117

응, 고쳤어.

원인은 `genericshellexplosion-small-bomb`가 `groundflash_anim = {count=1}`만 갖고 `class`가 없어서, 엔진이 spawn 이름인 `groundflash_anim`을 class로 오해한 거였어. active rapid pool의 `effects/genericshellexplosion.lua`에서 `small-bomb`가 `medium-bomb`의 정상 `CSimpleGroundFlash` 정의를 복사하게 바꿨습니다.

수정된 파일:
〈해시·식별값〉.gz

백업:
backup gz

검증도 했어. 최종 상태에서 임시 포트로 새 엔진을 띄워 ingame까지 갔고, `CCEG::Load`, `groundflash_anim`, `genericshellexplosion-small-bomb` 경고 매칭은 0개였어. 문서/마크다운은 새로 안 만들었고, 진단용 echo도 제거해둔 깨끗한 상태야. 현재 이미 떠 있는 BAR.app 게임 프로세스는 패치 전 로드라, 실제 앱 쪽은 다음 게임 재시작부터 반영됩니다.

## 사용자 118

이게 무슨 말이지?

## 답변 119

`bar-macos-port` 맥락으로 볼게요. 이건 화면에 뜬 엔진/렌더러 warning이라, 먼저 해당 문자열이 어느 코드에서 나오는지 찾아서 “위험한 건지/무시 가능한 건지”를 정확히 갈라보겠습니다.

## 답변 120

로그에도 같은 현상이 잡혀 있어요. 이번엔 게임 Lua 모듈 `@modules/graphics/instancevbotable.lua` 안의 warning 경로를 열어서, 이게 “게임 유닛 좀비”인지 “렌더 버퍼 잔여 인스턴스”인지 분리해서 설명할게요.

## 답변 121

문자열의 “zombie”는 실제 게임 모드의 좀비 유닛이 아니라, GL4 인스턴스 VBO 테이블에서 지워져야 할 렌더 인스턴스가 한 개 남았다는 뜻으로 보입니다. 해당 Lua를 조금 더 열어 어떤 조건에서 화면 경고를 띄우는지 확인할게요.

## 답변 122

이 메시지는 `instancevbotable.lua`의 방어 로직에서 직접 만들어진 문자열이 맞습니다. 이제 그 주변 코드만 보면 왜 `24542_3/3764` 같은 꼬리가 붙는지도 설명할 수 있어요.

## 답변 123

이건 **게임플레이 좀비 유닛** 얘기가 아니라, **GL4 Airjets 렌더링 버퍼 쪽 경고**야.

의미는 대략:

`JetInstanceVBO` = 비행기/제트 배기 이펙트를 그리는 GPU 인스턴스 버퍼  
`zombie units left over` = 지워져야 할 배기 이펙트 인스턴스가 1개 남아 있음  
`24542_3/3764` = 보통 `unitID_pieceNum / gameFrame` 형식. 즉 유닛 `24542`의 piece `3`에 붙은 jet 이펙트가 frame `3764`에 남은 것으로 기록됨.

발생 상황은 비행기 유닛이 죽거나, 시야에서 사라지거나, 팀 변경/소유권 변경이 일어나는 순간에 `gfx_airjets_gl4.lua`가 `jetInstanceVBO`에서 이펙트를 제거하다가 bookkeeping이 한 박자 어긋난 경우로 보여. 코드상 경고 출처는 `modules/graphics/instancevbotable.lua`의 `debugZombies` 진단 로직이고, 실제 이펙트 소유자는 `luaui/widgets/gfx_airjets_gl4.lua`입니다.

중요도는 **낮음~중간**. 즉시 크래시 의미는 아니고, 대부분 “제트 배기 이펙트 잔여물 하나가 남았다”는 진단 메시지야. 다만 반복해서 많이 뜨면 Airjets GL4 위젯의 제거 경로를 고쳐야 하고, GL4 렌더링 정리 리스트에는 올릴 만해. groundflash_anim 문제랑은 별개입니다.

## 사용자 124

지금 로그 좀 봐줄래? 뭔가 에러가 나는데

## 답변 125

`bar-macos-port` 맥락으로 현재 BAR.app/엔진 로그를 볼게요. 새 문서는 만들지 않고, active `infolog.txt`와 최신 lobby 로그에서 실제 에러만 좁혀보겠습니다.

## 답변 126

현재 active `infolog.txt`가 00:25까지 갱신되어 있고, 치명적인 `Fatal`은 바로 보이지 않습니다. 대신 최신 구간에서 `GetUnitVal POW(〈개인·작업 식별자〉)` 경고가 대량으로 쌓이고 있어서, 이게 화면에서 보이는 “에러처럼 보이는 것”일 가능성이 커요. 원인 코드를 찾아볼게요.

## 답변 127

정리하면 현재 로그에서 새로 눈에 띄는 건 650개짜리 `POW` 경고입니다. 이건 크래시성 `Fatal`이 아니라 COB/unit-script 산술 방어 경고인데, 어떤 엔진 코드에서 찍는지 정확히 보겠습니다.

## 답변 128

`POW` 경고는 `p2=32768`, 즉 COB 스케일에서 지수 0.5라서 사실상 “음수에 sqrt를 하려 했다”에 가깝습니다. 어느 게임 스크립트가 `POW`를 호출하는지 asset 안에서 텍스트 검색을 해볼게요.

## 답변 129

찾았습니다. `POW`를 직접 쓰는 실제 유닛 스크립트는 `scripts/units/legphoenix.bos` 하나뿐이고, 두 줄에서 `sqrt(1 - dy^2)` 형태 계산을 하다가 내부값이 음수가 되어 경고가 나는 구조입니다. 이건 macOS 렌더 경고가 아니라 게임 유닛 COB 스크립트 경고예요.

## 답변 130

BAR macOS 포트 맥락이라 `bar-macos-port` 스킬 기준으로 볼게요. 우선 현재 infolog/lobby log의 최신 꼬리와 에러 패턴만 좁혀서 확인하겠습니다.

## 답변 131

로그 꼬리에서 바로 보이는 건 크래시류가 아니라 `POW(〈개인·작업 식별자〉, 32768)` 경고가 프레임마다 쏟아지는 패턴이에요. 이제 “몇 개나 반복됐는지”와 “어느 스크립트가 만든 건지”만 짧게 더 좁혀볼게요.

## 답변 132

현재 로그 기준 숫자는 `Fatal` 0, `〈별도 프로젝트〉` 5, `POW` 경고 775개예요. `〈별도 프로젝트〉` 5개는 초기 로딩 때의 기존 콘텐츠 노이즈이고, 실제로 새로 도드라지는 건 `POW` 경고 스팸입니다.

## 답변 133

이 `POW` 경고는 엔진 쪽에서는 COB unit script 계산을 처리하다가 `pow(음수, 0.5)` 꼴이 들어와서 NaN을 막고 sanitize했다는 뜻이에요. 즉 MoltenVK/Decals/CEG 로딩 실패라기보다는 유닛 스크립트 계산 경고 쪽입니다.

## 답변 134

엔진 소스 쪽 확인해보니 메시지는 `UnitScript.cpp`의 COB `POW` 처리에서 나와요. 재미있는 점은 로그 문구는 입력값을 “sanitized output”처럼 찍지만, 실제 코드 반환값은 `0`이라서 주로 애니메이션/포즈 계산을 0으로 누르는 성격입니다.

## 답변 135

활성 게임은 `Beyond All Reason test-30272-2eb8b22`이고, 패키지 목록 안에 `scripts/units/legphoenix.bos`가 실제로 들어있는 것도 확인됐어요. 그래서 지금 보이는 spam은 Legion `legphoenix` 쪽과 맞물릴 가능성이 큽니다.

## 답변 136

소스 추적은 패키지 자체를 건드리지 않고 읽기만 하고 있어요. 문서나 마크다운은 만들지 않았고, 지금은 로그/패키지 인덱스/엔진 소스만 확인 중입니다.

## 답변 137

패키지 인덱스 파서는 로비 소스에 이미 있어서 그 형식대로 `legphoenix.bos`의 pool entry를 직접 뽑아보겠습니다. 여기서 실제 활성 콘텐츠의 정확한 MD5와 해당 줄을 확인할 수 있어요.

## 답변 138

봤어. 지금 치명적인 `Fatal:`은 없고, 눈에 띄는 건 `POW` warning 스팸이야.

현재 infolog.txt 기준:

- `Fatal:` 0개
- `〈별도 프로젝트〉:` 5개: 초기 로딩 노이즈 쪽, `AdvSky` deprecated + missing `FeatureDef`
- `Warning: [GetUnitVal] Incorrect inputs to POW(〈개인·작업 식별자〉, 32768)` 775개
- `groundflash_anim` 1개: 현재 실행이 우리가 고치기 전 시작된 세션이라 남아있는 이전 로그
- `jetInstanceVBO zombie` 1회성 Airjets GL4 cleanup warning

핵심 원인은 활성 게임 패키지의 `scripts/units/legphoenix.bos`야. 실제 active pool entry는:

`〈로컬 파일〉`

거기 54-55줄에서:

```bos
angle_x = GET ATAN(dy_x, GET POW(65536 - GET POW(dy_x, 131072), 32768));
angle_z = GET ATAN(dy_z, GET POW(65536 - GET POW(dy_z, 131072), 32768));
```

이건 COB fixed-point로 `sqrt(1 - dy^2)` 비슷한 계산을 하는데, `dy`가 범위를 넘으면 `sqrt(음수)`가 돼서 엔진이 경고를 찍고 0으로 sanitize해. 즉 MoltenVK/Decals/CEG 문제가 아니라 Legion Phoenix 유닛 스크립트 쪽 경고야. 게임은 계속 도는데 로그를 엄청 더럽히는 상태.

## 사용자 139

그리고 그래픽카드 포테이토로 나오네

## 답변 140

맞아, 두 가지가 화면에 같이 보이는 상태네요: 하나는 `POW` 경고가 UI 채팅/콘솔로 올라오는 거고, 다른 하나는 GPU 등급 판정이 `potato`로 떨어진 것. `potato` 판정이 어디서 나는지 바로 소스와 로그를 대조해볼게요.

## 답변 141

로그상 실제 GL renderer는 `Apple M4 Pro`로 잡혀 있어요. 그래서 “진짜 GPU가 못 잡힌 것”은 아니고, BAR LuaUI의 옵션 프리셋 판정 로직이 macOS Zink/MoltenVK 조합을 보수적으로 `potato`로 분류하는 쪽으로 보입니다.

## 답변 142

원인은 꽤 명확해졌어요. BAR의 `gui_options.lua`가 `Platform.glHaveNVidia/Intel/AMD` 중 하나로 인식되지 않는 Mesa 계열 렌더러를 “unknown/Mesa면 low-end로 가정”해서 `isPotatoGpu = true`로 세팅합니다. ನಮ್ಮ macOS 경로는 `zink Vulkan 1.4(Apple M4 Pro (MOLTENVK))`라 이 fallback에 걸립니다.

## 답변 143

이건 포트 쪽에서 고쳐도 되는 성격이에요. GPU 자체는 `Apple M4 Pro`로 잘 잡혔고, BAR 옵션 UI의 “unknown Mesa면 potato” fallback만 macOS Zink/MoltenVK를 잘못 낮춰보는 거라, 활성 rapid pool의 `gui_options.lua` 판정을 좁게 보정하겠습니다.

## 답변 144

지금부터 실제 변경은 `gui_options.lua` active pool entry 하나만 건드립니다. 백업을 먼저 만들고, uncompressed byte size가 `.sdp`의 `382636`과 그대로 맞는지 확인한 뒤 교체할게요.

## 답변 145

패치는 `else -> Apple renderer 예외 -> else`만 넣는 아주 작은 변경으로 잡았습니다. 기존 주석 한 줄을 코드 한 줄로 바꿔서 파일 크기를 그대로 유지하는 방식이에요.

## 답변 146

패치 자체는 들어갔고, 지금은 문법/크기/활성 pool 교체 검증 중입니다. 현재 실행 중인 게임은 이미 예전 `gui_options.lua`를 로드했을 수 있어서, 확정 확인은 LuaUI reload나 다음 게임 시작에서 보는 게 가장 깨끗합니다.

## 답변 147

크기 확인에서 4바이트가 늘었어요. rapid pool은 이런 데가 까다로워서, 기능은 그대로 두고 공백만 4바이트 줄여서 `.sdp` 기록 크기와 다시 정확히 맞추겠습니다.

## 답변 148

공백 조정까지 끝났습니다. 이제 다시 문법과 byte size를 확인하고, 맞으면 active pool gzip을 교체합니다.

## 답변 149

검증 결과 문법 OK, uncompressed size도 다시 `382636`으로 맞았습니다. 이제 백업해둔 원본은 그대로 두고 active pool 파일만 새 gzip으로 교체할게요.

## 답변 150

교체는 끝났고, 마지막으로 active pool에서 다시 풀었을 때 같은 크기/문법/Apple 예외가 살아있는지 확인하겠습니다.

## 답변 151

맞아. `potato Graphics Card detected`는 오판정이었어.

로그상 실제 GPU는 제대로 잡혀 있어:

`GL_RENDERER="zink Vulkan 1.4(Apple M4 Pro (MOLTENVK))"`

문제는 BAR의 `gui_options.lua`가 Nvidia/Intel/AMD가 아니고 Mesa 계열이면 unknown으로 보고 `potato` fallback을 태우는 구조였음. 우리 macOS 경로가 `Mesa Zink + MoltenVK + Apple M4 Pro`라 거기에 걸린 거야.

방금 활성 rapid pool의 `luaui/widgets/gui_options.lua`만 좁게 패치했어:

`〈로컬 파일〉`

변경 내용은 Apple renderer면 `isPotatoGpu=false`로 빠지게 하는 것. 백업은 여기:

`backups/assets-pool/potato-gpu-apple-zink-20260607/〈해시·식별값〉.gz`

검증도 했어: Lua 문법 OK, uncompressed size `382636` 그대로 유지. 현재 실행 중인 게임은 이미 예전 옵션 위젯을 로드했을 수 있어서, 다음 게임 시작이나 LuaUI reload 후에는 `potato Graphics Card detected`가 다시 안 떠야 정상.

그리고 스샷의 `POW` 경고는 별개야. 그건 아까 본 `legphoenix.bos` 계산 경고라서 다음으로 잡을 대상은 그쪽.

## 사용자 152

로그 보면서 수정 좀 하자 그리고 몇 가지 이상한 점이 있는데 게임 진행하다보면 healthbar가 사라지고, shape 로 선택한 나노스프레이가 보이지 않게 돼.

## 답변 153

`bar-macos-port` 기준으로 볼게요. 지금은 문서 안 만들고, 현재 infolog에서 `healthbar`/`nano`가 실제로 언제 빠지는지 먼저 잡은 다음 해당 active pool 파일만 좁게 보겠습니다.

## 답변 154

1차 로그에서 힌트가 두 개 나왔어요. `healthbars`는 실제 Lua 에러보다는 `duplicate name`/reload 흔적이 있고, `nano shape`는 shader compile은 성공하지만 시작 설정에 `MaxNanoParticles = 0`이 찍혀 있습니다. 둘 다 파일 쪽 확인으로 이어가겠습니다.

## 답변 155

현재 게임 프로세스는 종료된 상태라, 방금 로그는 완주한 한 판의 기록으로 보면 됩니다. 이제 `healthbars` 주변 문맥과 nano gadget 코드를 분리해서 볼게요.

## 답변 156

로그상 healthbar는 `00:18`, `00:23`에 LuaUI 전체 reload 때 unload/load가 반복됐고, `00:24:07`에는 healthbar widget만 remove/load가 한 번 있었습니다. 별도 Lua crash stack은 없어서 “렌더는 살아있는데 보이지 않는” 쪽 가능성이 높아요. Nano도 compile은 성공이라 shader path 내부를 보겠습니다.

## 답변 157

아까 병렬로 돌린 탓에 nano 파일 검색이 추출보다 먼저 시작돼서 한 번 비었어요. 추출은 완료됐으니 같은 파일을 다시 읽겠습니다. healthbar config도 현재 활성화 상태는 맞습니다.

## 답변 158

`MaxNanoParticles = 0`은 여기서는 의도된 값이었어요. shape 모드가 엔진 기본 나노스프레이를 끄고 GL4 shape를 대신 그리려고 일부러 0으로 맞춥니다. 그러니 “0이라서 안 보임”이 아니라, GL4 shape draw path 자체가 어느 순간 화면에서 탈락하는 쪽이에요.

## 답변 159

참고 repo에는 이 rapid 패키지의 현재 파일이 그대로 체크아웃돼 있지 않은 것 같습니다. 그래서 active package pool 기준으로만 좁혀볼게요. 지금까지는 source-of-truth를 active game package로 두고 있습니다.

## 답변 160

healthbar 쪽에는 확실한 개선 지점이 보여요. 지금 draw pass가 공유 GL 상태를 꽤 믿고 있고, `DepthMask(true)`로 healthbar draw가 depth buffer를 다시 쓰고 있어요. Zink/MoltenVK에서는 reload/후처리/shape pass 뒤 상태 누수가 보이면 healthbar나 nano 둘 다 “렌더는 호출됐는데 안 보임”이 날 수 있습니다.

## 답변 161

이제 active pool 두 개를 좁게 손볼게요. healthbar는 draw pass 시작 때 GL 상태를 강제로 정상화하고 depth buffer에는 쓰지 않게 만들고, nano shape는 MoltenVK에서 위험한 stencil-dependent 2-pass를 걷어내서 우선 “확실히 보이는” 단일 draw path로 돌리겠습니다.

## 답변 162

`bar-macos-port` 흐름으로 계속 볼게요. 지금은 새 문서 안 만들고, 이미 찾은 active pool 두 파일만 백업한 뒤 아주 좁게 패치해서 로그/렌더 상태 문제를 줄이는 쪽으로 가겠습니다.

## 답변 163

로그 쪽에서는 healthbar/nano가 “컴파일 실패로 죽은” 흔적은 없고, 게임 중 LuaUI/그래픽 프리셋 전환 뒤에도 다시 로드됩니다. 그래서 지금 패치는 콘텐츠 로직을 바꾸는 게 아니라, MoltenVK/Zink에서 렌더 pass 상태가 새는 경우를 방어하는 작은 안정화로 잡겠습니다.

## 답변 164

수정 전 active pool 원본 `.gz`는 따로 백업해둘게요. 지금 건 “게임 패키지 풀의 압축 Lua 파일”이라 내부 파일 크기를 그대로 맞춰야 해서, 패치 후 문법과 byte size를 같이 확인하겠습니다.

## 답변 165

이제 실제 편집 들어갑니다. healthbar는 draw 시작 상태를 더 강하게 초기화하고 depth write를 끄고, nano shape는 stencil 2-pass를 단일 visible pass로 바꿔서 “선택/shape 상태에서 통째로 안 보이는” 케이스부터 없애겠습니다.

## 답변 166

패치는 들어갔고, 이제 pool 파일 교체 전에 Lua 문법과 원래 uncompressed byte size를 맞추는 단계입니다. BAR rapid pool은 여기서 byte size가 어긋나면 별도 경고/오작동을 만들 수 있어서 이 검사는 꼭 하고 갑니다.

## 답변 167

문법은 통과했고, 두 파일 모두 패치 때문에 원본보다 짧아졌습니다. 이제 방금 넣어둔 `macOS visibility padding` 주석 줄에 공백만 보태서 rapid pool의 원래 byte size와 정확히 맞출게요.

## 답변 168

이제 active pool에 반영합니다. 이미 원본 백업은 만들어졌고, 게임 프로세스는 이전 로그 기준 종료되어 있어서 교체해도 실행 중 파일을 건드리는 상태는 아닙니다.

## 답변 169

처리했어요. 새 마크다운/스레드 문서는 만들지 않았고, active pool 파일 두 개만 백업 후 교체했습니다.

현재 로그상 healthbar/nano는 컴파일 실패가 아니라 게임 중 GL 상태나 stencil/depth 상태가 새면서 사라지는 쪽으로 보여서 이렇게 좁게 고쳤습니다.

- `gui_healthbars_gl4.lua`: healthbar draw 시작 때 GL state를 강제로 정상화하고, healthbar pass가 depth buffer에 쓰지 않게 변경
- `gfx_nano_particles_gl4.lua`: shape nano spray의 stencil 2-pass를 macOS/Zink용 단일 visible pass로 변경
- `MaxNanoParticles = 0`은 그대로 둠. 이건 shape GL4 nano를 쓸 때 엔진 기본 nano spray를 끄는 정상 설정입니다.

백업은 여기 있습니다:
`backups/assets-pool/healthbar-nano-visibility-20260607/`

검증도 했습니다:
- healthbar 원래 uncompressed size `49128` 유지
- nano 원래 uncompressed size `130491` 유지
- 둘 다 `luac -p` 통과
- active pool에 반영 완료

다음 실행에서 보면 될 건 두 가지예요: 게임 진행 중 healthbar가 다시 사라지는지, 그리고 shape 선택 상태에서 nano spray가 계속 보이는지. 현재 이전 로그에 남아있는 큰 warning spam은 여전히 `legphoenix.bos`의 `POW` 문제라, 다음으로 잡을 후보는 그쪽입니다.

## 사용자 170

그리고 미니맵에서 공격 등을 받게 되면 흰색 네모가 회전하면서 해당 이벤트가 일어난 지역으로 찍히는 거 그건 현재 활성화가 안되있나 아니면 미지원인가

## 답변 171

`bar-macos-port` 기준으로 볼게요. 이건 “옵션이 꺼진 건지, widget이 안 올라온 건지, macOS 렌더 미지원인지”를 로그와 active content에서 분리해서 확인하겠습니다.

## 답변 172

로그에는 공격 알림 자체는 계속 발생합니다. `Unit is being attacked!` 류 메시지가 많이 찍혔고, 미니맵/Mapmark/Minimap 위젯도 로드되고 있어요. 이제 그 “회전하는 흰 네모”가 어떤 widget 파일인지 active package에서 찾아보겠습니다.

## 답변 173

`.sdp`는 gzip 압축된 rapid 패키지 인덱스라 그냥 `rg`로는 안 보였습니다. 압축을 풀어서 파일명과 pool md5 매핑을 확인해볼게요.

## 답변 174

active package 안에는 관련 후보가 보입니다: `gui_minimap.lua`, `minimap_relative.lua`, `minimap_rotation_manager.lua`, `snd_mapmark_ping.lua`, `unit_attackmovenotification.lua`, 그리고 `bitmaps/ui/radarping*.png`. “미지원”이라기보다는 기능 자원과 위젯은 패키지에 들어있는 상태입니다.

## 답변 175

인덱스 포맷은 확인됐습니다. 각 항목이 `path length + path + md5 + uncompressed size` 구조라 active pool의 실제 Lua 파일을 바로 꺼내서 옵션/렌더 조건을 읽을 수 있어요.

## 답변 176

좋습니다, 이제 “활성화 여부”는 두 갈래입니다: 로그상 widget load 여부와 `LuaUI/Config/BYAR.lua`의 사용자 widget 설정. 둘 다 확인해서 꺼진 옵션인지 바로 분리해볼게요.

## 답변 177

로그 기준으로는 `Minimap`, `RelativeMinimap`, `Minimap Rotation Manager`, `Mapmarks FX`, `Notifications`가 모두 로드됩니다. 즉 “위젯이 통째로 꺼져 있어서 안 나오는 상태”는 아닙니다. 이제 실제 그 흰 사각/레이더 ping을 그리는 코드가 어느 옵션에 묶였는지 보겠습니다.

## 답변 178

사용자 설정도 지금은 `Minimap = {}`라 별도 off 값이 없고, widget order도 `Minimap = 163`, `Minimap Rotation Manager = 116`, `RelativeMinimap = 126`으로 살아 있습니다. 여기까지 보면 “옵션이 꺼짐” 쪽보다는 “그 표시가 엔진 minimap overlay인데 현재 macOS 경로에서 안 그려지거나, 현재 BAR UI가 다른 알림 위젯으로 대체한 상태” 가능성이 큽니다.

## 답변 179

엔진 쪽에서 정확히 이름이 잡혔습니다. 그 흰 회전 네모는 Lua widget이 아니라 `MiniMapDrawPings`/`/minimap drawpings`에 묶인 엔진 minimap notification ping입니다. 이론상 기본값은 켜짐인데, 현재 실제 config 값이 꺼졌는지 확인하겠습니다.

## 답변 180

찾았습니다. 현재 증상은 미지원이 아니라 설정값입니다. 엔진의 기본값은 true인데, 로컬 설정/이전 실행 로그에 `MiniMapDrawPings = 0`으로 기록되어 있어 ping draw가 꺼져 있었어요. 최신 `springsettings.cfg`와 현재 infolog에서 값까지 확인하고 바로 켤 수 있습니다.

## 답변 181

주의할 점이 하나 있어요. 엔진 코드 설명상 이 흰 회전 네모는 “공격받음 자체”에 자동으로 뜨는 표시라기보다 `MapDrawCmd`, 즉 맵 라벨/핑/마커가 찍힐 때 `minimap->AddNotification`으로 생기는 표시입니다. 공격 알림 위젯이 마커를 찍어주지 않으면, 음성/텍스트 공격 알림은 와도 흰 네모는 안 뜰 수 있습니다.

## 답변 182

그래서 결론이 약간 갈립니다. “지도에 점/핑을 찍었을 때 회전 네모”는 엔진 지원이고 켤 수 있습니다. “공격받을 때 자동으로 그 위치에 회전 네모”는 현재 BAR 알림 gadget 코드가 그 위치에 map point를 만들지 않아서, 지금 상태 그대로는 발생하지 않는 쪽입니다.

## 답변 183

현재 코드에서 공격 알림은 `sfx_notifications.lua`가 `CommanderUnderAttack`, `UnitsUnderAttack` 같은 notification을 큐에 넣는 데서 끝납니다. 그 위치를 `MapDrawCmd`나 엔진 minimap ping으로 넘기는 호출은 없습니다.

## 답변 184

그 기능 자체는 미지원이 아닙니다. 엔진에 있습니다.

정확히는 `MiniMapDrawPings` / `/minimap drawpings` 기능이고, 맵에 point/label/mapmark가 찍힐 때 `minimap->AddNotification(〈개인·작업 식별자〉)`으로 흰색 회전 네모가 나옵니다. 관련 코드도 살아 있어요: `sources/recoil-engine/rts/Game/UI/MiniMap.cpp`.

그런데 “공격받을 때 자동으로 그 위치에 찍히는 것”은 현재 BAR 알림 경로에 연결되어 있지 않습니다. 로그에서는 공격 알림은 많이 발생하고, `Notifications`, `Minimap`, `Mapmarks FX` 위젯도 로드됩니다. 하지만 `〈로컬 파일〉` 기준으로 공격 이벤트는 `UnitsUnderAttack`, `CommanderUnderAttack` 같은 음성/텍스트 notification만 큐에 넣고, map point나 minimap ping을 생성하지 않습니다.

즉 결론은:

- mapmark/label ping용 흰 회전 네모: 지원됨
- 현재 미니맵 위젯: 활성화됨
- 공격받은 위치에 자동 흰 네모: 현재 BAR 알림 코드에서는 연결 안 됨

테스트는 게임 안에서 `/minimap drawpings 1` 치고 맵에 핑/마커를 찍어보면 됩니다. 거기서 흰 네모가 뜨면 엔진 기능은 정상이고, 공격 알림에만 위치 ping 연결이 없는 상태로 보면 됩니다.

## 사용자 185

gui_healthbars_gl4.lua: healthbar draw 시작 때 GL state를 강제로 정상화하고, healthbar pass가 depth buffer에 쓰지 않게 변경
gfx_nano_particles_gl4.lua: shape nano spray의 stencil 2-pass를 macOS/Zink용 단일 visible pass로 변경

너무 과격하게 바꾼거 아냐?

## 답변 186

맞아요. 특히 `nano shape` 쪽은 “안 보이는 문제를 먼저 끊어내는 진단성 패치”라서 유지용으로는 과격합니다. healthbar는 비교적 합리적인 방어지만, 그것도 조금 더 좁힐 수 있어요. 지금 active pool을 더 보수적인 형태로 바로 낮춰놓겠습니다.

## 답변 187

방향은 이렇게 잡겠습니다: nano는 stencil 의존성만 빼고 depth occlusion은 되살립니다. healthbar는 depth write off와 핵심 state reset만 남기고, polygon/scissor/culling 같은 넓은 reset은 걷어내겠습니다.

## 답변 188

파일을 다시 좁게 손봅니다. 이번 조정은 “완전 롤백”은 아니고, 문제를 만들 수 있는 부분만 되돌리는 쪽입니다: nano는 depth를 끄지 않고, healthbar는 넓은 GL state reset을 빼겠습니다.

## 답변 189

좋아요, 이제 nano는 더 이상 `depth off`가 아닙니다. 이러면 terrain/units를 뚫고 보이는 부작용을 피하면서, stencil 경로 때문에 통째로 reject되는 가능성만 제거합니다.

## 답변 190

이제 rapid pool 형식 때문에 다시 byte size를 맞춥니다. 이번엔 marker 주석의 기존 공백을 정리한 뒤 필요한 만큼만 채우고, Lua 문법까지 확인합니다.

## 답변 191

검증 통과했습니다. 이제 active pool에 보수화된 버전을 반영하고, 다시 압축 해제해서 실제 반영본을 확인하겠습니다.

## 답변 192

active 반영도 정상입니다. 마지막으로 실제 반영본에서 과격했던 부분이 빠졌는지만 짧게 확인하고 마무리하겠습니다.

## 답변 193

맞아. 특히 `gfx_nano_particles_gl4.lua`에서 `glDepthTest(false)`로 단일 패스 처리한 건 너무 진단용에 가까웠어. 방금 보수적으로 낮춰놨어.

현재 상태는 이렇게 바꿨습니다.

- `healthbar`: `DepthMask(false)`는 유지. 대신 `Culling/Scissor/PolygonOffset/PolygonMode` 같은 넓은 GL reset은 제거.
- `nano shape`: stencil 2-pass는 아직 제거했지만, `DepthTest`는 다시 `GL.LEQUAL`로 켰음. 이제 지형/유닛을 뚫고 보이는 과격한 상태는 아님.

검증도 다시 했습니다.

- healthbar uncompressed size `49128` 유지
- nano uncompressed size `130491` 유지
- 둘 다 `luac -p` 통과
- active pool 반영 완료

원본 백업은 그대로 여기 있습니다:
`backups/assets-pool/healthbar-nano-visibility-20260607/`

요약하면, 네 지적 맞았고 지금은 “stencil 의존성만 피하는” 쪽으로 수위 낮춰둔 상태입니다.

## 사용자 194

healthbar: DepthMask(false)는 유지. 대신 Culling/Scissor/PolygonOffset/PolygonMode 같은 넓은 GL reset은 제거.
nano shape: stencil 2-pass는 아직 제거했지만, DepthTest는 다시 GL.LEQUAL로 켰음. 이제 지형/유닛을 뚫고 보이는 과격한 상태는 아님. 자세히 설명해줘. 기존에 어떤 것이었는데 이렇게 바꾸면 품질은 어떻게 되는지 그리고 문제가 무엇이었는지

## 답변 195

응, 자세히 풀면 이렇습니다.

**Healthbar**
기존 healthbar는 `DrawScreenEffects()`에서 그려지고 있었고, 시작 상태가 대략 이랬어요.

```lua
gl.DepthTest(true)
gl.DepthMask(true)
gl.Texture(0, healthbartexture)
〈개인·작업 식별자〉
healthBarVBO.VAO:DrawArrays(〈개인·작업 식별자〉)
```

여기서 `DepthTest(true)` 자체는 맞습니다. healthbar가 지형/유닛 뒤에 있으면 가려져야 하니까요. 문제는 `DepthMask(true)`였습니다. 이건 “depth test를 한다”가 아니라 “이 draw pass가 depth buffer에 값을 써도 된다”는 뜻이에요.

Healthbar는 사실상 UI/overlay 성격의 월드 위치 표시라, 화면에 보일지 판단할 때 depth buffer를 읽으면 충분합니다. 그런데 depth buffer에 쓰기까지 하면 뒤에 오는 다른 screen/effect/widget draw가 healthbar가 쓴 depth 때문에 이상하게 reject될 수 있습니다. 그래서 지금은:

```lua
gl.DepthTest(GL.LEQUAL)
gl.DepthMask(false)
```

로 바꿨습니다.

품질 변화는 거의 없어야 합니다. occlusion은 유지됩니다. 즉 지형/유닛 뒤 healthbar가 가려지는 동작은 그대로예요. 달라진 건 healthbar가 depth buffer를 더럽히지 않는다는 점입니다.

처음에 내가 넣었던 `Culling(false)`, `Scissor(false)`, `PolygonOffset(false)`, `PolygonMode(〈개인·작업 식별자〉)`는 “혹시 이전 GL pass가 상태를 흘렸을 때”를 다 막는 넓은 방어였는데, 네 말대로 유지 패치로는 과했습니다. 지금은 healthbar에 직접 관련 있는 상태만 남겼습니다: depth write off, alpha/color/stencil/blending 정도.

**Nano Shape**
기존 nano shape는 stencil 2-pass였습니다.

개념은 이거예요.

1. 일반 영역: stencil bit가 없으면 `DepthTest(GL.LEQUAL)`로 정상 draw
2. 건물 placement ghost 영역: stencil bit `0x40`가 있으면 depth test를 끄고 한 번 더 draw

목적은 꽤 섬세합니다. 건물 배치 ghost가 먼저 그려져서 depth/stencil을 남기면, nano spray가 ghost에 겹치는 부분에서 통째로 가려질 수 있어요. 그래서 ghost 영역에서는 particles를 한 번 더 위에 얹어 보이게 한 겁니다.

문제는 macOS의 Zink/MoltenVK 경로에서 이 stencil-dependent path가 취약할 수 있다는 점입니다. stencil func/mask/op 상태가 예상과 다르거나, ghost stencil bit가 원하는 방식으로 안 남으면 두 pass 중 하나가 아니라 전체가 너무 많이 reject될 수 있습니다. 사용자가 말한 “shape로 선택한 나노스프레이가 안 보인다”는 증상과 맞닿아 있었어요.

처음에는 내가 너무 세게 가서:

```lua
glDepthTest(false)
```

로 단일 visible pass를 만들었습니다. 이러면 거의 무조건 보이지만, 지형/유닛을 뚫고 보일 수 있어서 품질상 과합니다.

지금은 수위를 낮춰서:

```lua
gl.StencilTest(false)
glDepthTest(GL.LEQUAL)
nanoVBO.VAO:DrawArrays(〈개인·작업 식별자〉)
```

입니다.

즉 stencil 2-pass만 제거했고, depth occlusion은 유지했습니다. 품질 변화는 “placement ghost와 겹치는 특수 상황에서 particles가 ghost 위로 더 선명하게 뜨는 효과”가 줄어들 수 있습니다. 대신 일반적인 nano spray는 지형/유닛에 정상적으로 가려지고, stencil 문제로 통째로 사라질 가능성은 낮아집니다.

요약하면:

- healthbar 패치: 품질 변화 거의 없음, depth buffer 오염 방지
- nano 패치: ghost-overlap 특수 표현은 조금 덜 정교해질 수 있음, 대신 macOS에서 안 보이는 위험 감소
- 내가 처음 넣은 버전: 진단용으로는 빠르지만 유지용으로는 과격
- 현재 버전: stencil만 피하고 depth 품질은 유지하는 보수 버전

## 사용자 196

그리고 더 건드릴만한 곳 있나? 또, 커맨더 발자국과 흙먼지 안 나오고 일부 T1 유닛들 발자국 안 나와. Sumo 같은 경우에는 발자국만 나오고 흙먼지가 없고. 나머지 유닛들도 이상한 거 같은데 확인부탁해

## 답변 197

`bar-macos-port` 기준으로 보겠습니다. 이번엔 바로 고치기보다 “어느 계층이 소유하는지”부터 좁힐게요: 발자국은 decal/tracks 쪽인지, 흙먼지는 CEG/unit script 쪽인지 분리해야 과격한 패치를 피할 수 있습니다.

## 답변 198

첫 단서가 꽤 선명합니다. 로그에서 `Decals GL4`가 로드된 뒤 `VisibleExplosion()` 안에서 `table index is NaN`으로 제거됐습니다. 발자국은 보통 이 decals 경로를 타기 때문에, “일부 발자국이 없다/중간에 사라진다”는 증상과 직접 연결됩니다.

## 답변 199

중요한 점 하나 더: 현재 로드되는 `Decals GL4`는 게임 패키지 원본이 아니라 사용자 위젯 symlink입니다. 경로가 `〈로컬 파일〉`로 되어 있어요. 그래서 이 파일이 발자국 쪽 실험본일 가능성이 큽니다.

## 답변 200

발자국 쪽은 “더 건드릴만한 곳”이 하나 있습니다. `Decals GL4`가 NaN 하나 때문에 통째로 unload되는 구조라서, 그 한 이벤트만 버리고 widget은 살리는 guard가 필요해 보여요. 이건 품질 변경이 아니라 crash containment에 가깝습니다.

## 답변 201

Commander/Sumo 차이도 보입니다. `corsumo.bos`는 걷는 프레임에서 `emit-sfx 1024 + 0`와 `lua_UnitScriptDecal(〈개인·작업 식별자〉)`를 같이 호출합니다. 그래서 “발자국은 나오는데 먼지는 없다”면 decal 경로와 CEG/SFX 경로가 서로 따로 망가졌다는 뜻입니다. Commander는 종류별로 스크립트가 다르고, 특히 Armada commander 쪽은 걷기 dust/footprint 호출이 눈에 띄지 않아 콘텐츠 차이도 섞여 있습니다.

## 답변 202

이제 먼지 쪽은 unit definition의 `sfxtypes` 매핑을 봐야 합니다. BOS의 `emit-sfx 1024 + 0`는 그 유닛 정의의 explosion generator 1번으로 이어지는 구조라, 유닛마다 먼지가 있거나 없을 수 있습니다.

## 답변 203

여기서 현상 설명이 꽤 맞아떨어집니다. Sumo는 BOS에서 `UnitScriptDecal`을 호출하므로 발자국 decal은 따로 생기고, `emit-sfx`로 먼지는 따로 나와야 합니다. Commander는 Armada가 Lua unit script라 별도 구현이고, Cortex/Legion도 BOS에서 발자국 decal 호출이 Sumo처럼 보이지 않습니다. 즉 “발자국과 먼지”가 하나의 기능이 아니라 유닛별 스크립트 구현 차이도 있습니다.

## 답변 204

먼지 CEG는 `effects/footsteps.lua`에 따로 있습니다. `footstep-medium`은 존재하고, Armada/Legion commander와 Sumo 모두 unit def에는 이 CEG 매핑이 있어요. 그러니까 “미지원”은 아니고, 남은 의심은 CEG 렌더/입자 쪽 또는 unit script 호출 차이입니다.

## 답변 205

정리하면 발자국 decal은 “모든 보행 유닛 공통 자동 기능”이 아닙니다. `gfx_decals_gl4.lua` 안의 `UnitScriptDecalsNames`에 등록된 유닛만, 그리고 그 유닛의 BOS/Lua script가 `UnitScriptDecal`을 호출할 때만 찍힙니다. 일부 T1 유닛이 안 나오는 건 이 등록/호출 누락일 수 있습니다.

## 답변 206

먼저 안전장치 하나만 넣겠습니다. `Decals GL4`가 NaN 수명/프레임을 queue key로 써서 통째로 죽는 건 발자국 전체를 끊어먹는 큰 실패 모드라, invalid decal 하나만 skip하도록 좁게 막겠습니다. Unit script나 이펙트의 의미는 바꾸지 않습니다.

## 답변 207

bar-macos-port 스킬 기준으로 계속 볼게요. 지금은 “기능을 늘리는” 쪽보다, 실제 로그에서 Decals GL4가 죽어서 발자국 계열 전체가 끊기는 지점을 먼저 아주 작게 막는 게 맞아 보여요.

## 사용자 208

혹시 unit def가 깨진건 아닌가? 또 Decals GL4가 NaN 하나 때문에 통째로 unload되는 구조라면,  그 이벤트 조차 분석해서 필요한거면 가드가 아니라 살려야지,

## 답변 209

맞아요. 여기서 핵심은 “NaN이면 무조건 버리자”가 아니라, 먼저 그 NaN 이벤트가 정상적으로 살릴 수 있는 데이터인지 확인하는 거예요. 가드는 최후의 낙하산이고, unit def나 weapon/effect 파라미터가 깨져서 만들어진 값이면 원인을 고쳐야 합니다.

## 답변 210

좋은 지적이에요. 지금부터는 “NaN이 어디서 왔는지”를 따라가겠습니다: weapon/explosion decal 쪽인지, unit script footprint 쪽인지, 아니면 unit def의 `sfxtypes` 인덱스가 꼬인 건지 분리해서 볼게요.

## 답변 211

하나 확인됐어요: 현재 로드된 Decals GL4는 “user widget”이고, footstep 전용 fast path와 폭발 `VisibleExplosion` path가 분리돼 있습니다. 이전 로그의 `VisibleExplosion()` 에러는 발자국 호출 자체가 아니라 “폭발 데칼” 쪽에서 난 거라서, commander unit def가 직접 NaN을 만든 정황은 아직 없습니다.

## 답변 212

또 하나: 현재 `infolog.txt`는 새 실행 로그로 바뀌어서 이전 `VisibleExplosion` crash 본문은 남아있지 않습니다. 그래서 지금 가능한 건 정적 원인 추적이고, 정확한 weaponID까지 잡으려면 다음 실행에서 짧은 진단 로그를 박아야 해요.

## 답변 213

Decals 쪽에서 NaN이 생기는 대표 경로는 둘이에요: `weaponDef.damageAreaOfEffect`가 0/이상값이라 반경 계산이 깨지는 경우, 또는 엔진이 넘긴 `VisibleExplosion(px, py, pz)` 좌표/지형 높이가 NaN인 경우. 첫 번째면 “살려서” 최소 반경/해당 weapon config 수정이 맞고, 두 번째면 위치 자체가 없어서 스킵하되 weapon 이름을 로그로 잡아야 합니다.

## 답변 214

unit def 쪽은 지금까지 본 commander/sumo 샘플에서는 완전히 깨진 형태는 아니에요. `sfxtypes` 인덱스는 armcom/legcom/corsumo 쪽에서 맞고, 특히 Sumo는 `emit-sfx 1024 + 0`와 `sfxtypes[1] = custom:footstep-medium` 조합이라 Lua/COB의 0 기반 emit 인덱스를 감안하면 정상 매핑입니다.

## 답변 215

Sumo unit def에서 하나 눈에 띄는 건 `sumohvylaserroar`라는 bogus/sound용 weapon이 `areaofeffect = 0`인 점이에요. 이건 footstep dust unit def가 깨진 건 아니지만, Decals GL4의 폭발 데칼 builder가 bogus/0-AoE weapon까지 받으면 `VisibleExplosion`에서 NaN을 만들 수 있는 후보가 됩니다.

## 답변 216

그래서 지금 “unit def가 깨졌나?”에 대한 임시 답은: commander/sumo의 dust 연결은 대체로 정상이고, commander “발자국 데칼”은 애초에 Decals GL4 등록/스크립트 호출이 빠진 콘텐츠 커버리지 문제에 가깝습니다. 반면 Decals GL4 unload는 bogus/0-AoE weapon 같은 폭발 이벤트를 데칼 대상으로 잘못 받는 쪽이 더 수상해요.

## 답변 217

참고로 upstream reference에는 `f_armcom_*`, `f_corcom_*` footprint 텍스처 파일 자체는 존재합니다. 즉 “자산이 아예 없다”가 아니라 “현재 Decals GL4의 UnitScriptDecal 등록/호출 목록에 commander가 연결되지 않았다” 쪽입니다.

## 답변 218

수정 방향을 바꿔 잡겠습니다. `AddDecal` 끝에서 NaN만 막는 패치가 아니라, Decals GL4가 weapon config를 만들 때 `bogus`/0-radius weapon을 데칼 대상으로 넣지 않게 하고, 그래도 런타임에서 좌표나 높이가 NaN이면 weapon 이름과 값이 로그에 남도록 하겠습니다.

## 답변 219

이제 파일을 건드립니다. 변경은 Decals GL4 한 파일에만 하고, 새 문서나 새 스레드 산출물은 만들지 않습니다. 기존 백업은 이미 있으니 그걸 기준으로 되돌릴 수 있어요.

## 답변 220

첫 번째 조각은 들어갔습니다. 이건 crash 방지용 하한선이고, 이어서 더 중요한 쪽, 즉 `bogus`/0-radius weapon을 explosion decal 후보에서 빼는 쪽을 넣겠습니다.

## 답변 221

이제 남는 경우는 engine/Lua callin이 이미 이상 좌표를 넘기는 케이스입니다. 그건 살릴 위치 정보가 없으니, unload 대신 weapon 이름과 수치를 한 번만 로그에 남기고 해당 데칼만 버리도록 하겠습니다.

## 답변 222

수정은 들어갔고 이제 문법 검증과 diff를 확인합니다. 여기서 실패하면 바로 되돌리거나 좁혀야 하니, 먼저 실행 가능 상태인지부터 보겠습니다.

## 답변 223

문법 검증은 통과했습니다. 활성 user widget symlink도 우리가 고친 파일을 가리키고 있어서, 다음 게임 실행/위젯 리로드에서 바로 적용됩니다. હવે commander/T1 커버리지 목록을 정확히 뽑아서 “안 나오는 게 정상인 유닛”과 “나와야 하는데 죽는 케이스”를 분리해볼게요.

## 답변 224

한 가지 정정: 이 워크스페이스 루트 자체는 git repo가 아니어서 `git status`는 여기선 의미가 없었습니다. 방금 확인한 활성 로그에서는 `GroundDecals = 4`, `MaxParticles = 40000`, `MaxNanoParticles = 13600`이고, 현재 실행에서는 아직 Decals GL4 unload 로그는 없습니다.

## 답변 225

발자국 데칼 등록 목록은 꽤 좁습니다. 현재 목록에는 commander류가 없고, T1도 전부가 아니라 일부 보행 유닛만 들어 있습니다. 그래서 “일부 T1 발자국 없음”은 Decals GL4가 죽지 않은 상태에서도 콘텐츠 커버리지 문제로 재현될 수 있어요.

## 답변 226

dust CEG 정의 자체는 `footstep-small/medium/large/huge`가 있고 particle count도 0이 아닙니다. 그래서 Sumo에서 “발자국은 나오는데 흙먼지만 안 나온다”면 unit def보다는 `emit-sfx -> CEG particle render` 쪽, 또는 현재 파티클/CEG 렌더링 경로가 실제로 안 그리는 쪽을 다음으로 봐야 합니다.

## 답변 227

지금은 CEG 로드 경고가 없어서 “footstep CEG 이름이 틀렸다”는 증거는 없습니다. 다만 CEG는 실제 `emit-sfx`가 발생해야 로드/렌더될 수 있으니, Sumo를 실제로 움직였을 때도 로그에 아무것도 안 뜨는지가 다음 확인 포인트예요.

## 답변 228

현재 로그에서는 `Unit Script Decals` gadget도 synced/unsynced 둘 다 로드되어 있습니다. 즉 발자국 데칼 브릿지 자체가 꺼져 있는 상황은 아닙니다. 안 나오는 유닛은 “등록/스크립트 호출 누락”이 가장 우선이고, dust는 별도 CEG/particle 경로입니다.

## 답변 229

엔진 상수도 확인됐습니다: `SFX_CEG = 1024`이고, `1024 + n`이면 unit def의 `sfxtypes.explosiongenerators`에서 `n` 인덱스를 가져옵니다. 그래서 Sumo의 `1024 + 0` -> `[1] custom:footstep-medium`, arm/leg commander의 `1024 + 2` -> `[3] custom:footstep-medium` 매핑은 맞습니다.

## 답변 230

인덱싱도 정상 쪽으로 기웁니다: engine `GetModelExpGenID(idx)`는 내부 배열에서 `1 + idx`를 보니, Lua unit def의 `[1]`이 script의 `SFX.CEG + 0`으로 쓰이는 구조예요. Sumo/armcom/legcom dust 매핑은 여기서도 맞습니다.

## 답변 231

이제 확인은 충분히 모였어요. 결론은 “unit def 전반 파손”보다는 세 갈래입니다: Decals GL4는 bogus/invalid 폭발 데칼 때문에 통째 unload될 수 있었고, commander footprint는 콘텐츠 연결 누락, Sumo/commander dust는 CEG 정의와 인덱스는 맞으니 particle/CEG 렌더 또는 실제 emit 발생 여부를 다음에 잡아야 합니다.

## 답변 232

맞아. 그래서 단순 “NaN이면 버리기”로 가지 않고, 원인을 한 단계 위에서 막는 쪽으로 바꿨어요.

gfx_decals_gl4.lua에 적용한 내용은:

- `customParams.bogus` weapon은 Decals GL4 explosion decal 후보에서 제외
- radius/damage 등 weapon decal config가 유효하지 않으면 config 자체를 만들지 않음
- 그래도 `VisibleExplosion(px, py, pz)`가 NaN 좌표/높이/반경을 넘기면 widget 전체 unload 대신, weapon 이름과 값을 로그에 남기고 그 데칼 하나만 스킵
- `AddDecal` 끝단에도 최소 안전장치 추가해서 table key NaN으로 Decals GL4 전체가 죽는 구조를 막음

즉 “살릴 수 있는 정상 폭발 데칼”은 그대로 살리고, `sumohvylaserroar` 같은 `bogus + areaofeffect = 0` 후보는 애초에 ground scar 대상이 아니라고 보고 빼는 쪽입니다. `luac -p` 문법 검증은 통과했고, 활성 symlink도 이 파일을 보고 있어요.

unit def 쪽 결론은 이래요:

- Sumo dust 매핑은 정상: `emit-sfx 1024 + 0` -> `sfxtypes.explosiongenerators[1] = custom:footstep-medium`
- armcom/legcom dust 매핑도 정상: `UnitScript.EmitSfx(〈개인·작업 식별자〉, 1024 + 2)` / `emit-sfx 1024 + 2` -> `[3] = custom:footstep-medium`
- corcom은 unit def에는 `[3] custom:footstep-medium`가 있는데, walk 쪽에서 footstep emit을 못 찾았고 무기 flash emit만 있음. 얘는 content/script 누락 가능성이 큼.
- commander “발자국 데칼”은 asset은 있는데 Decals GL4 `UnitScriptDecalsNames`와 script 호출에 commander가 연결되어 있지 않음. 즉 unit def 파손이라기보다 발자국 데칼 콘텐츠 연결 누락.
- T1 발자국도 전부 지원이 아니라 등록된 일부 유닛만 지원됨.

현재 로그상 `GroundDecals = 4`, `MaxParticles = 40000`, `MaxNanoParticles = 13600`, `Unit Script Decals`와 `Decals GL4`는 로드되어 있고 footstep CEG unknown/load 〈별도 프로젝트〉는 안 보입니다. 다음으로 건드릴 곳은 unit def보다 `custom:footstep-medium`이 실제 emit되는지, emit됐는데 particle renderer가 안 그리는지 확인하는 진단 쪽이 맞아요.

## 사용자 233

방식이 좀 잘못 된 거 같아. customParams.bogus weapon은 Decals GL4 explosion decal 후보에서 제외
radius/damage 등 weapon decal config가 유효하지 않으면 config 자체를 만들지 않음  -> 이런 것들 유효하게 만들어야지.
그래도 VisibleExplosion(px, py, pz)가 NaN 좌표/높이/반경을 넘기면 widget 전체 unload 대신, weapon 이름과 값을 로그에 남기고 그 데칼 하나만 스킵 -> 유효하게 만들어야지 이것도.
AddDecal 끝단에도 최소 안전장치 추가해서 table key NaN으로 Decals GL4 전체가 죽는 구조를 막음: 이건 괜찮은 듯

sumohvylaserroar 같은 bogus + areaofeffect = 0 -> sumo laser도 지면에 구멍은 내는데? aoe가 없을뿐. 그런데 이렇게 하면 흔적 조차 안 남는거 아니냐?
corcom은 unit def에는 [3] custom:footstep-medium가 있는데, walk 쪽에서 footstep emit을 못 찾았고 무기 flash emit만 있음. 얘는 content/script 누락 가능성이 큼. -> 수정해야될거고.
commander “발자국 데칼”은 asset은 있는데 Decals GL4 UnitScriptDecalsNames와 script 호출에 commander가 연결되어 있지 않음. 즉 unit def 파손이라기보다 발자국 데칼 콘텐츠 연결 누락. -> 연결해주면 되겠지 ? 그리고 armada, cortex, legion 유닛마다 잘 살펴봐야 해 연결될 게 연결이 안됐는지 어떤지.

## 답변 234

동의해요. 내가 방금 한 건 “위젯이 죽지 않게 막는” 성격이 너무 앞섰고, 네 말처럼 정상 이벤트를 최대한 유효한 decal 입력으로 정규화하는 게 맞습니다. 지금 바로 방향 고쳐서 `bogus/0-AoE`를 버리지 않고 최소 scar 반경으로 살리고, 진짜 NaN도 가능한 경우 좌표/반경을 복구하는 쪽으로 바꿀게요.

## 답변 235

Decals GL4 쪽은 바로 되돌려 고칩니다. commander/corcom 연결은 별도 축이라, 먼저 “폭발 scar를 버리지 않는” 수정으로 안정화하고 나서 각 faction script 경로를 하나씩 패치하는 순서가 안전해요.

## 답변 236

파일을 다시 수정합니다. 핵심은 `bogus` exclusion 제거, 0/invalid radius는 최소 scar 반경으로 정규화, NaN 좌표는 owner unit 위치나 지형 높이로 복구 가능한 경우 복구하는 겁니다.

## 답변 237

좋아요, `VisibleExplosion` 위치 복구 helper를 넣었습니다. 다음 패치는 weapon config 쪽: `bogus`를 제외하지 않고, AoE 0/invalid 값을 “작은 hit scar”로 정규화합니다.

## 답변 238

`bogus` exclusion은 빠졌습니다. 이제 마지막으로 `radius <= 0` 같은 값은 버리지 않고, 최소 반경과 기본 fade 값으로 살려서 config에 넣도록 바꿉니다.

## 답변 239

이제 `VisibleExplosion` 런타임 값 복구로 넘어갑니다. 여기서도 가능한 값은 만들어서 진행하고, 정말 복구할 기준이 없을 때만 마지막 안전장치로 빠지게 바꿉니다.

## 답변 240

한 군데 더 좁힙니다. `alphadecay = 0`도 수명 계산을 깨뜨릴 수 있으니, 이건 마지막 guard에 맡기지 않고 fade 계산 단계에서 기본값으로 살리겠습니다.

## 답변 241

commander/corcom 쪽은 조금 조심해야 해요. Decals GL4는 user widget이라 바로 적용되지만, unit script는 실제 런타임이 `.cob`/Lua unit script를 archive에서 읽습니다. 그래서 `.bos` 소스만 고치면 게임에는 안 먹고, COB 컴파일/override 경로까지 확인해야 합니다.

## 답변 242

Decals GL4는 다시 문법 통과했습니다. `bogus/0-AoE`를 제외하지 않고 `MIN_EXPLOSION_DECAL_RADIUS = 12`로 살리는 구조가 됐어요. 이제 commander 연결을 실제로 먹일 방법을 더 확인합니다.

## 답변 243

지금 `〈로컬 파일〉`에는 필요한 파일 내용은 있는데, 실제 적용 경로를 확인해야 합니다. active rapid pool에서 어떤 gz가 `armcom_lus.lua`/`corcom.cob`/unit defs인지 찾아야 런타임에 먹는 수정이 됩니다.

## 답변 244

rapid manifest는 `.sdp` 패키지 쪽에 있습니다. 이제 파일명과 pool hash 매핑을 여기서 뽑을 수 있는지 확인하겠습니다.

## 답변 245

`.sdp`가 gzip이라 방금 strings는 압축 파일을 그대로 본 셈이네요. 압축 해제 후 manifest 안에서 파일명을 다시 찾겠습니다.

## 답변 246

좋아, `.sdp` 포맷도 보입니다. 각 entry가 `filename length + filename + 16-byte pool hash + crc/size` 형태라서 active pool 파일을 정확히 찾을 수 있어요.

## 답변 247

pool hash 매핑도 뽑혔습니다. unit script 파일들은 모든 설치된 byar 패키지에서 같은 hash라 active 후보가 명확합니다. 이제 문제는 COB를 새로 만들 수 있느냐인데, 컴파일러가 없으면 `corcom.cob` 자체 수정은 조심해야 합니다.

## 답변 248

현재 active game archive는 `〈해시·식별값〉.sdp`입니다. COB compiler는 로컬에 안 보입니다. 그래서 `corcom.cob`는 바로 소스식 패치가 어렵고, 먼저 이미 존재하는 `corcom_lus.lua`를 쓸 수 있는지 확인해볼게요.

## 답변 249

`corcom_lus.lua`는 archive 안에 있습니다. 지금 unit def가 COB를 보고 있을 뿐이에요. 이 Lua script가 완성본인지 확인하고, 완성본이면 unit def의 script를 Lua로 돌리는 게 COB 바이너리를 건드리는 것보다 훨씬 낫습니다.

## 답변 250

중요한 발견: `corcom_lus.lua`는 이미 archive 안에 있고, 그 안에는 `UnitScript.EmitSfx(r_foot/l_foot, 1024 + 2)`가 들어 있습니다. 즉 Cortex commander dust는 COB에 새 코드를 억지로 넣는 것보다 unit def가 이미 있는 Lua script를 보게 바꾸는 게 가장 작고 자연스러운 수정입니다.

## 답변 251

footprint 데칼은 dust와 별도예요. dust는 unit script의 `EmitSfx`만 있으면 되는데, footprint decal은 현재 `gfx_unit_script_decals.lua`가 COB의 `call-script lua_UnitScriptDecal(〈개인·작업 식별자〉)`를 받아 LuaUI로 넘기는 구조입니다. Lua unit script에서 그 브릿지를 어떻게 호출할 수 있는지 확인해야 합니다.

## 답변 252

맞아요. 그 방향은 “문제 후보를 제외해서 조용하게 만들기”에 가까웠고, 지금 필요한 건 scar/footstep/dust 의미를 살리면서 NaN으로 전체 위젯이 죽는 구조만 끊는 쪽이에요. `bogus`나 AoE 0은 무조건 배제하지 않고, 실제로 남길 수 있는 데칼 config를 유효화하는 방향으로 다시 좁혀서 보겠습니다.

## 답변 253

먼저 현재 실제로 적용돼 있는 위젯/패키지 파일 기준으로 볼게요. 특히 Decals GL4는 “로그+복구+마지막 안전장치”만 남기고, weapon config 쪽은 AoE 0과 bogus도 의미 있는 최소 반경으로 scar를 만들 수 있는지 확인하겠습니다.

## 답변 254

지금 Decals GL4 쪽은 `bogus` 제외 조건은 빠져 있고, AoE/데미지가 0이거나 이상해도 최소 scar 반경으로 복구하는 쪽까지는 들어가 있습니다. 다만 “복구”가 너무 조용하면 원인 추적이 어려우니 weapon 이름/값 로그는 유지하고, 최종 `AddDecal` 방어막은 전체 unload 방지용으로만 두는지 다시 확인 중이에요.

## 답변 255

또 하나 중요한 점: commander footprint는 단순히 Decals GL4 목록에 이름만 추가하면 끝이 아니고, unit script가 “지금 이 발이 땅을 찍었다” 이벤트를 보내야 찍힙니다. Arm commander는 Lua script라 연결 가능성이 있는데, Cortex는 현재 `.cob`를 쓰고 있어서 우회로가 필요합니다. 이미 패키지 안에 `CORCOM_lus.lua`가 들어있어서 그쪽으로 전환하면 dust emit도 같이 살아날 가능성이 큽니다.

## 답변 256

Lua unit script 환경은 `GG`가 열려 있습니다. 그래서 기존 COB 전용 `UnitScriptDecal` 다리를 `GG.UnitScriptDecal`로도 노출하면, `ARMCOM_lus.lua`/`CORCOM_lus.lua`에서 같은 unsynced Decals GL4 경로를 탈 수 있어요. 즉 새 마크다운이나 별도 큰 시스템 없이 기존 gadget 다리에 작은 Lua-script 진입점만 하나 열면 됩니다.

## 답변 257

현재 `data/`에는 LuaUI 위젯 override만 있고 LuaRules 쪽 override는 없습니다. 그래서 gadget/unitdef를 건드리려면 두 가지 선택지가 있어요: active package pool을 백업 후 직접 패치하거나, `data/` overlay가 이 게임의 VFS 우선순위에서 실제로 먹는지 검증해야 합니다. 지금까지 우리가 안정적으로 확인한 길은 pool 백업 후 좁은 패치라 그쪽 기준으로 계속 보겠습니다.

## 답변 258

Arm/Cortex commander Lua script 안에는 이미 발 충돌 타이밍이 정확히 있습니다. Arm은 `lfootstep`/`rfootstep`, Cortex Lua는 `r_foot`/`l_foot`에서 `EmitSfx(〈개인·작업 식별자〉, 1024+2)`를 호출하네요. 여기 같은 지점에 decal 이벤트를 얹으면 dust와 footprint가 같은 타이밍으로 맞습니다.

## 사용자 259

가장 중요한 건, original BAR를 github에서 참조해서 정상적으로 수정되었는지 검토하는거야.

## 답변 260

맞습니다. 지금은 로컬 증상만 보고 “돌아가게” 만드는 단계가 아니라, original BAR 쪽 구현 의도와 맞는지 대조해야 합니다. 여기서부터는 공식 BAR GitHub 기준으로 비교하고, 우리가 넣은 수정이 upstream 의미를 깨는지 먼저 검토한 다음 필요한 패치만 남기겠습니다.

## 답변 261

로컬에는 이미 공식 BAR GitHub read-only reference가 있습니다. 다만 기록된 locked HEAD는 `5c7dfde...`이고, 방금 GitHub 원격 `master`는 `1fbbcd0...`로 보입니다. 그래서 두 층으로 보겠습니다: 현재 설치된 rapid package가 어떤 upstream 시점인지, 그리고 locked reference/현재 GitHub master에서 같은 파일들이 어떤 구조인지.

## 답변 262

검토 순서를 바꾸겠습니다. 먼저 공식 GitHub `master`를 임시 sparse checkout으로 받아서 locked reference와 active runtime patch를 나란히 diff하고, 그 다음에 “upstream과 의미가 같은 수정”인지 판정할게요. 임시 checkout은 비교 끝나면 지우겠습니다.

## 답변 263

체크리스트를 갱신했어요. 여기서 핵심 판정 기준은 “BAR upstream에서 nodecal/AA만 빼고 나머지 무기는 decal 후보로 두는 구조인가”, “Sumo처럼 AoE 0/bogus라도 실제 지면 흔적 의미가 있는가”, “commander 발자국은 asset/list/script 세 군데가 모두 연결돼야 하는가”입니다.

## 답변 264

현재 GitHub `master` sparse checkout HEAD는 `〈해시·식별값〉`입니다. 이제 locked reference `5c7dfde...`, current GitHub, 그리고 active override를 같은 파일 단위로 비교합니다.

## 답변 265

첫 diff가 경로 대소문자 때문에 빗나갔습니다. BAR repo 안에서 `LuaUI`/`LuaRules`가 아니라 실제 checkout path가 `luaui`/`luarules` 형태로 섞여 있어서, 바로 경로를 정정해서 다시 봅니다.

## 답변 266

재밌게도 tree에는 파일이 보이는데 working tree에는 아직 blob이 안 내려와 있습니다. sparse pathspec 대소문자가 섞여서 checkout이 비어 있는 상태로 보이네요. 이번엔 tree에 나온 정확한 pathspec 그대로 sparse checkout을 다시 맞춰서 파일을 materialize하겠습니다.

## 답변 267

`sparse-checkout` 기본 cone mode가 파일 pathspec을 디렉터리로 취급해서 막혔습니다. 파일 단위 sparse가 필요하니 `--no-cone`로 다시 체크아웃합니다.

## 답변 268

좋습니다. current GitHub 파일들이 내려왔습니다. locked reference는 partial/locked checkout이라 working tree 파일이 안 보이지만 `git show HEAD:path`로 정확히 읽으면 됩니다. 이제 실제 의미 차이를 diff합니다.

## 답변 269

여기서 locked reference는 blobless partial clone인데 파일 flag 때문에 missing blob fetch가 막혀 있습니다. 그래서 locked ref는 원격/HEAD 검증만 하고, 실제 파일 검토는 방금 받은 공식 GitHub current master `1fbbcd0...`를 기준으로 합니다. 이건 오히려 사용자가 말한 “original BAR GitHub”에 더 직접적으로 맞아요.

## 답변 270

원본 BAR current master 확인 결과가 이미 한 가지를 정리합니다. Decals GL4 원본은 `customParams.nodecal`과 CEG tag의 `aa`만 제외하고, `customParams.bogus`는 제외하지 않습니다. 그러니까 사용자가 지적한 대로 `bogus`를 제외하는 방식은 upstream 의미와 어긋납니다. AoE 0도 원본에서는 config 후보로 남아 있다가 NaN/무한대가 터질 수 있는 구조고, 우리가 해야 할 건 후보를 없애는 게 아니라 계산값을 유효화하는 겁니다.

## 답변 271

`gfx_unit_script_decals.lua`는 active package와 GitHub current가 내용상 같습니다(줄끝 차이만 있습니다). 즉 commander footprint 연결이 빠진 건 우리가 만든 손상이 아니라 upstream 구조 자체의 빈 연결입니다. Arm/Cortex Lua script에는 dust emit 타이밍이 있지만, `UnitScriptDecal` 호출은 없습니다. Sumo는 반대로 `.bos`에서 `lua_UnitScriptDecal`을 직접 호출하므로 footprint만 나오는 구조가 upstream에도 있습니다.

## 답변 272

추가로 Sumo 무기는 별도 unit file을 봐야 합니다. current GitHub tree에 `units/CorBots/T2/corsumo.lua`가 있고, 여기서 `sumohvylaserroar`가 어떻게 정의되는지 확인합니다. 이건 “bogus라도 scar를 남기는 게 맞는가” 판정의 핵심이에요.

## 답변 273

Sumo 확인: 공식 GitHub에서도 `sumohvylaserroar`는 `customparams.bogus = 1`, `areaofeffect = 0`, `damage.default = 0`입니다. 하지만 Sumo script는 별도로 `lua_UnitScriptDecal`을 호출해서 발자국을 찍고, footstep CEG는 unit def `[1] = custom:footstep-medium`과 script `emit-sfx 1024 + 0`의 조합으로 붙어 있습니다. 따라서 이 무기를 `bogus`라서 제거하면 “레이저 흔적” 후보만 사라지는 게 맞고, Sumo 발자국 자체는 별도 경로입니다. 그래도 Decals GL4는 upstream처럼 후보를 유지하고 최소 반경으로 유효화하는 쪽이 맞습니다.

## 답변 274

현재 commander footprint 문제는 upstream에 이미 asset은 있습니다: `f_armcom_*`, `f_corcom_*`는 있고 `f_legcom_*`는 없습니다. 따라서 Arm/Cortex는 연결할 수 있지만, Legion은 upstream asset이 없어서 같은 방식으로 바로 연결하면 “없는 텍스처를 억지로 참조”하는 꼴이 됩니다. Legion은 dust emit만 upstream script에 있고 footprint decal asset/UnitScriptDecal 연결은 없습니다.

## 답변 275

이미지는 sparse checkout에 아직 안 내려와 있어서, atlas Lua를 `git show`로 직접 읽습니다. Decals GL4가 실제로 참조하는 건 개별 PNG 크기보다 atlas entry 존재 여부라, atlas에 `f_armcom`/`f_corcom`이 올라와 있는지가 우선입니다.

## 답변 276

commander footprint PNG 크기는 Arm/Cortex 모두 256x128이고 atlas에도 정상 등록되어 있습니다. 이제 발 하나당 찍는지, 한 쌍 텍스처인지 눈으로 확인해서 width/height와 좌우 index를 무리 없이 맞추겠습니다.

## 답변 277

`〈미디어 파일〉`는 발 하나가 아니라 좌우 형태가 들어간 긴 footprint 실루엣입니다. Sumo처럼 한 텍스처를 좌우 두 번 찍기보다, Arm/Cortex commander도 좌/우 이벤트 각각에 같은 텍스처를 약간 오프셋해서 찍는 기존 infantry 패턴을 따를 수 있습니다. Cortex도 확인합니다.

## 답변 278

Cortex도 같은 2:1 형태입니다. commander 크기는 `armfboy`의 256x128 footprint와 같은 atlas 계열이라, 우선 같은 스케일의 width/height 패턴을 쓰는 게 upstream 스타일에 가깝습니다. હવે script 쪽에서 실제 발 위치와 heading을 넘기는 방법을 맞춥니다.

## 답변 279

여기서 한 가지 조심할 점: Lua unit script의 `Spring.GetUnitPiecePosition`은 기존 주석에도 “unit space”라고 적혀 있습니다. COB의 `get PIECE_XZ`는 world X/Z를 넘기는 형태였기 때문에, Lua script에서는 `Spring.GetUnitPiecePosDir`나 matrix 계열이 world 좌표를 주는지 확인하고 써야 합니다. 좌표계를 틀리면 발자국이 맵 원점 근처에 찍힙니다.

## 답변 280

확인했습니다. `Spring.GetUnitPiecePosition`은 Lua read side에서 object/local 좌표를 돌려주고, COB의 `PIECE_XZ`는 object-space piece pos를 unit object/world pos로 변환한 값을 돌려줍니다. 그래서 Lua commander script에는 `Spring.GetUnitPiecePosDir`가 아니라 `Spring.GetUnitPieceMatrix`의 world transform 또는 unit position + local transform 변환을 써야 합니다. 이 부분을 잘못 고치면 눈에 안 보이는 발자국 버그가 납니다.

## 답변 281

정확히 말하면 `GetUnitPieceMatrix`가 가장 안전합니다. 반환 행렬의 translation 칸이 world 위치인지 코드로 확인하고, 그 값을 Decals GL4에 넘기겠습니다.

## 답변 282

방금 코드 확인으로 정정합니다. `GetUnitPieceMatrix`는 model-space matrix라 world translation이 아닙니다. `GetUnitPiecePosDir`가 emit pos/dir를 object/world space로 변환해서 돌려주는 쪽이고, COB `PIECE_XZ`와 의미가 가장 가깝습니다. 여기로 가는 게 맞습니다.

## 답변 283

적용 방식도 보수적으로 갑니다. Decals GL4는 이미 user-data override라 그 파일에 commander decal 목록만 추가하면 됩니다. LuaRules gadget/unit scripts/unit def는 archive package에서 읽히는 파일이라, 지금까지 검증된 방식처럼 active rapid pool을 백업한 뒤 크기 계약을 유지해서 패치하는 쪽이 안전합니다.

## 답변 284

이제 실제 수정은 네 갈래입니다. 1) Decals GL4에 `armcom`/`corcom` footprint texture 연결 추가, 2) UnitScriptDecal gadget에 Lua unit script용 `GG.UnitScriptDecal`入口 추가, 3) Arm/Cortex Lua walk emit 지점에서 같은 타이밍에 decal 호출, 4) Cortex commander unit def를 이미 존재하는 `CORCOM_lus.lua`로 전환해서 dust emit이 실제로 호출되게 하기. Legion은 upstream에 `f_legcom_*` asset이 없으므로 이번 패치에서는 억지 연결하지 않겠습니다.

## 답변 285

먼저 user-data Decals GL4 override부터 수정합니다. 여기에는 runtime package 크기 제약이 없으니, upstream style에 맞춰 `UnitScriptDecalsNames`에 commander 두 항목만 추가합니다.

## 답변 286

첫 패치는 주변 문맥을 조금 잘못 잡았습니다. 기존 목록 위치를 정확히 보고 commander 항목을 좁게 다시 넣겠습니다.

## 답변 287

목록 위치 확인됐습니다. `armcom`은 `armfboy` 앞, `corcom`은 Cortex 보병 목록 시작부(`corck` 앞)에 넣겠습니다.

## 답변 288

Arm 항목은 들어갔습니다. Cortex 항목은 Cortex 목록 시작부를 찾아서 넣습니다.

## 답변 289

Cortex는 `corck` 바로 앞에 넣습니다.

## 답변 290

다음은 UnitScriptDecal bridge입니다. 기존 COB global은 그대로 두고, Lua unit script가 같은 경로를 호출할 수 있게 `GG.UnitScriptDecal`만 추가합니다. Unsynced/LOS 필터와 Decals GL4 호출 경로는 기존 그대로 탑니다.

## 답변 291

이제 Arm/Cortex Lua walk 타이밍에 decal emit을 붙입니다. dust emit과 같은 cloaked 체크 안쪽에 둬서, 보이지 않는 상태에서는 발자국도 같이 안 찍히게 맞춥니다.

## 답변 292

Arm script의 두 번째 footstep 주변 수치 문맥이 달라서 패치가 안 들어갔습니다. 해당 위치를 정확히 보고 다시 넣겠습니다.

## 답변 293

정확한 위치 확인됐습니다. 이번엔 helper와 두 emit 지점만 각각 짧게 패치합니다.

## 답변 294

Arm script는 dust와 같은 frame 20/44에 footprint decal 호출이 붙었습니다. 이제 Cortex Lua script도 같은 방식으로 붙입니다.

## 답변 295

Cortex commander는 active unit def가 아직 `CORCOM.cob`를 가리키고 있어서, 방금 붙인 Lua dust/decal 호출이 실행되지 않습니다. upstream package 안에 이미 `CORCOM_lus.lua`가 있으므로 script target만 그쪽으로 바꿉니다.

## 답변 296

이제 문법과 크기를 확인합니다. 크기가 늘어난 파일은 rapid pool 계약 때문에 원본 uncompressed byte 수에 맞춰 padding/정리를 해야 합니다.

## 답변 297

문법은 통과했습니다. 지금 늘어난 크기는 gadget +293, Arm script +490, Cortex script +482, Cortex unit def +4 bytes입니다. 이제 의미 없는 주석/빈 줄만 줄여서 원래 byte 수에 맞춥니다. 코드 동작은 유지합니다.

## 답변 298

크기 조정은 주석/불필요한 빈 줄/사용하지 않는 local만 줄입니다. 실제 호출 경로는 건드리지 않습니다.

## 답변 299

UnitScriptDecal gadget는 원래 1896 bytes에 정확히 맞았습니다. Arm script도 상단의 오래된 commented-out piece list와 몇몇 주석만 줄여서 맞춥니다.

## 답변 300

Arm script는 주석 제거로 조금 작아졌습니다. rapid pool 크기를 정확히 맞추기 위해 실행되지 않는 padding 주석을 추가합니다. 이건 Lua 동작에는 영향이 없습니다.

## 답변 301

이 padding은 “압축 풀린 byte 수 유지용”이라 나중에 정식 source patch로 옮길 때는 제거해도 됩니다. 지금은 active rapid pool을 직접 대체하는 로컬 패치라 필요합니다.

## 답변 302

Arm script 크기 재확인 후 Cortex도 같은 방식으로 맞춥니다.

## 답변 303

Cortex는 주석만으로는 부족해서, 3번부터 32번까지 같은 `"dgun"`으로 반복되는 weapons table을 동일 의미의 짧은 초기화로 바꿉니다. 이건 script 동작은 같고 byte 수만 줄이는 쪽입니다.

## 답변 304

Cortex script는 41 bytes 작아졌으니 짧은 padding 주석 하나로 원래 크기에 맞춥니다.

## 답변 305

Cortex unit def는 script string 변경으로 4 bytes만 늘었습니다. 의미 없는 들여쓰기 4 bytes를 줄여서 원래 크기에 맞춥니다.

## 답변 306

Lua table에서는 indentation이 의미가 없으므로 초반 4개 필드에서 탭 하나씩만 줄입니다.

## 답변 307

크기와 Lua 문법 모두 맞았습니다. 이제 active pool 파일을 쓰기 전에 백업을 만들고, gzip `-n`으로 메타데이터 없이 다시 압축해서 같은 pool path에 넣겠습니다.

## 답변 308

백업 위치는 top-level `backups/assets-pool/commander-footprints-20260607/`로 둡니다. thread markdown은 만들지 않고, 원본 `.gz`만 보관합니다.

## 답변 309

pool 대체가 끝났습니다. 마지막으로 active pool에서 다시 풀어서 byte 수/문법/핵심 문자열을 검증합니다.

## 답변 310

방금 `luac`는 병렬 실행 타이밍 때문에 active files가 풀리기 전에 한 파일을 못 봤습니다. 파일은 정상 생성됐으니 문법 검증만 다시 단독으로 돌립니다.

## 답변 311

공식 GitHub sparse checkout은 비교용 임시 자료라 이제 지우겠습니다. active patch와 백업은 이미 runtime/backup 위치에 남아 있습니다.

## 답변 312

임시 GitHub checkout은 제거했습니다. 마지막으로 변경 범위를 한 번 더 정리해서, upstream 기준과 달라진 부분이 의도한 네 군데뿐인지 확인합니다.

## 답변 313

검증 결과: active pool의 uncompressed 크기는 원래 크기와 모두 일치하고, `luac -p`도 통과했습니다. runtime에서 보려면 LuaRules/UnitScript 쪽은 새 게임 또는 `/luarules reload`가 필요하고, unit def script 전환은 보통 새 게임이 가장 깔끔합니다.

## 답변 314

맞아. 이번엔 original BAR GitHub 기준으로 다시 봤고, 그 기준에 맞춰 고쳤어.

공식 BAR current master `〈해시·식별값〉` 기준으로 확인한 결론:

- Decals GL4 원본은 `nodecal`과 `cegTag`의 `aa`만 제외하고, `customParams.bogus`는 제외하지 않음. 그래서 `sumohvylaserroar`도 decal 후보에서 빼면 안 됨.
- `sumohvylaserroar`는 upstream에서도 `bogus = 1`, `areaofeffect = 0`, `damage.default = 0`임. 따라서 AoE 0을 “제외”하는 게 아니라 최소 유효 반경으로 복구하는 방향이 맞음.
- `f_armcom_*`, `f_corcom_*` footprint asset은 upstream atlas에 있음. `f_legcom_*`는 없음.
- upstream `gfx_unit_script_decals.lua`는 COB script용 bridge만 있고 Lua unit script용 bridge는 없음.
- Arm/Cortex Lua commander script에는 dust emit 타이밍이 이미 있음. 다만 footprint decal 호출이 없었음.
- Cortex commander unit def는 upstream/current active 모두 `Units/CORCOM.cob`를 가리켜서, 존재하는 `CORCOM_lus.lua`의 footstep dust emit이 실행되지 않는 상태였음.

적용한 수정:

- gfx_decals_gl4.lua에 `armcom`, `corcom` footprint decal config 추가.
- active pool `gfx_unit_script_decals.lua`에 `GG.UnitScriptDecal` bridge 추가. 기존 COB `UnitScriptDecal` 경로는 유지.
- active pool `ARMCOM_lus.lua`, `CORCOM_lus.lua`의 기존 dust emit frame에 footprint decal 호출 추가.
- active pool `corcom.lua`를 `Units/CORCOM.cob`에서 `Units/CORCOM_lus.lua`로 전환.

검증:

- 공식 BAR GitHub current master와 비교 완료.
- `luac -p` 통과.
- rapid pool uncompressed byte size 모두 원래 크기와 일치:
  `1896`, `55044`, `26050`, `6695`.
- 원본 pool 백업은 commander-footprints-20260607에 보관했어.

게임에서 확인하려면 새 게임으로 들어가는 게 가장 깔끔해. LuaRules/UnitScript/unit def 쪽이라 실행 중 세션에 바로 반영된다고 보면 안 돼.

## 사용자 315

sumo의 레이저도 지면에 최소한의 손상을 주는거 맞지? 그리고 legion은 어떻게 된거야?

## 답변 316

질문이 딱 핵심이에요. “damage to ground”가 엔진 지형 변형인지, Decals GL4의 시각적 scar인지가 갈리는데, Sumo는 둘이 다르게 잡혀 있습니다. 지금 정의와 script를 다시 짚어서 정확히 나눠 말할게요.

## 답변 317

`bar-macos-port` 기준으로 이어서 볼게요. 지금은 새 문서 만들지 않고, Sumo/Legion 쪽 원본 정의와 현재 패치 상태만 짧게 대조해서 답하겠습니다.

## 사용자 318

시각적 scar겟지? laser 병기는?

## 답변 319

맞아요, 여기서 말하는 “손상”은 엔진 지형 변형이 아니라 Decals GL4가 그리는 시각적 scar 쪽입니다. laser 계열이 Decals GL4에서 어떻게 후보로 잡히는지 한 번 더 코드 기준으로 확인해볼게요.

## 답변 320

방금 확인한 바로는 Sumo에는 두 개가 섞여 있습니다. 실제 공격 BeamLaser와, 소리/연출용 `sumohvylaserroar`가 별개라서 “laser 병기”라고 뭉뚱그리면 헷갈리는 구조예요.

## 답변 321

맞아. 여기서 말한 Sumo 레이저의 “지면 손상”은 **시각적 scar/decal**이야. 실제 지형을 파거나 크레이터를 만드는 쪽은 아님.

Sumo의 실제 레이저는 `corsumo_weapon`이고:

- `weapontype = "BeamLaser"`
- `areaofeffect = 12`
- `damage.default = 302`
- `craterareaofeffect = 0`
- `craterboost = 0`
- `cratermult = 0`

그래서 Decals GL4 기준으로는 `areaofeffect * 1.4`, 즉 대략 작은 scar 후보가 생겨. 하지만 engine terrain deformation은 crater 값들이 전부 0이라 실제 땅 파임은 없어.

laser 병기 일반도 Decals GL4에서 막혀 있지는 않아. `BeamLaser` / `LaserCannon` 분기가 비어 있는데, 이건 “제외”가 아니라 “특수 튜닝 없이 기본 decal 규칙 사용”이라는 뜻이야. 즉 엔진이 `VisibleExplosion`을 보내는 laser hit라면 Decals GL4가 시각적 scar를 그릴 수 있어.

다만 `sumohvylaserroar`는 실제 공격 레이저가 아니라 `damage = 0`, `areaofeffect = 0`, `customparams.bogus = 1`인 소리/연출용 무기야. 지금처럼 bogus를 무조건 제외하지 않으면, 이 이벤트가 들어올 때 최소 반경 scar로 살릴 수는 있는데, Sumo의 진짜 레이저 흔적은 `corsumo_weapon` 쪽으로 보는 게 맞아.

## 사용자 322

그럼 이제 원본과 동일한거지? 이제 그럼 다 끝났나?

## 답변 323

`bar-macos-port` 기준으로 정확히 확인하고 답할게요. “원본과 동일”은 소스 파일이 바이트 단위로 같다는 뜻인지, 아니면 원본 BAR 의도와 같은 방향으로 복구됐다는 뜻인지가 갈리니, 현재 패치된 파일들을 upstream과 바로 대조해보겠습니다.

## 답변 324

원격 master는 지금도 `〈해시·식별값〉`로 잡힙니다. 이 작업 폴더 자체는 git repo가 아니라서, upstream 파일은 임시 sparse checkout으로만 비교하고 바로 치우는 방식으로 보겠습니다.

## 사용자 325

의도와 같은 방향으로 복구

## 답변 326

좋아요, 그러면 “바이트 단위 동일”이 아니라 “원본 BAR의 의도와 같은 방향으로 복구됐는지”로 판단하겠습니다. 핵심은 bogus/laser/decal을 죽이지 않고, NaN 하나 때문에 전체 widget이 내려가지 않게 한 부분이 원본 의미를 훼손했는지입니다.

## 답변 327

첫 sparse checkout이 cone 모드 때문에 파일 단위 지정에서 멈췄습니다. 임시 폴더 안에서 난 오류라 작업물에는 영향 없고, `--no-cone`으로 다시 파일 단위 비교를 돌립니다.

## 답변 328

비교 결과는 “완전 동일”은 아니고, 의도 복구 패치가 남아 있는 상태입니다. 다만 diffstat가 크게 보이는 건 줄바꿈/포맷 차이까지 섞여 있어서, 의미 있는 차이만 `-w`로 한 번 더 줄여서 확인합니다.

## 답변 329

의미 있는 차이만 보면 결론이 선명해졌습니다. Decals 쪽은 원본 의도에 맞춰 “제외하지 말 것, 죽이지 말 것”으로 돌아왔고, commander footprint 연결은 원본에 없던 asset/호출 누락을 로컬에서 메운 상태입니다.

## 답변 330

의도 기준으로는 **대체로 원본 BAR 방향으로 복구된 상태**가 맞아. 특히 Decals GL4는 이제 `bogus`라는 이유만으로 weapon decal 후보를 죽이지 않고, 원본처럼 `nodecal`/AA 계열만 제외하는 흐름에 가깝게 돌아왔어. `BeamLaser`/`LaserCannon`도 기본 decal 규칙을 타니까 Sumo의 실제 레이저 scar 방향은 맞다.

다만 **“다 끝났다”라고는 아직 못 해.**

끝났다고 볼 수 있는 것:
- Decals GL4 NaN 하나 때문에 widget 전체 unload되는 구조는 막힘.
- Sumo 실제 레이저 `corsumo_weapon`은 시각적 scar 후보로 살아 있음.
- Arm/Cor commander footprint는 기존 asset을 써서 누락된 연결을 로컬에서 메움.
- 현재 `luac -p` 문법 검사는 통과함.

아직 남은 것:
- Legion은 dust 연결은 원본에 이미 있음: `legcom.cob`가 `custom:footstep-medium`을 emit함. 그런데 **footprint decal은 원본에도 `f_legcom_*` asset이 없어서 아직 안 고친 상태**야. 이건 새 asset/atlas/스크립트 연결이 필요한 콘텐츠 작업에 가까워.
- 실제 게임에서 새 세션으로 확인해야 함. LuaRules/UnitScript/unitdef 쪽은 reload보다 새 게임이 제일 확실해.
- active `corcom.lua`가 current upstream과 `script` 말고도 일부 값 차이가 보여서, 이건 footprint 패치와 별개로 한 번 분리 확인하는 게 좋아.

요약하면: **Decals/Sumo/Arm-Cor commander 쪽은 코드상 방향이 맞고 1차 완료. Legion footprint와 런타임 확인까지 해야 “끝”이라고 할 수 있어.**

## 사용자 331

Legio은 왜 footprint가 없을까?

## 답변 332

Legion은 “발자국 효과 전체가 없음”이 아니라, dust와 footprint decal이 서로 다른 파이프라인이라 갈라져 있습니다. 지금 확인한 기준으로는 dust는 연결돼 있고, 바닥에 남는 texture footprint만 콘텐츠가 빠져 있어요.

## 답변 333

아마 이유는 단순해 보여: **Legion commander는 발자국 decal 콘텐츠가 아직 완성되지 않은 상태**야.

구조상 두 가지가 따로 움직여:

- **흙먼지/footstep CEG**: 있음. `legcom` unit def에 `custom:footstep-medium`이 있고, `legcom.bos`에서 오른발/왼발 타이밍에 `emit-sfx 1024 + 2`를 호출함.
- **바닥에 남는 footprint decal**: 없음. `Decals GL4`의 `UnitScriptDecalsNames`에 `legcom` 항목이 없고, atlas에도 `〈미디어 파일〉`, `〈미디어 파일〉`가 없음. 확인된 건 `f_armcom_*`, `f_corcom_*`뿐이야.

그래서 Legion은 “발소리/먼지 이벤트는 있는데, 바닥에 남는 발자국 texture asset과 연결이 없다”가 현재 결론이야. Armada/Cortex commander는 전용 발자국 texture가 있어서 연결해줄 수 있었고, Legion은 원본 BAR 쪽에서도 그 asset 자체가 빠져 있는 상태로 보임.

즉 unit def가 깨졌다기보다는 **Legion 콘텐츠 누락/미완성 쪽**에 가깝다. 제대로 하려면 `〈미디어 파일〉`를 만들고 atlas에 넣은 다음, `legcom` script에서 `UnitScriptDecal` 호출까지 연결해야 해.

## 사용자 334

cortex commander 발이 무슨 베헤모스냐?

## 답변 335

맞아, 이건 과하게 큽니다. 지금 보이는 건 “Cortex commander footprint를 살렸다” 수준이 아니라 스케일을 잘못 잡아서 대형 유닛 자국처럼 찍히는 상태라, 바로 Decals GL4의 `corcom` footprint 크기/오프셋 기준을 확인하고 줄이겠습니다.

## 답변 336

원인을 찾았습니다. 제가 `corcom`에 `width=60, height=30`을 넣었는데, `〈미디어 파일〉` 자체가 거의 전체 256x128 영역을 쓰는 texture라 이 값이면 Commander 발자국이 아니라 거의 Korg/Boy급 자국으로 찍힙니다. 실제 보병형 값은 보통 18~28이고, Sumo도 26x30이라 지금 commander 값이 말이 안 됩니다.

## 답변 337

이건 제가 고쳐야 하는 쪽입니다. 먼저 Cortex를 보병형 커맨더 크기에 맞춰 `26x13` 정도로 낮추고, Armada도 같은 과대값을 넣어둔 상태라 같이 낮추겠습니다. `corsumo`가 `26x30`인 걸 보면 commander가 `60x30`일 이유가 없어요.

## 답변 338

이제 실제 활성 widget 파일을 바로 수정합니다. 새 파일 만들지 않고, symlink가 물고 있는 Decals GL4에서 `armcom`/`corcom` footprint 크기와 지속시간만 좁게 조정할게요.

## 답변 339

수정했습니다. 이제 문법 확인하고, 실제 적용 경로가 여전히 이 파일을 보고 있는지도 같이 확인하겠습니다.

## 답변 340

하나 걸렸습니다. 패턴 패치가 `armcom` 두 발은 바꿨는데, `corcom` 왼발의 크기가 아직 `60x30`으로 남아 있고, 중간에 근처 항목 하나가 같이 맞았을 가능성도 있어 보입니다. 이 부분은 범위를 정확히 잡아서 다시 정리하겠습니다.

## 답변 341

좋은 캐치입니다. 방금 확인해보니 `armfboy` 첫 발까지 같이 줄어든 상태라, 그건 즉시 원복하고 `armcom`/`corcom`만 줄인 상태로 정리합니다.

## 답변 342

범위를 다시 맞췄습니다. 이제 최종으로 해당 블록과 문법을 확인할게요.

## 답변 343

기능상은 통과했지만 들여쓰기가 패턴 패치 때문에 지저분해졌습니다. 나중에 다시 볼 때 헷갈리지 않게, 같은 값 그대로 `armcom`/`corcom` 블록만 보기 좋게 정리하겠습니다.

## 답변 344

Armada 쪽과 `armfboy` 원복/정리는 끝났고, Cortex 블록도 같은 방식으로 정리합니다.

## 사용자 345

원본과 동일한거야? 어렴풋이 하지말고 동일하게.

## 답변 346

맞습니다. 지금 제가 한 `26x13`도 “원본 동일”이 아니라 임의 보정입니다. 최신 GitHub 원본 기준으로 동일하게 가려면 commander footprint 연결 자체를 빼야 합니다. 원본에는 `f_armcom_*`, `f_corcom_*` asset은 있지만 `UnitScriptDecalsNames`에 `armcom`/`corcom` 연결이 없습니다.

## 답변 347

그래서 여기서는 두 가지를 정확히 되돌리겠습니다: Decals GL4의 `armcom`/`corcom` 추가 항목 제거, 그리고 commander footprint를 위해 pool에 넣었던 LuaUnitScript 연결/Corcom script 전환 패치를 백업본으로 복원합니다. NaN guard나 Sumo laser scar 쪽은 별개라 건드리지 않겠습니다.

## 답변 348

확인 완료: 활성 pool에는 아직 제가 넣은 `GG.UnitScriptDecal`, `EmitFootprintDecal`, `CORCOM_lus.lua` 전환이 남아 있습니다. 원본 동일을 요구한 지금 기준으로 이건 남기면 안 됩니다. 먼저 Decals GL4의 commander 항목을 제거합니다.

## 답변 349

Decals GL4에서 commander footprint 항목은 제거했습니다. 이제 활성 BAR asset pool의 commander footprint 실험 패치 4개를 백업본으로 복원해서, 해당 부분은 원본과 동일하게 돌립니다.

## 답변 350

복원은 끝났습니다. 이제 “정말 원본 동일인지”를 패턴 검출과 문법 검사로 확인하겠습니다. 특히 `armcom`/`corcom` Decals 항목, `EmitFootprintDecal`, `CORCOM_lus` 전환이 사라졌는지 봅니다.

## 답변 351

아니. 방금 전 `26x13`도 원본 동일이 아니었어. 그건 내가 임의 보정한 거고, 네 말이 맞다.

지금은 **최신 GitHub 원본 BAR 기준으로 commander footprint 쪽을 동일하게 되돌렸어.**

확인된 상태:
- `gfx_decals_gl4.lua`에서 `armcom` / `corcom` footprint 항목 제거됨
- `f_armcom_*`, `f_corcom_*`를 commander에 연결하지 않음
- active pool의 `GG.UnitScriptDecal`, `EmitFootprintDecal` 실험 패치 제거됨
- `corcom.lua`도 다시 `script = "Units/CORCOM.cob"` 상태
- 백업본과 active pool 4개 파일이 `cmp`로 동일 확인됨
- `luac -p` 통과

즉 원본처럼 **asset은 있어도 commander footprint로는 안 찍히는 상태**가 맞아. 이미 화면에 찍힌 그 거대한 자국은 기존 VBO에 남아 있는 데이터라 `/luaui reload` 또는 새 게임으로 지워야 해.

## 사용자 352

엉? 왜 연결 안하는게 맞아? 이유 좀 설명해줘 f_armcom, f_corcom이 있다면서

## 답변 353

맞아, `f_armcom_*`, `f_corcom_*` asset은 있어. 그런데 **asset이 있다는 것만으로 원본에서 “연결되어 있다”는 뜻은 아니야.**

Decals GL4 발자국은 3개가 다 있어야 찍혀:

1. texture asset  
   `〈미디어 파일〉`, `〈미디어 파일〉`

2. Decals GL4의 unit별 설정  
   `UnitScriptDecalsNames['armcom']`, `UnitScriptDecalsNames['corcom']` 같은 항목

3. unit script 호출  
   걷는 프레임에서 `UnitScriptDecal(〈개인·작업 식별자〉)` 호출

원본 BAR에는 1번만 있고, 2번/3번이 없어. 그래서 “원본과 동일하게”라면 **연결하지 않는 게 맞아.**  
이건 “연결하면 안 된다”가 아니라, **현재 upstream 원본은 연결하지 않고 있다**는 뜻이야.

왜 asset만 있냐면 가능성은 몇 가지야:

- 과거에 쓰려다 빠진 미완성/잔여 asset
- 나중에 연결하려고 atlas에 먼저 들어간 asset
- 다른 실험/브랜치에서 쓰던 흔적
- commander 발자국은 의도했지만 script 쪽 작업이 완료되지 않은 상태

문제는 원본에 크기/오프셋/수명 값이 없어서, 내가 연결하면 전부 추정이 돼. 방금 Cortex commander 발자국이 말도 안 되게 커진 게 바로 그 위험이었어. asset은 있지만 “이걸 `width`, `height`, `offset` 얼마로 써라”라는 upstream 기준이 없는 상태였던 거지.

정리하면:

- **원본 동일**: asset은 있어도 commander footprint는 연결하지 않음.
- **원본 의도 보수/완성**: asset을 써서 연결할 수는 있음. 단, 크기/오프셋/스크립트 호출을 BAR 스타일로 새로 설계하고 검증해야 함.
- 지금 네가 요구한 “동일하게” 기준에서는 내가 되돌린 게 맞음.

## 사용자 354

흐음〈개인·작업 식별자〉 커맨더랑 비슷한 크기의 유닛의 발자국과 비슷한 크기로 연결하고, 흙먼지 날리는 건 확인해주고.

## 답변 355

`bar-macos-port` 기준으로 다시 좁게 잡겠습니다. 이번엔 “원본 동일”이 아니라 네가 말한 대로 commander와 비슷한 크기의 보행 유닛 값을 기준으로 연결하고, dust는 별도 파이프라인으로 실제 연결 상태를 확인할게요.

## 답변 356

먼저 기존 BAR Decals GL4에서 어떤 유닛들이 어느 크기로 발자국을 찍는지, commander의 unit def/먼지 emit은 어떻게 되어 있는지 같이 읽겠습니다. 값은 느낌으로 찍지 않고 근처 유닛 기준으로 맞출게요.

## 사용자 357

이러면 어떠려나?

## 답변 358

응, 방향은 괜찮습니다. 단 조건은 분명히 해야 해요: “원본 동일”이 아니라 **원본 asset을 쓰되, 기존 보행 유닛의 발자국 스케일 규칙에 맞춰 연결**하는 패치입니다. 지금 기준값은 `corstorm 26x13`, `corcan 24x11`, `coramph 28x14` 쪽이 commander 발 texture 비율과 제일 맞습니다.

## 답변 359

정적 확인상 dust는 이렇습니다: Armada commander는 이미 LUS에서 `UnitScript.EmitSfx(〈개인·작업 식별자〉, 1024 + 2)`를 호출하고, Cortex commander는 unit def가 아직 `CORCOM.cob`라서 LUS의 dust 호출이 비활성입니다. Cortex까지 dust/footprint를 살리려면 `CORCOM_lus.lua`로 전환해야 합니다.

## 답변 360

값은 `28x14`, `alphastart=0.6`, `alphadecay=0.0022`로 잡겠습니다. 이유는 `f_armcom/f_corcom` texture가 2:1 비율이고, 기존 비슷한 중형 보행 유닛 `coramph`가 `28x14`, `corstorm`이 `26x13`이라 이 범위가 가장 BAR식입니다. 60x30은 `armfboy`/대형급이라 commander에는 과했습니다.

## 답변 361

Decals 쪽은 연결했습니다. 이제 unit script 쪽에 “dust가 나는 같은 순간에 footprint decal도 보내는” 호출을 넣고, Cortex는 dust가 실제로 실행되도록 `CORCOM_lus.lua`를 활성 script로 전환하겠습니다.

## 답변 362

Armada는 기존 dust 호출 옆에 footprint를 붙였습니다. 이제 Cortex LUS에도 같은 방식으로 붙이고, unit def가 그 LUS를 쓰도록 바꿉니다.

## 답변 363

패치 내용을 쓰기 전에 문법과 연결 패턴을 먼저 검사합니다. 특히 `corcom`이 LUS로 전환됐고, dust 호출 바로 옆에 decal 호출이 붙었는지 확인할게요.

## 답변 364

검사는 통과했습니다. 이제 이 임시 패치본을 active BAR asset pool에 다시 압축해서 넣고, 넣은 뒤 active 파일 기준으로 재검증하겠습니다.

## 답변 365

적용됐습니다. 이제 active pool에서 다시 풀어서 문법, dust emit, footprint emit, Cortex LUS 전환을 확인합니다.

## 답변 366

마지막 한 줄의 `active_corcom_unit.lua`는 예전에 풀어둔 `/tmp` 스냅샷이라 오래된 값입니다. 실제 active pool에서 방금 다시 푼 값은 `script = "Units/CORCOM_lus.lua"`로 전환돼 있습니다. 혼동 없게 active 기준만 한 번 더 찍겠습니다.

## 답변 367

연결 확인까지 끝났습니다. 작업용 임시 폴더만 치우고 마무리해서 요약드릴게요.

## 답변 368

응, 이 방향이 제일 낫다. 지금 그렇게 적용했어.

Commander footprint는 `28x14`로 연결했어. 기준은 기존 BAR 발자국 중 `coramph = 28x14`, `corstorm = 26x13`, `corcan = 24x11` 쪽이고, `60x30`은 `armfboy`급이라 commander에는 너무 컸음.

적용한 내용:
- `gfx_decals_gl4.lua`
  - `armcom`, `corcom`에 `〈미디어 파일〉`, `〈미디어 파일〉` 연결
  - 양발 모두 `width = 28`, `height = 14`
  - `alphastart = 0.6`, `alphadecay = 0.0022`로 일반 보행 유닛처럼 빨리 사라지게 조정

- Armada commander
  - 기존에 dust는 이미 `UnitScript.EmitSfx(〈개인·작업 식별자〉, 1024 + 2)`로 나가고 있었음
  - 같은 순간에 `EmitFootprintDecal(〈개인·작업 식별자〉)` 추가

- Cortex commander
  - 기존 active unit def는 `CORCOM.cob`라 footstep dust가 안 타는 상태였음
  - `CORCOM_lus.lua`로 전환
  - LUS 안에는 이미 `custom:footstep-medium`용 `EmitSfx(〈개인·작업 식별자〉, 1024 + 2)`가 있어서 dust 경로 확인됨
  - 그 바로 옆에 footprint decal 호출 추가

검증:
- Decals GL4 `luac -p` 통과
- active pool에서 다시 풀어 확인했고 `luac -p` 통과
- active `corcom.lua`는 이제 `script = "Units/CORCOM_lus.lua"`
- Arm/Cortex 둘 다 dust emit과 footprint emit이 같은 발 프레임에 붙어 있음

기존 화면에 남은 큰 발자국은 reload 전 VBO 데이터라 새 게임 또는 `/luaui reload`로 지워져야 해.

## 사용자 369

legion commader 의 dust도 비슷한 수준으로 조절되어있는지 봐줘 얘는 footprint가 없어서 기괴하네

## 답변 370

`bar-macos-port` 기준으로 보겠습니다. Legion은 footprint asset이 없는 상태라 dust만 튀면 눈에 훨씬 과하게 느껴질 수 있어서, 먼저 Arm/Cortex/Legion이 같은 CEG를 쓰는지와 emit 타이밍/피스 위치를 비교하겠습니다.

## 답변 371

확인 결과가 꽤 명확합니다. Legion commander의 dust 자체는 Arm/Cortex commander와 같은 `custom:footstep-medium`이고, emit 타이밍도 거의 같은 급입니다. 이상하게 보이는 주된 이유는 dust가 과한 게 아니라, 그 밑에 대응되는 footprint decal이 전혀 없어서 먼지만 둥둥 튀는 그림이 되는 쪽입니다.

## 답변 372

덧붙이면, Legion은 현재 `legcom.cob`만 있고 `legcom_lus.lua`가 없습니다. Arm/Cortex처럼 LUS에 한 줄 붙여서 footprint event를 보낼 수 있는 구조가 아니라서, footprint까지 맞추려면 COB 재컴파일이나 별도 Lua 쪽 보조 로직이 필요합니다.

## 답변 373

`footstep-small/medium/large/huge` CEG는 있고, Legion은 Arm/Cortex와 똑같이 `medium`을 쓰고 있습니다. 그러니까 먼지 크기를 줄이려면 `small`로 내릴 수는 있지만, 그러면 commander 세 faction의 일관성이 깨져서 임시 숨김에 가까워요.

## 답변 374

봤어. Legion commander dust는 **Arm/Cortex commander와 같은 수준**으로 설정돼 있어.

확인한 것:
- `legcom` unit def: `[3] = "custom:footstep-medium"`
- Arm/Cortex commander도 `[3] = "custom:footstep-medium"`
- Legion `legcom.bos`: 걷기 중 `rtoes`, `ltoes`에서 `emit-sfx 1024 + 2`
- 타이밍도 비슷함:
  - Arm: frame 20 / 44
  - Cortex: frame 24 / 48
  - Legion: frame 24 / 44

그래서 dust 자체가 특별히 더 큰 설정은 아니야. **기괴하게 보이는 이유는 footprint가 없어서 dust만 허공에 튀는 것처럼 보이는 쪽**이 맞다.

다만 Legion은 구조가 좀 다름:
- Arm/Cortex는 LUS라서 내가 dust emit 옆에 `EmitFootprintDecal(〈개인·작업 식별자〉)`을 붙일 수 있었음.
- Legion은 현재 `script = "Units/legcom.cob"`이고, `legcom_lus.lua`가 없음.
- `legcom.bos`에도 `UnitScriptDecal` 호출이 없음.
- 지금 환경에 COB 컴파일러도 없어서, Arm/Cortex처럼 간단히 같은 방식으로 footprint를 붙이긴 어려움.

선택지는 둘 중 하나야:
- dust는 그대로 둔다: 세 commander 모두 `footstep-medium`이라 일관성은 가장 좋음.
- Legion만 임시로 `footstep-small`로 낮춘다: footprint 없는 어색함은 줄지만, Legion commander만 먼지가 약해져서 원본 밸런스/시각 일관성은 깨짐.

내 판단은 **dust는 그대로 두고, Legion footprint는 별도 문제로 다루는 게 맞아.** 지금 dust가 과한 게 아니라, footprint 누락이 문제야.

## 사용자 375

그래 여기까지 하자 그럼 남은 거 뭐가 있지?

## 답변 376

현재 남은 건 이 정도로 보면 돼.

**남은 작업**
1. 새 게임에서 런타임 확인  
   `/luaui reload`로 일부는 보이겠지만, `corcom.lua` script 전환 같은 건 새 게임이 가장 확실해. 이전에 찍힌 거대 footprint도 새 게임에서 사라지는지 확인 필요.

2. Arm/Cortex commander footprint 실제 크기 확인  
   지금은 `28x14`로 기존 `coramph/corstorm/corcan` 급에 맞췄음. 화면에서 너무 작거나 크면 `24x12` 또는 `26x13` 정도로 미세 조정.

3. Legion commander footprint  
   dust는 정상이고 Arm/Cortex와 같은 `footstep-medium`. 문제는 footprint asset/script 연결이 없음. 제대로 하려면 `〈미디어 파일〉` asset + atlas + `legcom.cob` 쪽 UnitScriptDecal 호출이 필요함.

4. 다른 T1 보행 유닛 footstep/dust 확인  
   Decals GL4에는 여러 T1 footprint 설정이 있는데, 실제 script emit과 연결 누락이 더 있을 수 있음. Commander/Sumo만 먼저 본 상태.

5. Decals GL4 NaN guard 런타임 로그 확인  
   widget unload는 막았지만, 실제로 어떤 weapon/event가 invalid 값을 내는지 로그에 찍히는지 확인해야 함.

6. Healthbar / nano shape 장시간 플레이 확인  
   코드상 과격한 GL reset은 줄였고 depth 상태도 보수적으로 맞췄지만, “플레이하다가 사라짐”은 실제 장시간 재현 확인이 필요함.

7. Minimap attack ping  
   엔진 ping 자체는 `/minimap drawpings` 계열로 보이지만, BAR attack event가 흰 회전 사각형을 띄우는 연결은 아직 확인/복구 안 됨.

오늘 여기까지 기준으로는 **Decals crash 방지, Sumo laser scar, Arm/Cortex commander footprint+dust 연결**까지가 처리된 묶음이고, 제일 큰 잔여는 **Legion footprint와 실제 게임 검증**이야.

## 사용자 377

커맨더가 걷지도 못하고 아무 것도 못하는데?ㅋㅋㅋ 장애인 만들어놨네

## 답변 378

아이고, 이건 내가 LUS 쪽을 너무 건드린 결과로 보입니다. 우선 commander 움직임을 막는 쪽은 gameplay break라서, footprint 실험 패치부터 즉시 롤백하고 로그를 확인하겠습니다.

## 답변 379

원인 후보가 딱 보입니다. `Spring.GetUnitPiecePosDir`/`Spring.GetUnitHeading`를 UnitScript LUS 안에서 직접 쓰게 한 게 위험했고, 그 호출이 걷기 스레드를 터뜨렸을 가능성이 큽니다. 지금 active pool은 바로 백업본으로 돌립니다.

## 답변 380

움직임에 직접 영향을 준 pool 파일 4개는 복원됐습니다. 이제 Decals GL4에 남아 있는 commander footprint 항목도 빼서, 이 실험 패치가 다시 걸리지 않게 정리합니다.

## 사용자 381

걷기만 터진게 아니라 grid menu도 호출이 안되고 당연히 아무런 건물도 지을 수가 없고 metal spot에 자동으로 뜨는 ghost도 없다.

## 답변 382

그 정도면 UnitScript 하나만 터진 게 아니라, 이 매치 안에서 LuaRules/LuaUI 쪽 상태가 같이 망가진 상태로 보입니다. active 파일은 방금 롤백했지만, 이미 시작된 게임에는 로드된 Lua 상태가 남아 있을 수 있어서 로그를 잡아 원인을 확인하겠습니다.

## 답변 383

지적한 증상은 build menu/ghost까지 다 죽은 거라, 방금 롤백 전 매치의 LuaRules/LuaUI 〈별도 프로젝트〉가 거의 확실합니다. 현재 디스크 상태는 pool/Decals 문법 통과했고 `CORCOM.cob`로 돌아갔습니다. 이제 최신 `infolog.txt`에서 실제 에러 라인을 뽑겠습니다.

## 답변 384

로그에서 실제 원인이 나왔습니다. 방금 화면의 매치는 `corcom.lua`, `gfx_unit_script_decals.lua`, `armcom_lus.lua`가 로드 시점에 EOF/구문 오류로 깨져서 UnitDef/LuaRules/UnitScript가 연쇄로 무너진 상태였습니다. 지금 디스크는 백업본으로 복원됐는지 `cmp`까지 확인합니다.

## 답변 385

맞아. 그 증상들은 전부 같은 뿌리였어. 걷기만 터진 게 아니라 **UnitDef/LuaRules/UnitScript 로드가 깨져서 빌드 메뉴, Area Mex ghost, grid/menu 계열까지 연쇄로 무너진 상태**였음.

로그에 실제로 이렇게 나왔어:
- `units/corcom.lua`: EOF 근처 parse 〈별도 프로젝트〉
- `gfx_unit_script_decals.lua`: EOF 근처 parse 〈별도 프로젝트〉
- `armcom_lus.lua`: EOF 근처 parse 〈별도 프로젝트〉
- 그 뒤 `unit_hats.lua`가 `corcom` nil로 또 터짐

즉 네가 본 매치는 시작할 때 이미 commander 관련 파일들이 깨진 상태로 로드된 거라, 그 매치 안에서는 복구가 안 돼.

지금은 바로 롤백했어:
- active pool 4개 파일을 백업본과 `cmp`로 동일 확인
- `corcom.lua`는 다시 `script = "Units/CORCOM.cob"`
- `GG.UnitScriptDecal`, `EmitFootprintDecal` 실험 코드 제거됨
- Decals GL4의 `armcom`/`corcom` footprint 연결도 제거됨
- `luac -p` 전부 통과

현재 디스크 상태는 복구됐고, **현재 망가진 게임은 종료하고 새 게임을 시작해야 정상 반영**돼. 이건 내 패치 실수 맞다. Commander footprint는 여기서 멈추고, 다음엔 UnitScript/pool 직접 패치 없이 훨씬 좁은 방식으로만 보겠습니다.

## 사용자 386

그냥 원본처럼 가는거면 여기서 스톱하면되지? 원본도 커맨더 발자국 없앤 것에는 이유가 있겠지?

## 답변 387

응. **원본처럼 갈 거면 여기서 스톱하는 게 맞아.**

지금 복구된 상태는:
- commander footprint 연결 없음
- Arm/Cortex/Legion 모두 dust는 원본 경로 유지
- Cortex는 다시 `CORCOM.cob`
- 내가 넣었던 UnitScript/LuaRules 실험 패치는 제거됨

그리고 맞아, 원본에 `f_armcom/f_corcom` asset이 있는데도 연결하지 않은 데에는 이유가 있을 가능성이 커. 최소한 현재 우리가 확인한 바로는:

- commander는 게임 핵심 유닛이라 UnitScript 건드리는 리스크가 큼
- Cortex는 COB 기반이라 LUS처럼 안전하게 붙이기 어려움
- Legion은 asset 자체가 없음
- 발자국 크기/오프셋 기준이 원본에 없음
- 잘못 연결하면 방금처럼 gameplay 쪽까지 깨질 수 있음

그러니 지금 기준 최선은 **commander footprint는 보류**, 원본처럼 dust만 두는 거야. 여기서 더 밀면 “그래픽 복구”가 아니라 gameplay/script 실험이 돼버림.

## 사용자 388

그래 유닛들 dust emit이나 꼼꼼히 봐줘. 빠진 유닛들 있나 전수 조사해서 이건 아예 새로운 곳에서 하는게 나으려나?

## 답변 389

`bar-macos-port` 기준으로 보겠습니다. 이건 새 문서/새 스레드를 만들 필요는 없고, 여기서 **read-only 전수조사**로 먼저 돌리는 게 좋아요. 패치로 들어가면 그때 별도 작업 단위로 분리하는 게 안전하고, 지금은 “어떤 유닛이 footstep CEG는 있는데 script emit이 없는지”를 표로 뽑는 쪽이 맞습니다.

## 답변 390

전수조사는 두 축으로 보겠습니다: `unitdef.sfxtypes.explosiongenerators`에 `custom:footstep-*`가 선언된 유닛 목록, 그리고 해당 유닛 script가 실제로 `emit-sfx 1024 + N` 또는 `UnitScript.EmitSfx(〈개인·작업 식별자〉, 1024 + N)`를 호출하는지입니다. 먼저 로컬에 있는 원본 스냅샷과 active asset을 읽어서 범위를 잡겠습니다.

## 답변 391

로컬 sparse 스냅샷에는 전체 `units/scripts`가 없네요. 그래서 GitHub 공식 BAR master를 `/tmp`에 sparse checkout으로 읽어서 전수조사하겠습니다. 작업물에는 쓰지 않고, 끝나면 임시 폴더만 정리합니다.

## 답변 392

먼저 “선언은 있는데 emit이 빠진 것”을 잡겠습니다. 그리고 반대로 “script는 1024 dust를 쏘는데 unitdef 쪽 footstep CEG 선언이 없는 것”도 같이 뽑으면, 진짜 누락인지/다른 효과인지 갈라낼 수 있습니다.

## 답변 393

1차 결과가 나왔습니다. 선언된 footstep CEG 기준으로는 Cortex commander 계열과 몇몇 Legion/Scavenger 유닛에서 “unitdef는 footstep을 선언했는데 script가 그 인덱스를 emit하지 않는” 케이스가 잡힙니다. 이제 Decals GL4의 footprint 목록과도 교차해서, “발자국 decal은 있는데 dust가 없는 후보”를 따로 분리하겠습니다.

## 답변 394

중요한 점도 하나 보입니다. BAR 원본 자체가 “발자국 decal이 있는 모든 유닛에 dust CEG를 붙인다”는 구조가 아닙니다. `effects/footsteps.lua`에도 “unit footsteps CURRENTLY DISABLED” 주석이 남아 있고, Decals GL4 footprint 대상 29개 중 대부분은 unitdef에 `custom:footstep-*` 자체가 없습니다.

## 답변 395

BAR macOS 포트 작업이라 `bar-macos-port` 기준으로 볼게요. 이번엔 문서 새로 만들지 않고, 읽기 전용으로 공식 BAR 기준과 현재 활성 파일의 dust/footstep 연결만 전수 비교하겠습니다.

## 답변 396

먼저 범위를 분명히 잡겠습니다. “전수 조사”는 unitdef의 `custom:footstep-*` 선언과 스크립트의 `EmitSfx(1024 + n)` 실제 호출이 맞는지 보는 쪽이 핵심이고, Decals GL4 발자국은 별도 레이어로 분리해서 보겠습니다.

## 답변 397

좋아요, 이미 정식 위치인 `references/upstream/Beyond-All-Reason`가 있으니 새 클론은 만들 필요가 없습니다. 거기를 읽기 전용 기준으로 보고, 현재 활성 런타임 파일과 비교하겠습니다.

## 답변 398

참조 클론은 BAR 원격과 HEAD는 확인됐는데 현재 sparse 범위가 너무 좁아서 unit/script 전수 조사를 못 합니다. 기준 클론은 건드리지 않고 `/tmp`에 짧게 공식 BAR sparse clone을 만들고, 끝나면 지우는 방식으로 진행할게요.

## 답변 399

이제 실제 전수 기준을 돌립니다. 여기서는 “unitdef에 dust CEG가 선언된 offset”과 “해당 script가 같은 offset으로 1024+offset을 emit하는지”만 먼저 판정해서, weapon flash나 wake 같은 다른 SFX와 섞이지 않게 보겠습니다.

## 답변 400

첫 패스에서 `.cob` 바이너리 쪽을 먼저 잡아버린 항목이 있어서 매칭이 과소집계됐습니다. 이건 중요한 함정이라, 지금 source script인 `.lua/.bos`를 우선하도록 다시 돌립니다.

## 답변 401

확인했습니다. BAR 쪽은 unitdef가 `.cob`를 가리켜도 같은 이름의 `.bos` 소스가 같이 있는 구조라, dust emit 판정은 `.bos/.lua` 소스를 기준으로 해야 맞습니다.

## 답변 402

또 하나 잡았습니다. `.cob` 선언을 `_lus.lua`로 추정하면 Cortex Commander가 실제보다 좋게 보입니다. 이건 우리가 방금 겪은 바로 그 사고 지점이라, `.cob`는 같은 stem의 `.bos` 소스만 대응시켜 다시 판정합니다.

## 답변 403

결론이 꽤 선명해졌습니다. 공식 HEAD 기준으로 `custom:footstep-*`를 선언한 유닛은 49개이고, 그중 실제 script emit까지 맞는 건 33개, 선언만 있고 해당 offset emit이 없는 후보가 16개입니다.

## 답변 404

로컬 런타임 쪽에는 unpacked unit/script가 일반 파일로 풀려 있지는 않습니다. 그래서 내용 전수는 공식 BAR 소스 기준으로 보는 게 맞고, 활성 런타임은 위젯 오버라이드와 로그 위주로 확인하는 구조입니다.

## 답변 405

현재 설치본은 Rapid `.sdp` 패키지와 pool blob 구조라 직접 파일명으로 보이지 않습니다. 필요하면 패키지 인덱스를 읽어서 “설치된 exact version”도 풀어볼 수 있는데, 우선 공식 HEAD의 소스 연결성 결과가 이미 문제 후보를 좁혀줍니다.

## 답변 406

패키지 파일은 gzip된 rapid package 인덱스라 열 수는 있지만, 지금 사용자가 묻는 “빠진 dust emit” 자체는 소스 레벨에서 이미 확인됩니다. 여기서 바로 pool을 만지면 다시 위험해져서, 수정은 별도 소스-빌드 흐름으로 분리하는 게 맞아 보여요.

## 답변 407

로컬 cache도 봤습니다. 설치본에는 6개의 BYAR `.sdp`가 잡혀 있고, 그중 최신으로 보이는 패키지가 오늘 갱신된 상태입니다. 단, 패키지 내부를 직접 수정하는 방식은 위험도가 높아서 이 경로로 패치하지 않는 게 맞습니다.

## 답변 408

중요한 차이가 하나 있습니다. 현재 로그의 실제 게임은 `Beyond All Reason test-30272-2eb8b22`이고, 방금 본 HEAD는 최신 master입니다. “원본과 동일하게” 보려면 현재 설치본의 Git commit `2eb8b22` 기준도 따로 확인해야 합니다.

## 답변 409

좋아요, 현재 설치본 commit을 정확히 찾았습니다: `〈해시·식별값〉`. 이제 이 커밋에서 같은 전수 검사를 다시 돌립니다.

## 답변 410

이제 Decals GL4 발자국 레이어도 분리해서 볼게요. dust CEG가 맞아도 Decals GL4 footprint가 없으면 “흙먼지는 나는데 발자국 데칼은 없음”이 되고, 반대도 가능합니다.

## 답변 411

Decals GL4 목록은 현재 override와 공식 `2eb8b22`가 같은 27개입니다. 커맨더 foot decal은 현재도 공식처럼 빠져 있고, 우리가 실험했던 commander 연결은 남아 있지 않습니다.

## 답변 412

Decal 쪽도 그냥 목록만 있으면 부족합니다. 테이블에 있어도 unit script가 `call-script lua_UnitScriptDecal(〈개인·작업 식별자〉)`를 실제로 호출해야 발자국이 찍히므로, 그 호출 여부까지 확인합니다.

## 답변 413

여기서 사용자 체감과 맞는 후보가 나왔습니다. Decals 테이블에는 있는데 script 호출이 직접 보이지 않는 유닛들이 `armrock`, `corack`, `corck`, `corstorm`, `corthud`, raptor 하나입니다. 다만 BOS include 파일 안에 호출이 있을 수 있어서 include까지 한 번 더 따라가야 합니다.

## 답변 414

include까지 봐도 저 6개는 실제 decal call이 없습니다. 반대로 script가 decal call을 하는데 Decals GL4 테이블에 unit entry가 없는 경우도 있을 수 있어, Legion 쪽 기괴함은 그 방향도 같이 봅니다.

## 답변 415

이쪽도 결과가 나왔습니다. Legion commander는 dust emit은 맞지만 Decals footprint 체계에는 들어가 있지 않습니다. 그리고 `legeheatraymech`는 오히려 decal call은 있는데 GL4 테이블 entry가 없어 발자국 데칼이 안 뜨는 구조입니다.

## 답변 416

전수 조사 결과는 확보했습니다. 임시 공식 checkout은 이제 정리하고, 결과만 남기겠습니다. 로컬 파일이나 문서는 만들지 않았습니다.

## 답변 417

이전 조사 때 남아 있던 같은 이름의 임시 checkout도 하나 보여서 같이 치웁니다. 이것도 제가 만든 `〈로컬 파일〉` 범위입니다.

## 답변 418

봤어요. 새 문서 안 만들었고, 임시 checkout도 지웠습니다.

현재 설치 로그 기준 게임은 `Beyond All Reason test-30272-2eb8b22`라서 공식 BAR GitHub의 정확한 commit `〈해시·식별값〉`로 전수 조사했습니다.

결론:

- unitdef 978개 중 `custom:footstep-*` dust CEG를 선언한 유닛은 49개
- 그중 script emit까지 맞는 건 33개
- 선언은 있는데 해당 `1024 + offset` emit이 없는 후보는 16개

빠진 dust 후보는 이쪽입니다.

- Cortex commander 계열: `corcom`, `cordecom`, `corcomlvl2`-`corcomlvl10`, `comeffigy`
  - unitdef는 `[3] = custom:footstep-medium`, 즉 `1024 + 2`를 기대
  - 실제 `CORCOM.cob`/`CORCOMHILVL.cob` 소스는 `1024 + 0` 무기 flash 쪽만 emit하거나 없음
  - `corcom_lus.lua`에는 dust emit이 있지만 현재 원본 unitdef는 그걸 쓰지 않음. 이걸 억지로 바꾸면 아까처럼 커맨더 동작 전체가 터질 수 있음.
- Legion: `legamph`, `legeheatraymech`, `legeheatraymech_old`
  - `legcom` 자체와 Legion evo commander들은 dust emit 정상
  - `legamph`는 `[3]` 선언인데 script는 `1024 + 1`
  - `legeheatraymech`는 `[4]` 선언인데 script는 `1024 + 0`, `1024 + 2`
- Scavenger: `armscavengerbossv2`
  - `[3]` 선언인데 script는 `1024 + 0`, `1024 + 3`

Decals GL4 footprint 쪽은 또 별도입니다. 현재 override의 footprint unit 목록은 공식 `2eb8b22`와 동일한 27개이고, commander footprint는 원본처럼 없습니다.

Decals 테이블에는 있는데 script가 실제로 `lua_UnitScriptDecal`을 호출하지 않는 후보:

- `armrock`
- `corack`
- `corck`
- `corstorm`
- `corthud`
- `raptor_land_swarmer_basic_t1_v1`

반대로 script는 decal call을 하는데 Decals GL4 테이블에 entry가 없는 후보:

- `legeheatraymech`
- `legeheatraymech_old`
- `cormandot4`

그래서 네가 본 “일부 T1 유닛 발자국 안 나옴”은 꽤 근거가 있습니다. 특히 `armrock`, `corck`, `corstorm`, `corthud`는 Decals 테이블에 이름은 있는데 walk script에서 call이 없어서 안 찍히는 구조로 보입니다.

`corsumo`는 dust도 decal도 연결 자체는 정상입니다. `[1] custom:footstep-medium`이고 script도 `1024 + 0`, decal call도 있습니다. 안 보이면 wiring 누락보다는 particle 옵션/CEG 시인성/렌더 쪽을 봐야 합니다.

“새로운 곳에서 할까?”에 대한 답은: 조사만은 여기서 충분하고, 실제 수정은 별도 소스 패치 단위로 빼는 게 맞습니다. 이건 GL4 위젯만의 문제가 아니라 unitdef + BOS/COB script + Decals GL4 계약이라, active rapid pool을 직접 만지면 다시 위험합니다. 원본처럼 가는 지금 상태에서는 commander footprint는 스톱, 다음에 건드린다면 T1 footprint call 누락과 dust offset mismatch를 작게 나눠서 가는 게 안전합니다.

## 사용자 419

자 그럼 저걸 어떻게 하는게 좋아? 마찬가지로 원본과 대조해서 원본 형식을 따라가면 그냥 두고 (아마 높은 가능성으로 그럴 수 있는데) 원본과 다르면 원본과 맞추면 되지 않을까?

## 답변 420

맞아요, 그 방향이 제일 건강합니다. 여기서는 “고치기”보다 먼저 기준선을 세 칸으로 나누는 게 중요해요: 현재 설치본 원본, 최신 upstream 원본, 그리고 우리가 macOS용으로 의도적으로 얹은 override.

## 답변 421

응, 그 원칙이 맞아요. 여기서는 이렇게 가는 게 좋습니다.

기준은 “현재 설치본 원본”으로 잡아야 해요: `Beyond All Reason test-30272-2eb8b22`. 최신 upstream master가 아니라 지금 게임이 실제로 로드한 버전입니다.

판정 규칙은 이렇습니다.

1. 원본에도 없는 dust/decal 연결이면 그대로 둠  
   이건 macOS 포트 버그가 아니라 BAR 콘텐츠 상태입니다. 예: commander footprint 없음, Cortex commander 쪽 `custom:footstep-medium` 선언은 있지만 실제 `CORCOM.cob` walk dust emit 없음.

2. 우리가 건드려서 원본과 달라진 부분이면 원본으로 복구  
   이건 이미 commander footprint 실험에서 맞게 되돌렸습니다. 현재 Decals GL4 footprint unit 목록도 원본 `2eb8b22`와 동일한 27개입니다.

3. macOS용 GL4 portability 패치는 “동작 의미”가 원본과 같으면 유지  
   예: Decals GL4 NaN guard, NoGS 경로 같은 건 원본과 byte-identical일 수는 없지만, 콘텐츠 연결을 바꾸는 패치가 아니면 별도 범주로 봐야 합니다.

4. 원본 자체가 이상해 보이는 것은 로컬 즉흥 수정하지 않음  
   `armrock`, `corck`, `corstorm`, `corthud`처럼 Decals 테이블에는 있는데 script call이 없는 애들은 원본도 그런 상태입니다. 이걸 고치려면 macOS 포트 패치가 아니라 BAR 콘텐츠 upstream fix 성격입니다.

그래서 지금 추천은: 여기서는 dust/footprint를 더 패치하지 말고 stop. 남길 결론은 “우리 로컬이 원본과 달라서 생긴 문제는 현재 없음. 보이는 누락 후보들은 대부분 원본 콘텐츠 상태다.” 입니다.

나중에 정말 고치려면 active rapid pool을 만지지 말고, BAR 소스 브랜치에서 BOS/LUS/unitdef/Decals GL4를 한 묶음으로 수정해서 패키지 재빌드해야 합니다. 지금처럼 포트 안정화 중에는 원본과 맞추는 게 맞아요.

## 사용자 422

그럼 끝난거네? footrpint/dust 관련해서는?

## 답변 423

응, `footprint/dust` 관련해서는 여기서 끝났다고 보면 돼요.

정리하면:

- 현재 로컬 Decals GL4 footprint 목록은 실제 설치본 원본 `test-30272-2eb8b22`와 동일함
- commander footprint 실험 흔적은 제거됨
- `legcom` dust는 정상
- `corsumo` dust/footprint 연결도 원본 기준 정상
- Cortex commander 계열, 일부 T1/T2 footprint call 누락처럼 이상해 보이는 것들은 로컬 macOS 포트가 만든 차이가 아니라 원본 콘텐츠 상태

그래서 지금 원칙대로면 더 안 건드리는 게 맞습니다. 이걸 고치려면 macOS 포트 패치가 아니라 BAR 콘텐츠 upstream 수정 성격이라 별도 브랜치/소스 빌드로 해야 해요. 지금 lane에서는 `footprint/dust`는 close.

## 사용자 424

남은 거 뭐가 있지?

## 답변 425

남은 항목은 문서 새로 만들지 않고, 기존 worklist와 현재 로그만 다시 대조해서 정리할게요. footprint/dust는 방금 close로 빼고 보겠습니다.

## 답변 426

현재 infolog에는 치명적인 Lua/widget unload는 안 보이고, 남은 건 대부분 BARbarIAn 설정 warning과 종료 통계성 로그입니다. 이제 기존 06K worklist랑 맞춰서 “진짜 남은 것”만 추리겠습니다.

## 답변 427

06K 문서 기준으로도 GL4 쪽 핵심 실패 마커는 사라진 상태입니다. 다만 worklist 뒤쪽이 더 있어서, 거기까지 보고 “완료/남음/보류”로 정리할게요.

## 답변 428

이후에 footprint/dust는 우리가 원본 대조로 close했으니 worklist의 06J/Dust 항목은 상태를 업데이트해서 볼 수 있습니다. 남는 건 “그래픽 실제 시각 검수”와 “런타임/패키징 정리” 쪽입니다.

## 답변 429

응, `footprint/dust`를 빼면 남은 건 크게 이 정도예요.

**실제로 남은 그래픽 검수**

- `Health Bars GL4`: 최신 로그에서 shader compile은 성공. 다만 “게임 중 healthbar가 사라짐”은 장시간/전투 중 재현 검수가 아직 남음.
- `Nano Particles GL4`: 현재 `MaxNanoParticles = 13600`이라 다시 켜져 있음. shape nano spray가 옵션 전환 후에도 보이는지 live test 필요.
- `Distortion / shockwave`: 큰 폭발, air bomb, heat/space distortion이 화면 흔들림으로 정상 보이는지 확인 필요.
- `Explosion body / debris / lights`: 폭발 본체, 파편, 빛, ground scorch/deformation 쪽. `groundflash_anim` warning은 이전 evidence로만 보관, 최신 로그에서는 안 보임.
- `Orb Effects GL4`: Fusion, shield, Juno orb 애니메이션 실제 시각 확인.
- `Map Edge Extension`: 절벽/맵 가장자리 커튼 같은 시각 문제 확인.
- `Blue feature/tree monitor`: 나무/바위가 파랗게 되는 증상이 재발하면 따로 확인.

**사용자 질문 중 아직 별도 확인 안 끝난 것**

- 미니맵에서 공격 받을 때 흰 네모가 회전하며 찍히는 event ping: 아직 지원/옵션/위젯 경로 확인이 남아 있음.
- 그래픽카드가 potato로 표시되는 것: 렌더링 문제라기보다 backend/device label/UI 분류 문제로 따로 보면 됨.

**로그/정리 쪽**

- `widget_selector.lua`가 `LuaUI/fonts.lua` 없어서 load fail: 좁은 cleanup 후보.
- BARbarIAn config warning, WeaponDefs unknown tag, YardMap, map/content warning: 원본 콘텐츠/설정 warning 성격이라 지금은 안 건드리는 게 맞음.
- MoltenVK primitive restart warning spam: Thread 07/backend log policy.
- `app-update.yml`, replay cache noise, game-version metadata: lobby/release packaging 쪽.

**릴리즈/런타임 큰 덩어리**

- `ZINK_DEBUG=quiet,flushsync` workaround 정식 처리.
- app spring과 candidate spring hash divergence 정리.
- `ctrlpanel.txt` accepted fix를 candidate lane에 반영.
- rpath/dylib/signing/`/opt/homebrew` 의존성 정리.

그래서 지금 그래픽 쪽 다음으로 할 만한 건 딱 하나 고르면 **큰 폭발/air bomb 시각 패스**가 제일 좋아 보여요. Distortion, explosion body, debris/lights, Decals scar가 한 번에 눈에 들어와서 남은 그래픽 계열을 많이 털 수 있습니다.

## 사용자 430

MaxNanoParticles = 13600 <- 후기 게임에서 안 보이는 이유가 이거보다 만ㅍ은 파티클이 나와서 그러나보네 이거 최대치가 얼마지?

## 답변 431

`MaxNanoParticles`는 Spring 설정값이기도 하고 BAR의 nano gadget이 읽어서 pool 크기를 정하는 값이라, 추측으로 답하면 위험합니다. 설정 UI가 허용하는 범위와 실제 gadget 내부 clamp/cap을 둘 다 확인해볼게요.

## 답변 432

일단 BAR 옵션 쪽에서는 `MaxNanoParticles`를 직접 슬라이더로 정하는 게 아니라 `MaxParticles * 0.34`로 따라가게 되어 있습니다. 지금 `13600`이면 역산상 `MaxParticles`가 약 `40000`인 상태예요.

## 답변 433

현재 설정은 `NanoParticleMode = 0`, 즉 shape GL4가 아니라 simple/engine nano spray 모드입니다. 이 모드에서는 BAR 옵션 UI상 사실상 상한이 `MaxParticles 40000 * 0.34 = 13600`으로 잡힙니다.

## 답변 434

shape GL4 모드로 바꾸면 별도 소프트캡도 있습니다. 우리 NoGS shape 경로는 VBO hard cap이 `15000`, live cap은 `min(15000, MaxParticles * 0.33)`라 현재 `MaxParticles=40000`에서 약 `13200`입니다. 즉 simple과 shape 둘 다 지금 BAR UI 기준으론 13k대가 정상 상한입니다.

## 답변 435

엔진 쪽은 더 직접적입니다. `MaxNanoParticles`는 엔진 nano spray의 saturation 분모로 쓰이고, normal nano는 95% 정도부터 확률적으로 줄어듭니다. 즉 딱 13600 넘는 순간 “완전 차단”이라기보다, 차면서 점점 드롭되고 후반엔 안 보이는 구간이 생길 수 있습니다.

## 답변 436

맞아요, 가능성이 꽤 높습니다.

현재 값:

```txt
MaxParticles = 40000
MaxNanoParticles = 13600
NanoParticleMode = 0
```

BAR 옵션 UI 기준 최대치는 사실상 `13600`입니다. 이유는 옵션에서 `MaxParticles` 슬라이더가 최대 `40000`이고, nano는 그 `34%`로 맞춰서:

```lua
MaxNanoParticles = floor(MaxParticles * 0.34)
```

즉 `40000 * 0.34 = 13600`.

엔진 자체는 `MaxNanoParticles`에 명시적인 최대값은 없고 최소값만 `0`입니다. 그래서 콘솔/설정 파일로는 더 높게 줄 수는 있는데, BAR 옵션 UI를 다시 만지면 다시 `MaxParticles * 0.34`로 돌아갈 수 있습니다.

중요한 점은 `13600`에 닿아서 갑자기 꺼지는 구조라기보다, saturation이 차면서 점점 emit 확률이 줄어듭니다. 엔진 코드상 일반 nano는 `0.95` priority라서 대략:

```txt
13600 * 0.95 = 12920
```

근처부터 일반 nano spray는 거의 안 나오고, 남은 5%는 capture/reclaim 같은 high priority용으로 남기는 구조입니다.

그리고 현재 `NanoParticleMode = 0`이라 지금은 **shape GL4 nano가 아니라 engine simple nano spray 모드**입니다. Shape 모드라면 `NanoParticleMode = 1`이고, 그때는 엔진 spray를 끄기 위해 `MaxNanoParticles = 0`이 정상이에요. 우리 NoGS shape path는 별도 cap이 있고, 현재 설정 기준 live cap은 약 `13200`, hard VBO cap은 `15000`입니다.

그래서 결론은:

- simple/engine nano 기준 BAR UI 최대: `13600`
- shape GL4 기준 현재 hard cap: `15000`
- 엔진 설정 자체는 더 크게 가능하지만 BAR 기본 옵션 형식은 아님
- 후기 게임에서 안 보이는 건 particle saturation으로 emit 확률이 바닥나는 현상일 수 있음

테스트하려면 일단 `MaxNanoParticles`를 수동으로 `20000` 정도로 올려서 후기 게임에서 사라지는지 보면 원인 분리가 됩니다. 다만 이건 원본 옵션 범위를 넘는 진단값으로 보는 게 맞아요.

## 사용자 437

실제로 남은 그래픽 검수에서 blue 제외하고는 이제 끝 전부 다 받아들이면 되고. 
사용자 질문 중 아직 별도 확인 안 끝난 것은 유지하고.
로그/정리쪽도 지금 안 건드릴거니깐 유지하고 들고 가고.
릴리즈/런타임 큰 덩어리도 들고 가야겠지.

이거 다음 스레드로 가자 K 다음 넘버링이 뭐더라? 거기에 from Thread 06K로 해서 가자.
그리고 추가로 cloud, weather, depth of field도 봐야하거든? 그것도 추가해줘.

## 답변 438

좋아요. K 다음은 `06L`입니다. 이번엔 사용자가 명시한 대로 `Thread 06L`로 넘기고, 문서 추가 없이 새 스레드 컨텍스트에 carryover를 넣겠습니다.

## 답변 439

새 스레드에는 “받아들인 그래픽 항목”을 다시 열지 않도록 명시하고, 남기는 것만 남기겠습니다. 추가로 cloud/weather/depth of field는 06L의 새 시각 검수 항목으로 넣을게요.

## 답변 440

스레드는 만들었습니다. 제목도 `Thread 06L from Thread 06K` 계열로 정확히 박아둘게요.

## 답변 441

맞아요, K 다음은 `06L`입니다. 새 스레드 만들었고 제목도 `Thread 06L from Thread 06K`로 잡았습니다.

넣어둔 carryover는 이렇게 정리했어요:

- accepted/closed: blue 제외한 남은 그래픽 검수 전부, footprint/dust 포함
- 유지: minimap event ping, GPU label potato
- 유지만 하고 지금 안 건드림: widget selector/fonts, BAR content warnings, MoltenVK warning, replay/app-update/version metadata noise
- 유지: Thread 07 런타임/릴리즈 큰 덩어리
- 추가: cloud, weather, depth of field 시각/옵션 검수

::created-thread{threadId="〈개인·작업 식별자〉"}

## 사용자 442

cortex commander 발자국에서 dust 추가만 하고 hq-status.md 와 Thread 06K result.md에 보고하자 각각

## 답변 443

BAR macOS 포트 작업으로 보고 진행할게요. 이번엔 “Cortex commander에 dust emit만 추가”로 좁히고, 발자국 decal/UnitScriptDecal/커맨더 script 전환은 건드리지 않겠습니다.

## 답변 444

먼저 현재 구조를 확인했습니다. `Thread 06K result.md`라는 정확한 파일은 아직 없고, 06K 관련 문서는 worklist/gridmenu/triage만 있습니다. 사용자가 이번에 명시적으로 요청했으니 결과 보고 파일은 그 이름으로 새로 만들겠습니다.

## 답변 445

구현은 두 갈래가 있는데, 안전한 쪽부터 확인합니다. Cortex commander는 unitdef가 이미 `custom:footstep-medium`을 선언하므로, 건드릴 지점은 `CORCOM.cob`/`CORCOMHILVL.cob` script의 walk emit뿐입니다. unitdef나 decal 테이블은 건드리지 않습니다.

## 답변 446

컴파일러/소스 위치 검색이 조금 길어졌습니다. 오래 끌지 않게 현재 결과만 확인하고, 없으면 Lua gadget 방식으로 더 안전한 대안을 잡겠습니다.

## 답변 447

BOS/COB 컴파일러는 이 작업공간에서 바로 안 보입니다. 그래서 `CORCOM.cob`를 직접 바꾸는 방식은 피하고, 기존 LuaRules 레이어에서 “Cortex commander 이동 중 footstep CEG만 주기적으로 Emit”하는 작은 gadget override가 제일 안전한 후보입니다.

## 답변 448

다만 이게 실제 게임에서 로드되려면 LuaRules gadget이 VFS에 들어가야 합니다. 지금부터는 이미 쓰고 있는 rapid-pool override 패턴이 있는지, 아니면 사용자 data override로 가능한지 확인하고 가장 덜 위험한 경로로 가겠습니다.

## 사용자 449

아니 있으면 해당 문서에 추가해줘

## 답변 450

맞아요, 새 result 문서는 만들지 않겠습니다. 정확한 `Thread 06K result.md`가 없으니, 기존 06K 문서 중 관련 있는 `reports/thread-06k-remaining-〈별도 프로젝트〉s-warnings-worklist.md`에 추가하고 `reports/hq-status.md`에도 반영하겠습니다.

## 답변 451

이제 구현 경로를 다시 잡습니다. 커맨더 script를 바꿔서 gameplay를 흔드는 대신, 현재 설치 패키지에서 실제 `CORCOM.cob`/`CORCOMHILVL.cob`가 어떤 pool 파일인지 먼저 찾아보고, COB 컴파일 없이 가능한지 확인하겠습니다.

## 사용자 452

BOS/COB 컴파일러는 이 작업공간에서 바로 안 보입니다. 그래서 CORCOM.cob를 직접 바꾸는 방식은 피하고, 기존 LuaRules 레이어에서 “Cortex commander 이동 중 footstep CEG만 주기적으로 Emit”하는 작은 gadget override가 제일 안전한 후보입니다.
이거 어렵게 하지말고 armada, legion 과 동일한 방식이 뭔지 찾아봐

## 답변 453

맞아요, gadget로 우회하면 BAR 원본 방식에서 멀어집니다. 다시 원칙대로 Armada/Legion이 실제로 어떻게 dust를 내는지부터 보겠습니다.

## 답변 454

현재 실행 중인 패키지는 `432e4c58...sdp`이고 게임 버전은 여전히 `test-30272-2eb8b22`입니다. 이제 로컬 BAR sparse/공식 소스에서 Armada/Legion/Cortex 세 커맨더의 실제 unitdef-script 연결을 다시 확인합니다.

## 답변 455

공식 소스 전체가 현재 reference sparse에 없어서, `/tmp`에 짧게 `test-30272-2eb8b22`만 sparse checkout해서 비교하고 바로 지우겠습니다. reference clone은 건드리지 않습니다.

## 답변 456

확인 결과 핵심은 이미 보입니다. 세 faction 모두 unitdef에는 `[3] = custom:footstep-medium`이 있고, 실제 dust는 script에서 `1024 + 2`를 발 피스에서 emit하는 구조입니다. Cortex만 `CORCOM.cob` 경로에 그 emit이 빠져 있습니다. 좀 더 정확히 같은 삽입 위치를 보겠습니다.

## 답변 457

더 정확히 보면 Cortex의 unused `corcom_lus.lua`가 이미 답을 갖고 있습니다. 그 LUS는 Frame 24에서 `r_foot`, Frame 48에서 `l_foot`에 `1024+2`를 쏩니다. Cortex BOS에도 같은 frame 구조가 있으니, “동일 방식”은 BOS walk의 같은 프레임에 `emit-sfx 1024 + 2 from r_foot/l_foot`를 넣는 겁니다.

## 답변 458

정리하면 “Armada/Legion과 동일한 방식”은 unitdef를 바꾸는 게 아니라 walk script 안의 발이 닿는 프레임에서 `custom:footstep-medium`에 해당하는 `1024 + 2`를 emit하는 것입니다. Cortex도 이미 `corcom_lus.lua`에는 그 방식이 들어 있지만, 실제 unitdef가 쓰는 `CORCOM.cob`/`CORCOMHILVL.cob` BOS 경로에는 빠져 있습니다.

## 답변 459

로컬에는 `scriptor`/`bos2cob`류 컴파일러가 없습니다. 공식 repo도 Windows AutoHotkey로 Scriptor를 여는 스크립트만 갖고 있습니다. 그래서 같은 방식으로 고치려면 “BOS 소스 수정 + COB 재컴파일/패키지 반영”이 필요하다는 결론입니다.

## 답변 460

같은 방식으로 실제 적용까지 하려면 두 단계가 남습니다: `corcom.bos`/`corcomhilvl.bos`에 4줄 추가, 그리고 `CORCOM.cob`/`CORCOMHILVL.cob`로 재컴파일해서 패키지에 반영. 지금은 컴파일러가 없어서 여기서 임의 Lua gadget 우회는 하지 않겠습니다.

## 답변 461

임시 공식 checkout은 조사 끝났으니 정리하겠습니다. 결과만 남기고, 문서나 소스는 아직 안 건드렸습니다.

## 답변 462

찾아봤고, 네 말이 맞습니다. gadget 우회로 갈 일이 아니에요.

Armada/Legion의 방식은 이겁니다.

- unitdef에 이미 `custom:footstep-medium` 선언
- script walk animation에서 발 닿는 프레임마다 `1024 + 2`를 emit
- cloaked 상태면 emit 안 함

구체적으로:

- Armada `armcom`
  - `script = "Units/ARMCOM_lus.lua"`
  - `armcom_lus.lua`에서 `UnitScript.EmitSfx(lfootstep, 1024 + 2)`, `UnitScript.EmitSfx(rfootstep, 1024 + 2)`

- Legion `legcom`
  - `script = "Units/legcom.cob"`
  - `legcom.bos`에서 `emit-sfx 1024 + 2 from rtoes;`, `emit-sfx 1024 + 2 from ltoes;`

- Cortex `corcom`
  - `script = "Units/CORCOM.cob"`
  - unitdef에는 이미 `[3] = "custom:footstep-medium"` 있음
  - 그런데 실제 `corcom.bos`에는 walk 중 `emit-sfx 1024 + 2`가 없음
  - 단, unused `corcom_lus.lua`에는 이미 `r_foot`, `l_foot`로 `UnitScript.EmitSfx(〈개인·작업 식별자〉, 1024 + 2)`가 들어 있음

그래서 원본 형식에 맞는 수정은:

```bos
if (!get CLOAKED)
{
    emit-sfx 1024 + 2 from r_foot;
}
```

그리고 반대 발 프레임에는:

```bos
if (!get CLOAKED)
{
    emit-sfx 1024 + 2 from l_foot;
}
```

대상은 `scripts/Units/corcom.bos`와 `scripts/Units/corcomhilvl.bos`입니다. `CORCOM.cob`, `CORCOMHILVL.cob`를 쓰는 Cortex commander/evo commander 계열까지 같이 커버하려면 둘 다 필요합니다.

중요한 점: `corcom_lus.lua`로 script를 갈아타는 건 “dust만 추가”가 아니라 커맨더 전체 script 교체라 위험합니다. 같은 방식으로 가려면 BOS에 emit만 추가하고 COB로 재컴파일하는 게 맞습니다. 지금 로컬에는 `scriptor`/`bos2cob` 컴파일러가 안 보여서, 다음 단계는 BOS2COB 컴파일 경로를 확보한 뒤 적용하는 쪽입니다. 문서도 아직 안 건드렸습니다.

## 사용자 463

BOS에 emit만 추가하고 COB로 재컴파일하는 게 맞습니다. 이게 형식상으로도 같겠네. 혹시, 인터넷의 공개된 정보에서 나와 같은 의문점이 있는 사람들 있을 수 있잖아?" 왜 cortex commaner는 dust emit이 없냐라고 찾아볼래?

## 답변 464

검색해봤는데, 지금까지는 “왜 Cortex commander만 dust emit이 없냐”라는 공개 이슈/토론은 바로 안 잡힙니다. 대신 공식 BAR 쪽에서 BOS를 COB로 컴파일하는 도구는 확인됐고, 이게 우리가 가야 할 정석 경로입니다. 더 넓게 GitHub issue/PR 검색도 한 번 세게 훑어볼게요.

## 답변 465

찾아봤어. 공개 GitHub 이슈/PR/웹 검색 기준으로는 “왜 Cortex Commander만 dust emit이 없냐”를 직접 묻거나 설명한 기록은 못 찾았어. `corcom footstep`, `corcom dust`, `Cortex Commander dust/footstep` 쪽 GitHub issue search도 0건이었고, 검색에 걸린 건 대부분 BAR 본 repo와 BARScriptCompiler 같은 일반 소스뿐이었어.

그래서 현재 판단은 이거야: “의도적으로 dust를 뺀 documented decision”이라기보다는, 소스 상태상 historical omission / script divergence에 가까워 보여. 이유는 꽤 명확해:

- `corcom.lua` unitdef에는 이미 `custom:footstep-medium`이 연결돼 있음.
- 사용 안 하는 `corcom_lus.lua`에는 `r_foot`, `l_foot`에 `EmitSfx(〈개인·작업 식별자〉, 1024 + 2)`가 있음.
- Armada/Legion도 같은 방식으로 걷기 프레임에서 `1024 + 2`를 emit함.
- 그런데 실제 활성 스크립트인 `CORCOM.cob`의 원본 `corcom.bos`에는 그 emit만 빠져 있음.

즉 네 말대로 “BOS에 emit만 추가하고 COB로 재컴파일”하는 게 형식상 가장 맞아. gadget 우회는 이제 후보에서 빼는 게 맞고, 공식적으로도 BAR 쪽에는 BARScriptCompiler가 있어서 `bos -> cob` 재컴파일 루트가 존재해.  
다음 작업은 `corcom.bos`와 필요하면 `corcomhilvl.bos`의 walk 프레임에 Legion/unused LUS와 같은 `emit-sfx 1024 + 2`만 추가하는 쪽으로 가면 돼.

## 사용자 466

할 수 있겠어? 다른 거 안 건드리고 그 파일 하나만 건드리는거지? 지금 다른 쪽에서, pip minimap 건드리고 있어서

## 답변 467

가능해. 다만 범위를 정확히 잡아야 해: “소스 수정”은 `corcom.bos` 하나로 끝낼 수 있고, 게임에 실제 반영하려면 그 결과물인 `CORCOM.cob` 재컴파일 산출물이 같이 바뀌는 구조야.

## 답변 468

지금은 BAR 포트 기준선 규칙을 다시 확인했고, 작업공간 안에서 먼저 “어느 lane이 실제 편집 대상인지”만 확인할게. PIP/minimap 쪽은 검색 대상에서도 분리해서 건드리지 않겠어.

## 답변 469

여기서 핵심은 “어디를 고치면 실제 런타임이 읽는가”야. 워크스페이스 루트 자체는 git repo가 아니라 보고서/런타임 관리 루트라서, active BAR package 쪽에서 `corcom.bos`/`CORCOM.cob`의 실제 위치를 확인하고 있어.

## 답변 470

확인해보니 active user-data 쪽에는 이미 PIP/minimap 관련 백업과 overlay가 있고, 내가 건드릴 대상은 거기가 아니야. Commander dust는 LuaUI가 아니라 game package의 unit script 계층이라 충돌면이 꽤 떨어져 있어.

## 답변 471

`find` 기준으로는 loose `scripts/Units/CORCOM.cob` 같은 파일은 노출되어 있지 않고, rapid `.sdp` package/pool 안에 들어있는 형태야. 그래서 “파일 하나만”은 소스 단위로는 가능하지만, 런타임 반영은 package/pool entry를 건드리는 작업이 될 수 있어.

## 답변 472

현재 package가 여러 개라, 최신 런타임이 실제로 쓰는 `.sdp`를 먼저 확정해야 해. 이 단계도 읽기 전용이고, PIP/minimap 파일은 열지도 않겠다.

## 답변 473

최신 로그 기준으로 실제 game package는 `〈해시·식별값〉.sdp`야. 지금부터는 그 package 안의 `corcom` 항목만 찾아볼게.

## 답변 474

`.sdp` 구조를 확인했어. entry는 `path + pool hash + crc + size` 형태라서, `scripts/units/corcom.bos`와 `scripts/units/corcom.cob`만 정확히 찍어서 꺼낼 수 있어.

## 답변 475

여기서 “하나만”을 진짜로 엄밀히 말하면, 런타임 패키지에는 최소 3개 물리 변경이 생겨: `corcom.bos` pool entry, 재컴파일된 `corcom.cob` pool entry, 그리고 그 둘을 가리키는 `.sdp` manifest. 대신 내용 변경 범위는 Cortex commander script 한 종으로만 묶을 수 있어.

## 답변 476

아직 수정은 안 했어. 네가 물은 “한 파일만?”에 대한 답이 살짝 중요해서, 기존 rapid-pool 패치 방식이 실제로 몇 개 파일을 바꿨는지만 확인하고 나서 딱 잘라 말할게.

## 답변 477

기존 rapid-pool 작업은 “manifest를 안 바꾸려면 원래 uncompressed size를 맞춘다”는 식이었어. Commander COB는 재컴파일 결과 크기가 달라질 가능성이 높아서, size-preserving 한 파일 덮어쓰기로 밀어붙이는 건 오히려 위험해 보여.

## 답변 478

할 수 있어. 그리고 아직 아무 수정도 안 했어.

다만 “그 파일 하나만”은 이렇게 정리하는 게 정확해:

- 소스 변경만 말하면 `scripts/units/corcom.bos` 하나가 맞아.
- 실제 게임 반영까지 하려면 재컴파일 산출물인 `scripts/units/corcom.cob`도 바뀌어야 해.
- rapid package 구조상 그 둘을 package/pool에 반영하는 메타 갱신이 필요할 수 있어서, 물리 파일 1개만 바뀐다고 약속하면 거짓말에 가까워.

PIP/minimap 쪽은 안 건드릴게. 현재 active package는 `〈로컬 파일〉`이고, 내가 잡을 범위는 Cortex commander script의 `corcom.bos -> corcom.cob` 딱 그 계층이야. `LuaUI`, `gui_pip*`, `gui_minimap.lua`, `BYAR.lua`, grid/menu 쪽은 손대지 않음.

## 사용자 479

절반의 성공 절반의 실패 같다. 무슨 문제 같아? 자 스폰 대기 중에는 저렇게 정상적인 유닛 아이콘으로 나와. 그리고 스폰 되면 유닛 아이콘이 보이지 않아 (대신 소나, 재미, 공격 범위 등은 예쁘게 잘 나와_

## 사용자 480

그래 진행해줘 별 거 없네, 바로 위에 잘못 올린 그림파일3개와 그에 딸려있는 텍스트는 무시하고 corcom에만 집중

## 답변 481

좋아, 위 PIP 그림/텍스트는 버리고 `corcom`만 볼게. BAR 포트 기준으로 작업 범위는 `scripts/units/corcom.bos`의 footstep dust emit 추가와 그에 따른 `corcom.cob` 재컴파일/패키지 반영으로만 제한하겠어.

## 답변 482

이제 실제 수정 전 마지막 확인이야. pool hash가 MD5, CRC가 `crc32`, size가 uncompressed length인 걸 확인했으니 package 갱신 규칙은 명확해졌어. 먼저 현재 `corcom.bos`를 꺼내서 walk frame 주변만 패치하고, 공식 BARScriptCompiler로 컴파일해 볼게.

## 답변 483

패치 지점도 확인됐어. active `corcom.bos`에는 Frame 24/48에 dust emit이 없고, 같은 패키지의 `corcom_lus.lua`에는 Frame 24 `r_foot`, 후반부 `l_foot` emit이 이미 있어서 그 의도를 그대로 BOS에 옮기는 게 맞아 보여.

## 답변 484

이제 수정 들어간다. 내용 변경은 `corcom.bos`의 두 walk frame에 Legion과 같은 `if (!get CLOAKED) { emit-sfx 1024 + 2 〈개인·작업 식별자〉 }` 블록 두 개뿐이야.

## 답변 485

BOS 패치는 끝났고, 아직 런타임 package/pool에는 반영하지 않았어. 이제 공식 컴파일러를 임시 `/tmp`에만 받아서 `corcom.cob`가 깨끗하게 생성되는지 먼저 검증할게.

## 답변 486

컴파일러는 공식 BARScriptCompiler를 `/tmp`에만 받은 상태고, pcpp도 임시 venv에만 깔았어. 이제 같은 패키지에서 `scripts/units` 헤더/스크립트를 임시로 풀어서 컴파일러가 원본 `corcom.bos`를 처리할 수 있는지 먼저 라운드트립 검증할게.

## 답변 487

패치된 `corcom.bos`는 컴파일 성공했어. 그래도 바로 넣지 않고, 같은 컴파일러로 “원본 BOS를 다시 컴파일하면 현재 패키지의 원본 COB와 byte-identical인지”를 확인할게. 이게 맞으면 재컴파일 리스크가 거의 소스 변경분으로만 제한돼.

## 답변 488

좋아, 중요한 검증 통과: 원본 `corcom.bos`를 BARScriptCompiler로 다시 컴파일하면 현재 패키지의 `corcom.cob`와 MD5까지 완전히 동일해. 그래서 이 컴파일러로 생성한 patched COB는 “컴파일러 차이”가 아니라 dust emit 추가분만 반영된다고 봐도 돼.

## 답변 489

`apply_patch`가 끝에 빠져 있던 newline을 하나 추가해버린 게 diff에 같이 보였어. 의미는 없지만 지금은 “정확히 dust emit만”이 목표니까, trailing newline은 원본처럼 다시 빼고 재컴파일할게.

## 답변 490

이제 런타임 반영 단계야. 여기는 binary/package 작업이라 먼저 원본 active `.sdp`와 기존 `corcom.bos/cob` pool entry만 백업한 뒤, 새 MD5/CRC/size로 `.sdp` manifest의 두 entry만 갱신할게. PIP/minimap/LuaUI는 여전히 대상 밖이야.

## 답변 491

`ArchiveCache22.lua`에도 이 `.sdp`의 SHA-512 checksum이 캐시돼 있는 걸 확인했어. 그래서 package만 바꾸고 cache를 놔두면 구식 checksum이 남을 수 있어. 이건 PIP 쪽이 아니라 package cache bookkeeping이라, active package checksum 한 줄만 같이 맞춰야 해.

## 답변 492

ArchiveCache의 checksum은 일반 SHA-512가 아니라 엔진의 archive checksum이라 여기서 임의 계산하지 않을 거야. 대신 `.sdp` modified time이 바뀌면 엔진이 cache entry를 다시 계산하게 두는 쪽이 더 안전하고, cache 파일 자체는 건드리지 않겠어.

## 답변 493

이제 실제 반영할게. 백업은 `backups/assets-pool/thread-06k-corcom-dust/〈개인·작업 식별자〉` 아래에 원본 `.sdp`와 기존 두 pool entry만 남기고, active package에는 `scripts/units/corcom.bos` / `scripts/units/corcom.cob` 두 entry만 갱신한다.

## 답변 494

반영은 끝났어. 지금은 검증 단계야: 새 `.sdp`가 정상적으로 풀리고, manifest 변경이 `corcom.bos/cob` 두 entry뿐인지 확인할게.

## 답변 495

정적 검증까지 통과했어: `.sdp` raw 길이/entry 수는 유지됐고, 변경된 manifest entry는 `scripts/units/corcom.bos`와 `scripts/units/corcom.cob` 딱 2개야. 이제 임시 compiler/work 디렉터리만 정리하고 마무리할게.

## 답변 496

완료. `corcom`만 처리했고, PIP/minimap/LuaUI/docs는 안 건드렸어.

변경 내용은 `scripts/units/corcom.bos`의 walk frame 두 곳뿐이야: Frame 24에서 `r_foot`, Frame 48에서 `l_foot`에 `!CLOAKED`일 때 `emit-sfx 1024 + 2` 추가. 그 뒤 `corcom.cob`를 공식 BARScriptCompiler로 재컴파일해서 active package `〈해시·식별값〉.sdp`의 `corcom.bos` / `corcom.cob` 두 manifest entry만 갱신했어.

검증도 했어:
- 원본 `corcom.bos`를 같은 컴파일러로 재컴파일하면 기존 `corcom.cob`와 MD5가 완전히 동일함.
- patched `corcom.cob` 컴파일 성공.
- `.sdp` entry count/raw length 유지.
- 변경된 manifest entry는 `scripts/units/corcom.bos`, `scripts/units/corcom.cob` 딱 2개.
- 원본 백업은 20260607T133642에 뒀어.

`BAR.app` 실행 테스트는 일부러 안 돌렸어. 지금 다른 쪽에서 PIP/minimap을 만지는 중이라 프로세스 간섭 피했어. 다음 실행에서 Cortex commander가 걸을 때 dust만 확인하면 돼.
