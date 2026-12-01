# 후속 2 — Zink copy-region 독립 검수

2026-10-08. 사용자 지정 **Astra + Max** 독립 검수. 생산 수정, 전체 빌드, GPU·게임 실행, 앱·설정·캐시 변경, 외부 게시 없이 수행했다. 후속 2의 세 포함 분기에서 새 회귀나 통합을 막는 결함을 발견하지 않았다. **한정된 소스·CPU 검수 통과**로 판정하며, 후속 3 뒤 후속 4 묶음 통합으로 진행하는 데 이 변경 자체의 검수 차단점은 없다. 전체 그래픽 스택이나 BAR.app의 GPU 수용을 증명한 결과는 아니다.

루트 AGENTS, `GL4-CAPABILITY-CONTRACT.md`, Mesa 하위 AGENTS, `bar-macos-port`를 읽었다. 스킬의 역사적 Run56 지정 대신 현재 R80 보호 경계와 최신 사용자 지시를 적용했다. R81 글꼴 소스 후보, 양쪽 로비의 공유 런타임, CUS/Run57 NoGS/Ultra/AA, 엔진·공식 콘텐츠 계약은 변경하지 않았다. Mesa 커뮤니티 참여나 생산 주석·커밋 문구는 생성하지 않았다.

**판정과 실제 결함 조건**

| 검수 지점 | 독립 확인 결과 |
|---|---|
| 버퍼/1D 포함 분기 (project path `build/run66-mesa-src-20260903/src/gallium/drivers/zink/zink_resource.c:3167`) | `i > 0`인 항목을 새 box가 포함하고 앞선 항목에서는 no-op/인접 병합이 성립하지 않을 때, 기존 `*b`는 0번 항목을 덮어썼다. `b[i]`는 정확한 항목만 교체한다. 첫 항목이 새 box 밖에 있으면 기존 코드에서 그 첫 영역이 유실되는 조건을 해소한다. |
| 1D array/2D 포함 분기 (project path `build/run66-mesa-src-20260903/src/gallium/drivers/zink/zink_resource.c:3205`) | 동일한 잘못된 인덱스 문제를 현재 소비자가 검사하는 x/y 축에서 해소한다. 1D array의 실제 레이어 좌표에 관한 범위는 아래와 같이 한정한다. |
| 기본 3D 비교 분기 (project path `build/run66-mesa-src-20260903/src/gallium/drivers/zink/zink_resource.c:3290`) | 새 box가 기존 항목을 확장해 포함하고 앞선 no-op/인접 처리에 해당하지 않을 때, 기존 코드는 확장분을 저장하지 않고 반환했다. 반환 전 해당 항목을 새 box로 갱신하므로 새 바깥 영역을 보존한다. 이 유형은 단일 항목에서도 성립한다. |

위 세 위치 외 생산 바이트는 수정 전 백업과 같다. P0/P1/P2 회귀 발견은 없다. 더 넓은 병합, 경고 억제, 동기화 정책 변경을 추가할 필요는 없다.

각 target에서 `intersects()`가 사용하는 축으로 box를 투영한 영역을 P(B)라고 하면, 포함 분기는 P(Bᵢ) ⊆ P(N)일 때만 실행된다. 따라서 해당 항목만 N으로 교체한 뒤의 합집합은 정확히 `이전 추적 합집합 ∪ P(N)`이다. 다른 항목은 보존된다. 이미 포함된 입력의 no-op, 동일한 나머지 축에서만 수행하는 인접 병합, 일반 겹침의 append, 빈 틈 보존, 조기 반환은 그대로다. 여러 항목을 한 번에 다시 합치지 않아도 이 보존 성질은 성립한다.

**호출 입력과 증거 표현 보완**

검수 중 확인한 보완점은 생산 코드의 새 결함이 아닌 증거 범위의 정밀도다. Gallium 계약 (project path `build/run66-mesa-src-20260903/docs/gallium/context.rst:740`)은 1D array도 z/depth를 레이어로 사용한다. 실제 `zink_copy_image_buffer()`도 z/depth를 사용 (project path `build/run66-mesa-src-20260903/src/gallium/drivers/zink/zink_context.c:5272`)한다. 그러나 기존 `add()`와 intersects() (project path `build/run66-mesa-src-20260903/src/gallium/drivers/zink/zink_resource.c:3116`)는 이 target에서 x/y만 비교한다.

따라서 1D array에서는 **현재 소비자가 추적하는 축의 합집합 보존**이 정확한 주장이다. 서로 다른 레이어의 box가 같은 x/y 투영에 포함되면 실제 box 목록의 z/depth가 교체될 수 있지만, 겹침 소비자도 z를 무시하므로 이전 레이어에 대한 false negative를 새로 만들지 않는다. 레이어 사이 불필요한 대기를 유발할 수 있는 보수적 추적은 기존 동작이다. 이번 검수에서 이를 재설계하지 않았다.

버퍼는 생산 입력 (project path `build/run66-mesa-src-20260903/src/gallium/drivers/zink/zink_synchronization.cpp:539`)의 height/depth가 0이어도 x/width만 소비한다. RECT는 기본 3D 비교 분기를 쓰지만 유효한 box는 z=0, depth=1이다. 일반 2D의 z 무시, 1D의 y/z 무시는 그대로다. blit 계약 (project path `build/run66-mesa-src-20260903/src/gallium/include/pipe/p_state.h:915`)은 음수 width/height를 source에만 허용하며, 추적하는 것은 destination box다. source 뒤집기를 곧바로 이 변경의 유효한 음수 destination 반례로 취급하지 않았다.

증명과 CPU 결과는 유효한 양의 사용 축 extent 및 표현 가능한 끝점을 전제로 한다. 기존 32비트 endpoint 연산의 극단 범위, 잘못된 destination box, 자원 한계를 넘는 생성 요청을 새로 인증하지 않는다. 16개 mip 목록 중 다른 level의 저장 공간은 변경하지 않으며, level 16의 보수적인 `intersects()` 반환은 **조회**만 검증한 결과다. `add(level >= 16)`나 과도한 `last_level`의 reset 안전성을 증명하는 결과로 해석하지 않는다.

**소비자·상태 검수**

| 경로 | 영향과 한계 |
|---|---|
| unordered transfer 접근 판정 (project path `build/run66-mesa-src-20260903/src/gallium/drivers/zink/zink_synchronization.cpp:487`) | `last_write == VK_ACCESS_TRANSFER_WRITE_BIT`일 때 잃었던 영역의 겹침을 다시 true로 판정한다. 이전 쓰기가 없거나 non-transfer인 분기는 바꾸지 않는다. 실제 barrier 요청 누락의 조건은 해당 영역을 다시 접근하고, layout/access·valid range·workaround 등의 다른 조건이 이미 barrier를 요구하지 않는 경우다. GPU에서 barrier가 올바르게 실행됐다는 증명은 아니다. |
| 버퍼 복사의 source 재정렬 판단 (project path `build/run66-mesa-src-20260903/src/gallium/drivers/zink/zink_context.c:5190`) | 같은 소비자가 source에도 사용된다. 누락 영역에 대한 false negative를 복구하여 `unordered_src`와 후속 `can_unorder`의 잘못된 허용 조건을 줄인다. 실제 명령 제출 순서를 CPU fixture로 실행한 것은 아니다. |
| buffer_map 추론 (project path `build/run66-mesa-src-20260903/src/gallium/drivers/zink/zink_resource.c:2637`) | 쓰기 map이며 이미 UNSYNCHRONIZED도 아니고 추론 금지 플래그도 없으며, 비공유·비수출 버퍼이고 valid range와 겹치지 않을 때, copy box의 false negative도 있어야 잘못된 UNSYNCHRONIZED 추론이 가능하다. 이번 변경은 이 마지막 조건을 복구한다. 기존 fixture의 이 부분은 intersects 조건 확인이며 전체 map 실행 시험이 아니다. |
| copies reset (project path `build/run66-mesa-src-20260903/src/gallium/drivers/zink/zink_resource.c:3310`) | 버퍼 기록을 valid range로 반영하고 해당 mip 목록을 비우는 순서가 유지된다. valid range 자체는 단일 구간으로 확장되므로 그 안의 틈도 보수적으로 포함하는 기존 설계다. `copies_valid`, `copies_need_reset` 처리와 다음 transfer 전 reset 순서를 바꾸지 않았다. |
| lock·수명 | 세 대입 모두 기존 write lock 안에서 이루어지며 공통 `out`에서 해제한다. 새 할당·포인터 수명·락 순서·배치 reset 경계를 도입하지 않는다. 실제 rwlock을 쓴 단일 스레드 CPU 실행은 동시성 보증이 아니다. |

**기존 검사의 실질 범위와 필요한 보완**

`driver.c`, `run.py`, 생성된 before/current C, 컴파일·실행 로그를 직접 읽었다. 네 추출 함수가 현재 생산 함수/백업 및 synchronization 소비자와 정확히 일치하고, fixture 치환 외 차이가 없음을 독립적으로 확인했다. 기존 1,819 cases / 6,702,385 assertions / 1,800개 12-add 순서 결과를 재실행하지 않았다. 고정 seed와 별도 64비트 정수 oracle는 유한 정수 격자에서 추적 투영의 합집합을 검사하며, 실제 GPU 자원 생성 적합성을 검사하지 않는다.

기존 fixture는 모든 target에 `last_level=15`를 주고, RECT에도 가변 z/depth를 넣으며, 1D array를 일반 x/y 상자처럼 생성한다. 이는 알고리즘 분기 검증으로는 유효하지만 모든 target에 실제로 유효한 API 입력 1,819건을 실행했다는 뜻은 아니다. mip 15는 추적 배열 경계 검사이며 현재 하드웨어에서의 생성 가능성 검사가 아니다.

이 빈틈에 한정하여 실제 Gallium 좌표 규약과 메타데이터를 사용하는 **3개 CPU 사례/128개 점 조회**를 추가했다. RECT(z=0, depth=1) 하나와 1D array 두 사례로, 마지막 array 사례는 새 box와 기존 box의 레이어가 달라도 x/y 투영만 포함하는 경우다. 기존 함수 추출물을 재사용하며 이전 전체 fixture main은 실행하지 않았다.

| 추가 CPU 결과 | 수정 전 | 수정 후 |
|---|---:|---:|
| 포함 처리 결함이 재현된 사례 | 3 | 0 |
| 실제 쓰인 점의 false negative | 10 | 0 |
| 추적 축 oracle와 불일치 | 16 | 0 |
| 기존 array-layer 보수적 겹침 | 11 | 17 |

마지막 행은 레이어를 무시하는 기존 설계와 복구된 범위 때문에 예상되는 보수적 결과이며 회귀로 분류하지 않았다. 수정 후에는 추적 축 oracle와 완전히 일치하고, 실제 쓰인 점을 누락하지 않았다. 두 보완 실행은 ASan/UBSan 하에서 exit 0, 실행 stderr 없음이다. 기존 util/C11 정적 archive는 재계측하지 않았다. 기존 생산 TU syntax 로그는 비어 있고 성공 상태다. 컴파일에는 기존 명령에서 상속한 `Foundation` 검색 경로 linker 경고가 남아 있어 “모든 컴파일 무경고”를 주장하지 않는다. 보완 wrapper의 최초 prototype 누락은 fixture 선언 추가로 해결했고 초기 로그를 남겼다. 생산 소스 실패가 아니다.

**공식 대조와 보존**

2026-10-08에 [Mesa 공식 c78a9e9의 원본 파일](https://gitlab.freedesktop.org/mesa/mesa/-/raw/c78a9e98096fc9f54e163a952b227aeff8d2a78b/src/gallium/drivers/zink/zink_resource.c)을 다시 직접 읽었다. 브라우저 도구는 실패했지만 공식 raw 서버 조회는 성공했다. 수정 전 파일 전체가 바이트 단위로 일치한다. 이 고정 커밋 대조는 선택 Mesa `45019c28811991cc02f87f0360235b8e4c369155` + 유지 패치 소스 후보와 upstream의 구분을 유지하며, 실시간 main 최신성이나 공식 수정 채택을 주장하지 않는다.

- 수정 전 파일 SHA256: `a0815d01ff2625974ceab009ce177ee5799157c50ade594f0f48ebbed6e12fb3`.
- 검수 대상 생산 SHA256: `f62cdf3186f34332c8eaad68917009053a6fb5b7f07662edcb4325d56f89e706`.
- 기존 함수 hash `107f8883…`는 마지막 개행을 포함한 표기이며 독립 추출과 동일하다.
- 입력·소비자·유틸·R81·R80 바이너리 표본을 포함한 **23개 pin 모두 검수 전후 동일**하다. 이 안에 구현 단계의 기존 보호 pin 8개가 포함된다. R80 앱 전체의 새 수용 검증으로 확대 해석하지 않는다.

근거는 독립 검수 폴더 (project path `artifacts/validation/r82-zink-copy-regions-independent-review-20261008`)에 보관했다. `diff-official-verification.json`, `fixture-verification.json`, `canonical-result.json`, `initial-pins.json`, `final-pins.json`, `evidence-sha256.json`을 기준으로 재현할 수 있다. 보완 CPU 진입점은 `run-canonical.py`다. 기존 구현 근거를 덮어쓰지 않았고 `hq-status.md`는 부모 작업에 남겼다.

후속 3을 진행할 수 있다. 후속 4에서는 고정된 소스와 보호된 R80에서 공유 런타임 묶음 통합 및 별도의 앱/GPU 확인을 해야 한다. 이번 결과로 FPS 개선, 100개 copy-box 경고 감소, 현재 화면 이상과의 인과를 확정하지 않는다.
