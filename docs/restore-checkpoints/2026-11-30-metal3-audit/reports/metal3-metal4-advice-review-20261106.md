# MVK 포트 1.0.4 Small — Metal3·Metal4 조언 검토

검토일: 2026-11-06, America/Los_Angeles. 대상은 **현재 보관 중인 v1.0.4 Small candidate의 MVK 포트**다. 사용자의 후속 지시에 따라 다른 렌더러 구현과 다른 Vulkan 백엔드로의 교체 제안은 이번 권고 범위에서 제외했다. 제품 소스·설정 변경, 빌드, 앱·게임·GPU·프로파일러 실행은 하지 않았다.

**Small에서 검토하는 것이 맞다.** r80 이후의 개선을 포함한 같은 Small 앱에서 Metal3와 Metal4를 비교해야 한다. 현재 활성 소스는 Small 뒤의 Batch/ICB 실험까지 포함하므로, 그 소스로 새로 빌드한 결과를 Small이라고 부르면 안 된다.

코드로 정리된 핵심은 다음과 같다.

- `failMetal4Encoding` 뒤에 Metal3 전체 재인코딩은 없다. 명시적 실패이며, 제출 경로는 장치 손실 처리까지 이어질 수 있다.
- `Deferred`는 보통 나중에 한 번 Metal 명령으로 인코딩하는 경로다. 모든 명령을 두 번 Metal 인코딩한다는 뜻이 아니다. 제한된 timestamp 준비 실패 때의 같은 Metal4 재생은 별도다.
- primitive 변환·렌더 패스 분할은 유효한 조사 후보다. 다만 사전 배치, 좁힌 stage 의존성, 원본 인덱스 선택, 엔진의 안전한 restart 생략이 이미 있다. 발생 횟수와 실제 프레임 비용은 아직 분리해서 측정해야 한다.
- 장수명 residency, 등록 중복 제거, 업로드 arena, argument table의 dirty 갱신도 이미 있다. 해당 기능을 새로 도입하는 계획보다 남은 비용의 위치를 먼저 확인해야 한다.
- Metal3에서도 glthread·TC·Zink 제출 스레드의 실제 활성 상태를 구분해야 한다. `!40265` 제외는 TC 전체를 껐다는 뜻이 아니다.

## 사용자가 최종 전달한 PART B와의 대응

| 항목 | Small 기준으로 정리할 내용 |
|---|---|
| B-1 스택 | GL → Mesa의 Zink → Vulkan → MVK라는 렌더링 경로는 맞다. 시작 부분은 BAR Lobby에서 직접 엔진을 실행하는 경로와 Chobby 경로가 있으므로 Chobby를 항상 거친다고 쓰지 않는다. native4의 명시적 hazard 관리와 legacy Metal 명령 경로를 구분한다. |
| B-2 느린 이유 | primitive 변환·업로드·등록 등 **비용 경로의 존재**는 코드로 확인된다. Small에서 무엇이 주 병목인지는 미측정이다. Deferred를 모든 명령의 2회 Metal 인코딩으로 계산하지 않는다. Metal3 전체 fallback을 제외하는 정정은 맞다. |
| B-3 남은 후보 | 제출/인코딩·draw/pass·descriptor·present는 유효한 조사 구분이다. prefill은 인코딩 시점, synchronous submits는 처리 스레드를 바꾸며 submit 수를 직접 줄이지 않는다. Metal3에도 Vulkan barrier를 Metal barrier/fence로 처리하는 코드가 있다. |
| B-4 개선 기법 | arena·장수명 residency·dirty table 갱신·적격 명령의 조기 인코딩·복수 CB commit은 이미 일부 적용돼 있다. 프레임 시작의 일괄 변환, 단순 buffer/layout 캐시, Deferred 전면 제거는 의존성·쓰기·수명 계약을 먼저 증명해야 한다. `commit:count:` 자체는 CPU 병렬 인코딩을 보장하지 않는다. |
| B-5 측정 | 제안된 도구와 MVK 카운터는 활용할 수 있다. encoder 수·변환 수를 실제 시간과 프레임 완료를 지연시킨 구간에 연결하고, 계측 run과 제품 FPS run을 분리한다. |

BAR Lobby의 직접 실행은 [게임 실행 호출][game-launch]에서, 실제 자식 환경 전달은 같은 파일의 `getNativeEngineProcessEnv` → `spawn(..., env: engineEnv)`에서 확인했다. 전망 수치와 장래 성능 순위는 사용자의 요청에 따라 평가 대상에서 제외했다.

## 1. 실제 비교 대상과 근거 범위

| 구분 | 확인된 상태 | 이번 검토에서의 역할 |
|---|---|---|
| 선택 Small | `artifacts/runtime/v104-r-small-bundle-candidate-20261021/BAR.app`; 표시 버전은 1.0.3, 작업상 v1.0.4 candidate | 다음 측정의 기준 앱 |
| 공식 1.0.3 | `artifacts/runtime/healthbar-standalone-1.0.3-20261018/app-builder-output/mac-arm64/BAR.app` | 변경 계승과 과거 결과 확인용 |
| 활성 MVK 소스 | `build/run66-moltenvk-src-20260903`; Small 뒤의 ICB 및 robustness 수정 포함 | 실제 코드 추적용. Small과의 차이를 구분 |
| 활성 Recoil 소스 | Lobby `build/run91-recoil-src-694e9df7`; Chobby `artifacts/runtime/run94-chobby-official-20260704-20260924/source` | 현재 호출자 확인용. Batch 등 후속 변경을 Small에 소급하지 않음 |
| r80 역사 패치 | Git commit `555e7c322e595c331a1b20207e78f2d58c720c01`, 890,659 bytes, 17,602줄, 69파일 | 외부 조언이 읽은 과거 구현과 대조 |

실제 앱에서 읽어 계산한 주요 SHA-256은 아래와 같다. 전체 값·크기·경로는 [앱 구성 확인 자료][components]에 있다.

| 구성 요소 | 공식 1.0.3 | Small |
|---|---|---|
| launcher `app.asar` | `3e723fc2e066…` | 동일 |
| Mesa `libgallium-26.3.0-devel.dylib` | `ca4f3ddd7a0b…` | 동일 |
| MoltenVK 라이브러리 | `7aea926e4c5e…` | `abf4fb1bad83…` |
| Lobby 엔진 | `7d32a46c5d0e…` | `d715965659b9…` |
| Chobby 엔진 | `5416abb83d56…` | `f9653c8b199f…` |

앱의 이름·표시 버전·과거 source-map만 믿지 않고 실제 바이너리를 구분했다. 두 앱의 launcher와 Mesa가 같다는 사실은 엔진·MVK까지 같다는 뜻은 아니다. Small의 [기존 패키지 검수][small-ready]는 diagnostics compile0, reserve 변경, 패키지 해시를 연결한다. reserve 6지점의 의미와 16개 상한은 [기존 소스 검수][small-source]에 있다. 이 변경의 할당 감소를 일반적인 FPS 향상으로 확대하지 않는다.

큰 과거 트리는 복원하지 않았다. 보관된 출시 MVK 아카이브에서 관련 19파일만 추출했고, 검증된 Git 복구 청크에서 패치·preimage 12파일, 516,151 bytes를 조사 폴더로 복원했다. ICB 10파일 패치와 후속 robustness 4파일 패치를 메모리에서 정확한 문맥으로 적용한 결과, 관련 12개 최종 파일이 활성 소스와 일치했다. 이는 조사 대상의 Small 이전 상태와 현재 실험을 구분하는 근거이며, 전체 소스 재구성·클린 빌드·바이너리 동등성 증명은 아니다. [제한 복원 기록][recovery], [패치 대조][reconstruction]

r80도 앞부분만 근거로 삼지 않았다. [파일별 목록][r80-index]을 만든 뒤 draw/dispatch → command buffer → submission/queue → completion, descriptor/argument table/residency를 주장별로 연결했다. 가장 큰 구간은 Submission 2,815줄, EncoderState 1,355줄, CommandBuffer 1,170줄, CmdDraw 977줄, Queue 950줄이다. 패치 전체의 일반 정확성 감사를 했다는 뜻은 아니다. [고정 GitHub 패치][r80-public]

## 2. Metal4 조언별 판정

아래의 ‘현재’는 해당 함수의 Small 계승 상태와 활성 소스 차이를 함께 확인한 범위다. ICB 전용 부분은 별도로 표시한다.

| 조언·가설 | 코드에서 확인한 사실 | Small에 대한 판단·다음 확인 |
|---|---|---|
| 미구현 명령 실패 → Metal3 전체 fallback | 실패 플래그·`VK_ERROR_FEATURE_NOT_PRESENT` 설정 후 인코딩 중단. native4 submit 분기는 return하며 legacy 분기로 내려가지 않는다. queue가 실패를 받아 자원을 취소하고 `markLost()`할 수 있다. r80도 동일한 구조다. | **이 fallback 가설은 제외.** 실패 로그는 오류 증거이며 성공한 Metal3 재처리의 증거가 아니다. |
| Deferred → CPU 전체 이중 인코딩 | Vulkan 명령 보관과 Metal 인코딩은 별도 단계다. Metal3 prefill0도 보관 후 인코딩한다. Metal4의 적격 prefix는 먼저, 나머지 suffix는 나중에 인코딩한다. | **통상 두 번의 Metal 인코딩은 아님.** 명령 객체 생성·순회 비용 자체는 남는다. 실제 prefix 재생과 보통 suffix 처리를 구분해 시간 측정. |
| 모든 변환 draw가 렌더 패스를 끊음 | 변환이 필요하고 render encoder가 열려 있으며 preconverted 결과가 없을 때 분할할 수 있다. 기존 compute encoder 재사용, 사전 변환 배치, 원본 인덱스 선택 경로가 있다. | **조건부 후보.** 실제 inline 변환 횟수·입력 길이·pass split과 소요 시간을 연결해야 한다. |
| 변환 조건은 fan/uint8/restart 세 가지뿐 | `needsConversion`에는 provoking vertex의 last 의미를 맞추는 조건도 있다. indexed 여부와 topology에 따라 달라진다. r80에도 네 번째 조건이 있다. | 변환 이유를 구분해야 한다. restart만 꺼도 모든 변환이 없어지지 않는다. |
| restart 커널은 사실상 한 스레드 직렬 처리 | 일반 restart 변환은 최대 256 threads의 한 threadgroup이 협동 처리한다. SIMD·threadgroup 스캔이 있고, 배치 경로는 draw별 threadgroup을 사용한다. | 큰 입력에서 제한적 병렬성이 비용 후보인 것은 맞다. **단일 thread·모든 draw 직렬**로 설명하면 부정확하다. |
| 증명 실패 시 사전 변환 전체가 무효 | planner는 외부 쓰기·alias·attachment 중첩 등을 검증하며 첫 비적격 명령에서 탐색을 멈춘다. 앞서 모은 적격 prefix는 남는다. 2,048명령 탐색, 최대 256draw/64MiB 등의 한계가 있다. | 이미 있는 배치를 보존하고 실제 중단 이유 분포를 확인. 수명·쓰기 증명을 약화해 강제로 배치하지 않는다. |
| 변환마다 모든 queue stage 대기 | 구현은 Dispatch 목적지, 필요한 Vertex 실행 의존성, 변환 출력 소비 의존성을 구분한다. 보수적 helper·특정 handoff에는 넓은 범위가 남는다. r80도 이미 이 구분이 있다. | 오래된 넓은 주석만으로 전부 all-stage라고 판정하면 안 된다. barrier별 생산자·소비자와 GPU 간격을 확인. |
| draw ID를 inline bytes로 바꾸면 업로드 제거 | 필요한 shader에만 draw-ID 업로드가 있다. 이미 제출 소유 arena를 사용한다. 로컬 `setBytes`도 결국 arena 업로드이며 동일 바이트·recording identity 캐시가 있다. | 이름만 push constant/inline bytes로 바꾸는 것은 제거가 아니다. 변경 빈도·실제 upload miss·정렬 낭비부터 확인. |
| addResource 호출마다 새 retain·residency 등록 | recording별 identity 중복 제거, typed buffer/texture 경로, live generation 검사, 장수명 allocation residency lease가 있다. | 함수 호출과 실제 miss·native set 변경·retain 횟수를 분리. lock·lookup은 남지만 비용 비중은 미측정. |
| submit마다 모든 residency를 재구축 | device 수명 set, 재사용 pack의 stable set, recording별 dynamic set이 구분돼 있다. dirty stable set·실제 dynamic allocation이 있을 때 commit한다. | **장수명 set 도입은 이미 한 작업.** 현재 miss/commit 경로의 시간과 membership 변화가 다음 대상. |
| 배포판 draw 통계가 계속 큰 비용 발생 | custom diagnostics0에서는 `getMetal4EncodingStats()`가 null을 반환한다. Small의 실제 빌드 검수도 compile0을 확인한다. | custom draw 통계는 우선 후보에서 제외. 수명·pool 용량을 위한 기능상 accounting과 공식 performance tracking은 별개다. |

근거 함수: [primitive 조건·변환][draw], [Small의 pre-ICB draw 소스][small-draw], [command buffer 실패·기록·제출][cb], [queue 실패 처리][queue-failure], [argument table][argument], [submission 자원·업로드][submission].

### 실패, Deferred, 실제 재생을 구분한 호출 흐름

`MVKCmdDispatch::encode`는 지원하지 않는 base group에서 `failMetal4Encoding`을 호출한다. 이 함수는 command buffer의 구성 결과를 실패로 만든다. `encodeCommands`는 실패 시 진행을 멈추고, `MVKQueueFullCommandBufferSubmission::submitCommandBuffers`는 command buffer의 결과를 제출 결과에 반영한다. `commitActiveMetal4Submission`의 오류 경로는 recording 자원을 취소·회수한 뒤 완료를 알리고 오류를 반환한다. native Metal 비동기 오류도 별도의 장치 손실/완료 회수 경로다. 따라서 command buffer의 내부 `FEATURE_NOT_PRESENT`가 바깥까지 항상 그대로 반환된다고 단정하는 것도 부정확하다. [실패 설정][fail], [제출 결과 전파][queue-result]

`MVKMetal4RecordPolicy::Deferred`를 만났을 때는 준비 중인 prefix를 pause하고 이후 명령을 보관한다. 일반 제출에서는 준비된 prefix에 suffix를 이어 인코딩한다. 별도로, 준비했던 선두 timestamp를 제출 시 활성화할 수 없으면 `restoreMetal4PreparedReplay()`가 원본 prefix를 복원하고 준비분을 버린 뒤 **같은 Metal4에서** 재생한다. 이 제한된 경우와 reusable/secondary/multiview의 의미를 일반 Deferred와 합쳐 ‘항상 2회’로 세면 안 된다. [기록 정책][record], [복원·제출][submit]

### primitive 변환과 패스 보존

진행 중 render encoder를 끊는 변환에는 `encodeStoreActions(true)`가 필요하다. 뒤의 재개는 attachment 내용을 load해야 한다. MSAA의 중간 resolve, memoryless 대체 backing, query·가시성·timestamp 순서도 함께 보존해야 한다. store/resolve를 줄이거나 모든 변환을 프레임 처음으로 당기는 것은 단순한 비용 삭제가 아니다. [compute encoder 전환][compute], [attachment load][render-load], [store 결정][render-store]

`renderWasActive`는 변환 진입 시 render encoder가 열려 있었는지를 기록하는 제한된 지표다. 전체 pass split 수, barrier 비용, store/load bytes, 프레임 지연을 모두 나타내지 않는다. compute encoder 수 역시 앱 compute·복사·query·완료 marker와 분리해야 한다. Apple 문서에서도 Metal4 compute pass 안의 독립 작업은 겹칠 수 있고, 의존성은 명시적 barrier로 표현한다고 설명한다. 인코더가 많다는 사실만으로 주 병목이 확정되지는 않는다. [Apple Metal4 games][apple-games]

Metal3가 list restart를 대부분 네이티브로 해결한다는 설명도 제한해야 한다. 현재 MVK는 private API가 꺼진 경우 list-restart 기능을 노출하지 않으며, native Metal list restart 제약을 기록한다. Zink/Gallium이 이보다 위에서 restart를 변환할 수도 있다. GL 입력과 최종 MVK 입력의 빈도는 같다고 가정할 수 없다. [MVK 기능 노출][mvk-features], [pipeline 경고 조건][pipeline-restart], [Gallium restart 변환][primconvert]

Recoil은 이미 `LuaVAOImpl::UsesPrimitiveRestart`에서 canonical model IBO의 검증된 조건이면 list restart를 생략한다. 일반 Lua 인덱스·사용자 restart 값·수정된 버퍼까지 무조건 끄지는 않는다. 이 최적화를 새 작업으로 다시 세지 않는다. [Recoil 호출자][recoil-restart]

정적 변환 결과 캐시는 추가 후보가 될 수 있지만 `(buffer, layout)`만으로는 충분하지 않다. buffer identity·재사용 세대·내용 변경, GPU/CPU 쓰기, byte range·index type, topology·restart 값·provoking vertex, indirect의 실제 count/baseVertex 등의 의미를 구분해야 한다. 변환된 인덱스와 draw별 arguments를 따로 재사용할 수 있는지도 확인해야 한다. 현재 보관된 프레임이 아니라 **실제 GPU 소비 완료**까지 결과와 원본의 수명을 보장해야 한다. 아직 구현·채택한 안은 아니다.

### 자원·업로드에서 이미 적용된 부분

`addResourceWithKind`는 submission mutex 안에서 identity hit를 처리한다. 일반 buffer hit, drawable이 아닌 texture hit, drawable 세대 확인의 경로가 서로 다르다. `retainUnique`, device allocation lease, stable residency, dynamic residency가 이어진다. `end()`의 residency commit과 queue commit도 다른 작업이다. ‘addResource 호출 수 × 새 native 등록 비용’이라는 계산은 맞지 않는다. [자원 등록][resource], [recording 종료][submission-end]

`uploadBytesRange`는 기본 64KiB slab과 256byte 정렬을 사용한다. 4byte draw ID라도 정렬된 slice를 차지할 수 있지만, 보통 매 draw마다 새로운 Metal buffer를 만드는 것은 아니다. 이전 slice는 GPU 완료까지 유지한다. `setBytes` hit는 recording identity와 바이트가 맞을 때 기존 slice를 재사용하고 중복 등록을 피한다. `setBuffer`도 같은 바인딩이면 dirty 갱신을 피한다. [업로드][upload], [inline 바이트 캐시][argument-bytes], [기존 r33 기록][r33]

현재 allocator 정책에는 epoch당 최대 32 recordings, 성장 기준 2MiB, available epoch 최대 8개, idle bytes 64MiB 등이 있다. 이는 ‘화면 프레임 슬롯 32개’라는 뜻이 아니다. `MaxBytes=2GB/MaxSlots=16`이라는 제안의 설정을 이 MVK 정책과 동일시할 수 없다. 임의의 프레임 링 N=3으로 바꾸기 전에 pending submission·복수 command buffer·queue별 순서·취소·실패·waitIdle·GPU 완료를 포함한 소유권 단위부터 정해야 한다. 수명 검사를 삭제하는 방식은 이 검토의 개선안이 아니다. [현재 pool 상수][pool]

## 3. Metal3 및 공통 GL→Zink→MVK 조언

| 항목 | 실제 조건과 이미 있는 기능 | 다음 확인·우선순위 |
|---|---|---|
| glthread | Zink driconf의 driver 기본값은 true다. DRI context 생성에서 CPU 수/big CPU 수, app profile, 사용자 `mesa_glthread`, thread-safe 여부를 적용한다. Cocoa EGL도 이 context 생성 경로를 사용한다. | 기본 선언만으로 실행 중 on/off를 확정하지 않는다. 실제 child env·context 상태 확인 후 기존 상태와 다른 경우에만 비교. |
| TC·renderpass tracking | `PIPE_CONTEXT_PREFER_THREADED` 등 조건으로 TC를 만든다. 현재 로컬 Zink의 `track_renderpasses` driver 목록에 MoltenVK가 있다. r59 초기 실패 뒤 r59a/r60 수정이 이어졌다. | **TC 전체가 제외된 상태가 아님.** glthread와 TC를 따로 다룬다. 과거 실패 결과만 보고 현재 tracking을 끄거나 새로 켜는 계획을 만들지 않는다. |
| Mesa !40265 | 공식 MR 제목은 `zink: unify graphics pipeline creation`이다. 검토한 현재 head도 `3618b781…`; glthread/TC enable 패치가 아니다. pointer 자체에 `memset(..., sizeof(pointer))`하는 문제 등이 해당 diff에 남아 있다. | 제외 이유가 스레딩 전체 비활성화의 근거는 아니다. 이 MR을 스레딩 최적화로 적용할 근거 없음. |
| fence/glGet/map → flush | 완료된 fence·timeout0·cached state·mapping flags에 따른 다른 경로가 있다. 미제출 TC token이나 현재 deferred batch를 실제 기다릴 때 flush할 수 있다. 모든 호출이 GPU 대기·vkQueueSubmit을 일으키지는 않는다. | API 횟수 대신 flush 원인과 call stack·제출 횟수를 함께 본다. |
| `PREFILL_METAL_COMMAND_BUFFERS=1` | Metal3에서는 endCommandBuffer 시점으로 인코딩을 옮긴다. secondary·동시 사용·재사용 조건이 있다. Vulkan CB별 Metal CB로 나뉘어 수가 늘 수도 있다. 로컬 native4는 이 legacy prefill 분기를 사용하지 않는다. | Metal3 전용 단일 변수 비교 후보. submit 수를 줄이는 설정은 아니며, 반드시 메인 스레드로 옮긴다는 뜻도 아니다. |
| `SYNCHRONOUS_QUEUE_SUBMITS=0` | 기본1은 호출 스레드에서 제출 처리, 0은 MVK의 serial GCD queue로 위임한다. **GPU 완료를 매번 동기 대기한다는 설정이 아니다.** Zink가 이미 제출 worker를 사용할 수 있다. | 추가 queue handoff·대기시간이 생길 수 있다. prefill과 동시에 바꾸지 말고 활성 스레드/encode 시간부터 확인. |
| descriptor 업데이트·argument buffer | descriptor-buffer extension이 없으면 Zink의 template 기반 업데이트가 사용될 수 있으나 changed/bind mask와 push descriptor 분기가 있다. Metal3의 장수명 residency set도 이미 들어 있다. | 실제 dirty update·native useResources 비중이 높을 때 조사. 매 draw 모든 descriptor 갱신으로 계산하지 않는다. |
| `mvkIsMetal4QueueUsingArgumentBuffers`로 Metal3 확인 | 함수가 `isUsingMetal4() && isUsingMetalArgumentBuffers()`를 반환한다. | **Metal3의 argument-buffer 사용 여부를 확인할 수 없는 함수.** false가 legacy argument buffer off를 뜻하지 않는다. |
| 로그 레벨1 | primitive-restart 경고는 pipeline 생성 조건에 있다. draw마다 발생한다고 확인된 것이 아니다. | 반복량이 실제 크지 않으면 낮은 우선순위. 측정용 INFO 통계와 함께 쓰면 로그를 숨길 수 있다. |
| 공식 performance tracking | custom diagnostics와 별개로 남는다. interval의 count/min/max/avg 등을 누적한다. mutex와 계측 비용이 있다. 300은 present 기반 출력 주기이며, 정확한 엔진 프레임별 submit 수가 아니다. | 별도 관측 run에서 사용. INFO 레벨 유지, 누적값의 구간 차이와 실제 호출 지점을 해석. 프레임별 trace 대용으로 쓰지 않는다. |
| fast math를2→1 | 기본2는 SPIR-V의 보존·contraction 관련 요구에 따라 설정한다. 1은 그 제한보다 공격적인 shader 계산을 허용한다. | 동일 계산·품질 기준을 유지하는 첫 최적화 후보로 두지 않는다. 화면 한 장만으로 모든 shader 수치 의미 보존을 증명할 수 없다. |
| drawable/present | drawable 수, displaySync, queue 대기·present·엔진 draw FPS는 서로 다른 관측이다. present acquire stall이 실제 있을 수 있다. | 고정된 표시 조건에서 stall이 보일 때 추적. triple buffering을 일반적인 FPS 향상으로 가정하거나 기본 표시 설정을 먼저 바꾸지 않는다. |

주요 소스: [glthread 조건][glthread], [Zink TC 생성][tc], [현재 renderpass tracking][rp], [Zink fence][zink-fence], [async-wait 조건][zink-wait], [descriptor 업데이트][descriptors], [legacy residency][legacy-residency], [잘못 제안된 query의 실제 조건][argument-query], [MVK 설정 문서][mvk-config], [GCD queue 구성][gcd], [공식 통계 출력][performance].

`glClientWaitSync`의 Apple 250µs poll quantum은 현재 포트의 수정이다. 공식 현재 Recoil의 해당 함수는 여전히 1ns를 사용한다. WAIT_FAILED 처리의 공통 안전성 개선과 Apple 전용 대기 간격을 같은 종류의 upstream 수정으로 묶지 않는다. waiting 횟수나 250µs라는 값만으로 GPU wait·flush 비용이 확정되지 않는다.

Metal3를 임의로 untracked로 바꾸지 말자는 방향은 유지한다. 다만 이유를 ‘MVK3에는 Vulkan barrier를 Metal barrier로 내보내는 구조가 없다’고 쓰면 틀린다. `MVKCmdPipelineBarrier::encode`에는 legacy render memory barrier, argument-buffer/residency 조건의 stage barrier, attachment feedback에 따른 pass restart가 있다. `encodeBarrierWaits/Updates`도 legacy encoder의 fence 순서를 처리한다. 이 경로가 있다는 사실만으로 모든 자원의 자동 hazard tracking을 일괄 제거해도 된다는 결론은 나오지 않는다. [legacy barrier 처리][legacy-barrier], [legacy fence 대기·갱신][legacy-fence]

### 환경변수는 실제 자식 프로세스까지 확인해야 함

두 보관 앱의 `app.asar`가 같으며, Small의 실제 패키지 안 launcher를 데이터로 추출해 관련 로직을 확인했다. launcher는 대문자 `MESA_GLTHREAD`, `GALLIUM_THREAD`, `ZINK_DEBUG`를 baseline 정리 대상으로 삼는다. Mesa가 읽는 **소문자 `mesa_glthread`**는 보존한다. 관련 `MVK_CONFIG_*`도 기본 환경에서 전달할 수 있다. `BAR_ZINK_MVK_DISABLE_ASYNC_WAIT` 기본값1은 로컬 Zink의 선택적 CPU submit wait를 끄는 것이며 GPU fence 의미를 없애는 설정이 아니다. [launcher 소스][launcher], [패키지 내부 대조][env]

하지만 shell 앞에 환경변수를 붙인 `open -a BAR`가 이미 떠 있는 앱이나 LaunchServices를 거쳐 새 엔진에 같은 값을 전달한다는 것은 이번 읽기 검토로 증명되지 않는다. 다음 실험에서는 **실제로 실행한 Small 경로·자식 환경·선택된 native backend**를 기록해야 한다. 환경변수가 도달하지 않는다는 관측 없이 launcher 스크립트를 먼저 수정할 필요는 없다.

## 4. 원본과 현재 upstream의 구분

| 저장소·기준 | 이번 확인 | 수정 기원 해석 |
|---|---|---|
| Recoil Lobby `01efdf43121dfd40d105649ef7eb89a8804662d9`, Chobby `de69361239d8c8b1012dba3f5aa3122954ea4da3`; 현재 공식 `c9d0299f7a1e0054fc2466aeb01c809aa00e2945` | 현재 공식 LuaVAOImpl에는 포트의 known-model restart 생략과 같은 helper가 없고, WaitBuffer는 1ns poll이다. | 호출 최적화는 Recoil 계층, Mac 대기 quantum은 플랫폼 어댑터. Windows/Linux 사용자에게 같은 결함이 재현됐다는 증거는 아님. |
| Mesa 선택 `45019c28811991cc02f87f0360235b8e4c369155` + 선택 패치; 현재 공식 `482dee68a4bbce675c03e0f9587c13f342a8e999` | 현재 공식 Zink screen/context와 !40265를 확인했다. 공식 tracking 목록과 로컬 MoltenVK 추가를 구분했다. | threading/flush/descriptor 문제는 Mesa/Zink 계층. 최신 스택 전체가 성능 문제를 해결했다고 판단한 것은 아님. |
| MoltenVK base `52aa21f54d7a84c5c441fc26359692b0980b384c` + 로컬 패치; 현재 공식 `5189f8de86ec365860f63bf1da736815cfaea5cd` | base 이후8 commit 비교. pipeline cache matching 수정은 이미 선택 이력에 있다. 공식 tree와 관련 Device/Queue/CommandBuffer에는 이 포트의 native4 backend가 없다. | native4 변환·residency·barrier·ICB는 로컬 MVK 번역 계층 실험. 공통 Recoil 버그나 공식 Metal4 backend의 결함으로 부르지 않음. |

공식 근거: [Recoil LuaVAOImpl][recoil-official-vao], [Recoil StreamBuffer][recoil-official-stream], [Mesa !40265][mesa-mr], [Mesa 현재 Zink][mesa-current], [MoltenVK commit 비교][mvk-compare]. 확인한 commit·URL·상태와 소규모 관측은 [upstream 기록][upstream] 및 조사 폴더의 Mesa 관측 파일에 보존했다. 이번에는 수정안·PR을 작성하거나 공개하지 않았다. 미검토한 upstream 전체에 대해 ‘이미 해결됨/미해결’ 판정을 하지 않는다.

## 5. Small에서 할 최소 측정 계획

아래는 **계획만**이다. 실행 예약·자동 재시도·자동화 재개는 없다. 이전 실행 허가는 이번 실험 허가로 재사용하지 않는다.

1. **같은 Small 앱의 Metal3/Metal4 기준 비교.** 기존 승인형 20초 장면·seed·simulation 진행·해상도·실제 drawable 크기·Ultra/AAoff·VSync0 조건을 출발점으로 삼고, 가벼운 장면에서 문제가 재현된다면 그 장면도 고정한다. 한 장면의 최소 순서는 M3→M4→M4→M3로 순서 영향을 줄인다. 전원·저전력·온도·입력·CPU quiet 조건은 기존 계약을 유지한다. 처음부터 옛 r80/FPS 숫자와 서로 다른 화질의 결과를 섞지 않는다.
2. **trace 없이 차이를 확인.** backend·app/library 해시·실제 설정, draw frame 수/시간과 가능하면 개별 frame time을 기록한다. 평균은 frames/elapsed로 계산한다. 개별 frame time이 없으면 1% low나 p99를 만들지 않는다. 엔진 draw FPS와 화면에 실제 표시된 frame 수를 구분한다.
3. **보이는 차이에 맞춰 짧은 프로파일 비교.** CPU 쪽이면 record/encode·resource lookup/lock·upload·submit worker·GCD 대기를 본다. GPU 쪽이면 primitive helper 종류·input count·render split·store/resolve·barrier·drawable wait를 본다. 양쪽 공통 시간축에서 frame 완료를 늦춘 구간을 연결한다. trace를 켠 값으로 제품 FPS 순위를 다시 매기지 않는다.
4. **필요한 카운터만 추가 관측.** 기존 공식 performance tracking으로 부족한 경우에만 Small 기준의 별도 진단 빌드를 계획한다. `converted`, `restartKernelCalls`, `renderWasActive`, `batchedRestartDraws`와 변환 이유/실패 이유를 분리한다. 자원 쪽은 호출·cache hit/miss·실제 retain/native residency 변경·commit 시간, replay는 일반 suffix와 timestamp 복원을 나눈다. 카운터 이름만 찾는 것이 아니라 실제 호출 경로와 의미를 먼저 고정한다.
5. **확인된 원인 하나만 다음 변경으로 선택.** glthread가 실제 꺼져 있고 worker 동기화 비용이 작으면 on/off, Metal3 encode scheduling이 지배적이면 prefill 또는 synchronous submits를 각각 독립 비교한다. primitive inline 분할이 지배적이면 기존 사전 변환의 적용 범위나 안전한 캐시를 설계한다. critical path와 관계없는 횟수 감소만으로 구현 우선순위를 정하지 않는다.

60초×3회, 큰 pool, 프레임 링, MRT copy 제거, barrier 축소, 병렬 인코딩을 한 번에 적용하는 순서는 이번 최소 계획으로 채택하지 않는다. 이들은 서로 다른 원인과 검증 계약을 가진다. 특히 현재 native4는 이미 복수 command buffer를 `commit:count:`로 제출한다. 호출 API의 존재만으로 BAR의 인코딩이 병렬이라고 할 수 없고, 병렬화하려면 allocator·argument table·descriptor snapshot·command pool의 소유권과 Vulkan 외부 동기화 조건을 분리해야 한다. Apple도 allocator는 동시 사용에 안전하지 않으며 GPU 완료 전 reset하지 말라고 명시한다. [현재 복수 제출][native-commit], [Apple 설명][apple-games]

MRT in-place/COW 제거나 store action 축소는 해당 복사가 **Small의 어느 함수에서 어떤 alias·feedback·resolve 의미를 보존하는지** 확인된 다음에만 후보가 된다. 전달된 명칭만으로 이 MVK 포트에 동일한 복사 비용이 있다고 가정하지 않는다. 일반적인 기법 자체를 다른 렌더러 전용으로 분류하지도 않는다.

### ICB는 별도 실험으로 유지

Small에는 나중의 ICB 실험이 포함되지 않는다. 현재 활성 실험의 ICB는 기본 OFF이며 opt-in 시 pipeline 설정도 달라진다. 묶음 크기를 16/32/64로 제한하거나 후반부만 켜는 것은 가능한 실험 방향이지만, group 크기·적격 비율·실제 in-game ICB 호출·할당/분할 비용이 먼저 필요하다. 단위 수나 낮은 FPS만으로 CPU draw 인코딩 병목을 판단하지 않는다.

기존 두 battle pair의 약−6.6151% 결과는 Batch 앱과 repaired ICB 앱의 짧은 고정 순서 비교다. 이 결과를 Small의 Metal3/Metal4 비교로 사용하지 않는다. 실제 전투의 ICB 호출 비중은 미측정이며, 별도 synthetic GPU 시험의120호출로 대체하지 않는다. 옛 Batch/ICB 앱은 정리됐으므로 보관되지 않은 앱 경로로 즉시 비교할 수 없다. 추후 이 실험을 다시 선택한다면 같은 재구성 후보 바이너리에서 off/on을 먼저 비교해야 한다. [기존 battle 결과][icb-result]

## 6. 이번 검토의 한계와 완료 상태

검증한 것은 호출 경로, 설정 의미, 적용 이력, 실제 보관 앱의 일부 핵심 구성 해시다. 현재 게임의 병목·자원 사용 분포·CPU/GPU 시간·FPS 향상은 새로 측정하지 않았다. Small의 전체 빌드 재현이나 새 GPU/게임/MP/다른 Mac 검증도 하지 않았다.

launcher dependencies는 압축 보관이고 일부 `.o/.a/PCH`는 정리돼 있다. 옛 source/app/raw 자료 중 일부도 보관 정책에 따라 제거됐다. 따라서 보고서의 과거 성공 기록과 이번에 직접 확인한 소스·해시를 구분했다. 필요한 관련 preimage만 새 조사 폴더로 제한 복원했으며 기존 희소 트리·앱·공유 빌드를 변경하지 않았다. 새 파일은 이 보고서와 조사 자료뿐이며, 공개 게시·Git push·설치·정리·자동화 변경을 하지 않았다.

[components]: workspace/artifacts/validation/metal3-metal4-advice-review-20261106/actual-app-components.json
[small-ready]: workspace/artifacts/validation/v104-r-small-bundle-20261021/independent-readiness-review.md:11
[small-source]: workspace/artifacts/validation/v104-r-small-bundle-20261021/independent-source-review.md:7
[recovery]: workspace/artifacts/validation/metal3-metal4-advice-review-20261106/limited-source-recovery.json
[reconstruction]: workspace/artifacts/validation/metal3-metal4-advice-review-20261106/small-to-active-reconstruction.json
[r80-index]: workspace/artifacts/validation/metal3-metal4-advice-review-20261106/r80-file-index.json
[r80-public]: https://github.com/yeojuny/bar-lobby-apple-silicon/blob/555e7c322e595c331a1b20207e78f2d58c720c01/docs/stack-records/r80-20261008/patches/mvk-r80.patch
[draw]: workspace/build/run66-moltenvk-src-20260903/MoltenVK/MoltenVK/Commands/MVKCmdDraw.mm:112
[small-draw]: workspace/artifacts/validation/metal3-metal4-advice-review-20261106/small-mvk/MoltenVK/MoltenVK/Commands/MVKCmdDraw.mm:112
[cb]: workspace/build/run66-moltenvk-src-20260903/MoltenVK/MoltenVK/Commands/MVKCommandBuffer.mm:489
[queue-failure]: workspace/build/run66-moltenvk-src-20260903/MoltenVK/MoltenVK/GPUObjects/MVKQueue.mm:995
[argument]: workspace/build/run66-moltenvk-src-20260903/MoltenVK/MoltenVK/Commands/MVKMetal4ArgumentTable.mm:327
[submission]: workspace/build/run66-moltenvk-src-20260903/MoltenVK/MoltenVK/GPUObjects/MVKMetal4Submission.mm:2174
[fail]: workspace/build/run66-moltenvk-src-20260903/MoltenVK/MoltenVK/Commands/MVKCommandBuffer.mm:659
[queue-result]: workspace/build/run66-moltenvk-src-20260903/MoltenVK/MoltenVK/GPUObjects/MVKQueue.mm:1343
[record]: workspace/build/run66-moltenvk-src-20260903/MoltenVK/MoltenVK/Commands/MVKCommandBuffer.mm:347
[submit]: workspace/build/run66-moltenvk-src-20260903/MoltenVK/MoltenVK/Commands/MVKCommandBuffer.mm:471
[compute]: workspace/build/run66-moltenvk-src-20260903/MoltenVK/MoltenVK/Commands/MVKCommandBuffer.mm:933
[render-load]: workspace/build/run66-moltenvk-src-20260903/MoltenVK/MoltenVK/GPUObjects/MVKRenderPass.mm:817
[render-store]: workspace/build/run66-moltenvk-src-20260903/MoltenVK/MoltenVK/GPUObjects/MVKRenderPass.mm:943
[apple-games]: https://developer.apple.com/videos/play/wwdc2025/254/
[mvk-features]: workspace/build/run66-moltenvk-src-20260903/MoltenVK/MoltenVK/GPUObjects/MVKDevice.mm:827
[pipeline-restart]: workspace/build/run66-moltenvk-src-20260903/MoltenVK/MoltenVK/GPUObjects/MVKPipeline.mm:1358
[primconvert]: workspace/build/run66-mesa-src-20260903/src/gallium/auxiliary/indices/u_primconvert.c:170
[recoil-restart]: workspace/build/run91-recoil-src-694e9df7/rts/Lua/LuaVAOImpl.cpp:420
[resource]: workspace/build/run66-moltenvk-src-20260903/MoltenVK/MoltenVK/GPUObjects/MVKMetal4Submission.mm:2196
[submission-end]: workspace/build/run66-moltenvk-src-20260903/MoltenVK/MoltenVK/GPUObjects/MVKMetal4Submission.mm:2664
[upload]: workspace/build/run66-moltenvk-src-20260903/MoltenVK/MoltenVK/GPUObjects/MVKMetal4Submission.mm:2422
[argument-bytes]: workspace/build/run66-moltenvk-src-20260903/MoltenVK/MoltenVK/Commands/MVKMetal4ArgumentTable.mm:438
[r33]: workspace/reports/metal4-r33-inline-byte-cache-registration-20261003.md
[pool]: workspace/build/run66-moltenvk-src-20260903/MoltenVK/MoltenVK/GPUObjects/MVKMetal4Submission.h:76
[glthread]: workspace/build/run66-mesa-src-20260903/src/gallium/frontends/dri/dri_context.c:209
[tc]: workspace/build/run66-mesa-src-20260903/src/gallium/drivers/zink/zink_context.c:6401
[rp]: workspace/build/run66-mesa-src-20260903/src/gallium/drivers/zink/zink_screen.c:3161
[zink-fence]: workspace/build/run66-mesa-src-20260903/src/gallium/drivers/zink/zink_fence.c:95
[zink-wait]: workspace/build/run66-mesa-src-20260903/src/gallium/drivers/zink/zink_context.c:4118
[descriptors]: workspace/build/run66-mesa-src-20260903/src/gallium/drivers/zink/zink_descriptors.c:1261
[legacy-residency]: workspace/build/run66-moltenvk-src-20260903/MoltenVK/MoltenVK/GPUObjects/MVKDevice.mm:5688
[argument-query]: workspace/build/run66-moltenvk-src-20260903/MoltenVK/MoltenVK/GPUObjects/MVKQueue.mm:580
[mvk-config]: workspace/build/run66-moltenvk-src-20260903/Docs/MoltenVK_Configuration_Parameters.md:301
[gcd]: workspace/build/run66-moltenvk-src-20260903/MoltenVK/MoltenVK/GPUObjects/MVKQueue.mm:610
[performance]: workspace/build/run66-moltenvk-src-20260903/MoltenVK/MoltenVK/GPUObjects/MVKDevice.mm:4918
[launcher]: workspace/sources/bar-lobby/src/main/config/native-engine-runner.ts:445
[env]: workspace/artifacts/validation/metal3-metal4-advice-review-20261106/packaged-env-excerpts.json
[recoil-official-vao]: https://github.com/beyond-all-reason/RecoilEngine/blob/c9d0299f7a1e0054fc2466aeb01c809aa00e2945/rts/Lua/LuaVAOImpl.cpp
[recoil-official-stream]: https://github.com/beyond-all-reason/RecoilEngine/blob/c9d0299f7a1e0054fc2466aeb01c809aa00e2945/rts/Rendering/GL/StreamBuffer.cpp
[mesa-mr]: https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/40265
[mesa-current]: https://gitlab.freedesktop.org/mesa/mesa/-/blob/482dee68a4bbce675c03e0f9587c13f342a8e999/src/gallium/drivers/zink/zink_screen.c
[mvk-compare]: https://github.com/KhronosGroup/MoltenVK/compare/52aa21f54d7a84c5c441fc26359692b0980b384c...5189f8de86ec365860f63bf1da736815cfaea5cd
[upstream]: workspace/artifacts/validation/metal3-metal4-advice-review-20261106/upstream-observations.json
[native-commit]: workspace/build/run66-moltenvk-src-20260903/MoltenVK/MoltenVK/GPUObjects/MVKMetal4Submission.mm:2957
[icb-result]: workspace/reports/metal4-icb-battle-repeat-20261026.md
[game-launch]: workspace/sources/bar-lobby/src/main/game/game.ts:622
[legacy-barrier]: workspace/build/run66-moltenvk-src-20260903/MoltenVK/MoltenVK/Commands/MVKCmdPipeline.mm:117
[legacy-fence]: workspace/build/run66-moltenvk-src-20260903/MoltenVK/MoltenVK/Commands/MVKCommandBuffer.mm:1472
