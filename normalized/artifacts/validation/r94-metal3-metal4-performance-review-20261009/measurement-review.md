# Metal3/Metal4 저장 측정 근거 재검수 — 2026-10-09

범위: 기존 보고서·JSON·원로그의 읽기 전용 재검수. 소스/앱/설정 수정, 빌드, 테스트 실행, GPU/게임 실행, 승격·게시 없음. 이 보고서만 새로 작성했다. GL4 contract와 current-stack-state 및 HQ 최신 항목을 먼저 읽었다. 현재 후보는 config-fixed R92 OFF 앱이며 아래 성능값은 모두 이전 바이너리의 기록이다.

## 결론

Metal4가 실제 활성화된 저장 결과에서도 같은 앱의 Metal3보다 낮은 FPS가 여러 회차에서 관측된다. 최신 보존된 같은 조건 R86 쌍은 47.1194 대 41.7431 FPS, Metal4 −11.4098%, 평균 draw 간격 +2.7333ms다. 단일쌍·고정 순서·한 장면이므로 정확한 반복 격차나 그 원인의 비용 비중은 확정할 수 없다. 현재 config-fixed R92 OFF 또는 현재 Chobby의 Metal4 성능 수치로 전용하면 안 된다.

## 원자료와 같은 회차 비교

| 기록/조건 | Metal3 FPS | Metal4 FPS | 그 회차 M4/M3 | 표본·한계 |
|---|---:|---:|---:|---|
| R70 전체 회차 (project path `reports/metal4-r70-full-comparison-30s-ac-lowpower-20261006.md`), AC+LowPower | 46.3820 | 41.2124 | −11.1457% | 각각 1회, 고정 순서 |
| 같은 회차 R58, AC+LowPower | 43.9943 | 37.0960 | −15.6800% | 각각 1회; R70과 전체 스택 차이 |
| R85 배터리 (project path `reports/r85-battery-metal3-metal4-20261008.md`), Battery+LowPower | 47.7590 / 45.0211 | 42.5483 | 각 M3 대비 −10.9105% / −5.4926% | M3 2회 뒤 M4 1회; M3 두 값 자체가 −5.7328% 변동 |
| R85/R86 회차의 R85 (project path `reports/r86-integration-comparison-20261008.md`), AC+LowPower | 47.1873 | 41.7924 | −11.4331% | 각각 1회 |
| 같은 회차 R86, AC+LowPower | 47.1194 | 41.7431 | −11.4098% | 각각 1회 |

R85→R86의 불필요한 공통 descriptor 준비 생략은 M3 −0.1440%, M4 −0.1178%로 이번 평균 FPS 이득이 관측되지 않았다. 작업 수 감소가 확인됐어도 프레임을 제한하던 비용이 줄었다는 의미는 아니다. R58→R70 M4 +11.0966%는 누적 스택의 해당 회차 비교이며 단일 패치나 Metal4 API 단독 이득으로 귀속하지 않는다.

## CPU 제출 대기 가설

| 비교 | ON FPS | OFF FPS | 판정 |
|---|---:|---:|---|
| R80 M4 한 쌍 (project path `reports/r82-asyncwait-metal4-comparison-20261008.md`), AC+LowPower | 42.1357 | 41.7995 | −0.7980%; 큰 개선 가설을 지지하지 않음 |
| R85 M3 교차 3쌍 (project path `reports/r85-metal3-wait-alternating-20261008.md`), AC+LowPower | 평균46.9861 | 평균46.9856 | −0.000972%; 측정 평균 사실상 동일 |
| 구 R92 M3 한 쌍 (project path `reports/r92-local-submit-wait-battery-comparison-20261009.md`), Battery+LowPower | 47.2266 | 46.8141 | −0.8734%; FPS와 tail 지표가 한 방향 개선 아님 |

이것은 현재 OFF 정책을 되돌리자는 결론이 아니다. 사용자 선택 OFF는 그대로이고, 이 스위치를 아직 시도하지 않은 큰 Metal4 성능 개선책으로 다시 제안할 근거가 없다는 뜻이다. 실제 wait duration·실행 중첩·input latency·전력은 이 FPS 결과만으로 알 수 없다.

## 직접 원자료 확인

24개 실행의 summary가 가리키는 execution receipt, benchmark JSON, native infolog의 SHA256 총72개를 실제 파일과 대조했다. 모두 일치했다. 각 receipt의 평균 FPS와 원래 benchmark.drawIntervals 값이 보고서 숫자와 일치했다. 24개 launcher.stdout.log의 실제 Native Metal 4 active queue / retired submission 기록도 receipt와 일치했다. Metal3는 active queue0, Metal4는 queue1 및 양수 완료 기록이다. 전체 실행의 완료 제출 수를 측정 프레임당 제출 수나 GPU 비용으로 나누지 않는다.

대표 R86 M4 원로그:
- 활성화 line463 (project path `artifacts/validation/r86-compare-r86-metal4-20261008/sessions/lobby-no-native-hook-1791516332079/launcher.stdout.log:463`)
- 19,732 completed submissions line4326 (project path `artifacts/validation/r86-compare-r86-metal4-20261008/sessions/lobby-no-native-hook-1791516332079/launcher.stdout.log:4326`)

모든 검토 대상은 숨김 Lobby, Seths Ravine Remake1.3.1, 동일 공식 armbull 부하/seed7654321, Ultra/실제4MSAA/1432×902/VSync OFF의 frame240→1140/900 simulation frames/약30초다. 로딩·예열·사후 VBO/PNG는 측정과 분리돼 있다. ramp를 포함한 한 장면이며 후기 대규모 전투·Chobby 실경기 전체 성능이 아니다. 개별 실행의 약1,100~1,400 draw interval을 독립 benchmark 반복 횟수로 간주하지 않는다.

모든 receipt의 전원 관측 통과, LowPower true, thermalState0, 각 Mesa 전용 cache 0file/0byte 시작 및 기존 OFF/ON/OFF sampler qualification pass를 확인했다. thermal0은 온도·클럭·백그라운드 부하가 동일했다는 증명이 아니다. 빈 Mesa cache도 OS/Metal 내부 cache까지 동일/비어 있음을 의미하지 않는다. 최신 R80/R85/R86/R92 receipt의 실제 runtime env는 고비용 stats/trace off이며 wait 값0/1을 명시했다. R70 회차의 env policy에는 wait 키 자체가 없으므로 이 재검수는 그 키를 직접 관측했다고 주장하지 않는다.

qualification은 기존 sampler의 제한된 비용 허용 검사를 통과했다는 뜻이다. 예를 들어 R85 배터리 M4 OFF-before/ON/OFF-after는 94.6667/85.6381/91.3621 FPS로 무비용·동일 bias 증거가 아니다. 최신 R86 M4는 90.9394/92.8453/93.8748이고 R86 M3는107.1904/107.2618/108.3416이다. 실제 격차를 sampler 탓이라고 확정할 증거도 없다.

## 비용 귀속에서 피해야 할 오류

- R31→R32 측정 정정 (project path `reports/metal4-r32-matched-cost-categories-20261003.md`): R31 native ordinary GPU 항목에 presentation이 포함됐지만 legacy presentation은 빠졌다. 당시 GPU ms/draw 렌더링 비용 귀속은 철회돼 있다. R32는 work/presentation/tail을 구분했으나 GPU 구간 합·envelope는 GPU busy union 또는 frame critical path가 아니다.
- R31–R33 비용 batch (project path `reports/metal4-r31-r33-performance-batch-20261003.md`): R32의 cost+queue counters 조합 자체는 별도 OFF/ON/OFF 비용 검증이 없고, R33 v2도 R31 v1 비용 검증을 그대로 상속하지 않는다. 당시 약1.7ms legacy/약4ms native CPU encode 근삿값을 현재 R92의 CPU 차이라고 인용하면 안 된다.
- R28 CPU 감사 (project path `reports/metal4-r28-cpu-cost-audit-20261003.md`)와 R32 후속 (project path `reports/metal4-r32-cpu-cost-followup-20261003.md`)는 반복 binding·resource 등록·할당의 소스 비용을 찾았지만 유효 call-stack CPU profile/현 workload별 비중은 측정하지 않았다. 이후 snapshot·dirty cache·allocator/pool·direct recording 등이 추가돼 옛 미구현 후보를 현재 미구현으로 재활용하면 안 된다.
- R86 saved inclusive engine profiler의 Draw는 M3 약4.0979ms/draw interval, M4 약4.2257ms/interval로 계산된다. host mean interval 차이2.7333ms와 동일 범위가 아니며 worker·presentation·wait 누락/포함과 중첩이 있다. 따라서 차이의 나머지가 GPU 원인이라는 결론도, Lua/Draw/Sim을 더해 총 CPU 점유라고 보는 결론도 불가하다.

## 다음 측정의 우선순위

1. 새 config-fixed R92 OFF 후보에서 같은 lane·같은 부하·같은 전원·같은 AA/해상도를 고정하고 M3/M4 순서를 교대 또는 반전하는 짧은 matched 비교를 먼저 한다. 기존 한 쌍이 모호할 때만 최소한의 추가 쌍으로 순서/변동을 확인한다. 현재 앱 결과를 확보하기 전에 수십 개 역사 후보를 재측정하지 않는다. 새 게임 실행은 이번 검수에서 수행하지 않았다.
2. 실제 프레임 제한이 CPU 준비인지 GPU 작업/대기인지 질문 하나부터 가른다. CPU draw/worker encode·submit·present 범위를 서로 구분하고 GPU timeline의 실제 작업·의존성·idle 구간과 연계한다. 기존의 겹치는 duration 합이나 세션 전체 counters로 비용 순위를 만들지 않는다. 관측 추가가 필요하면 먼저 별도의 OFF/ON/OFF playability qualification을 수행한다.
3. 후보는 현재 소스에서 실제 실행되는 descriptor snapshot hit/miss·fallback, resource lifetime 등록과 lock, renderpass split/MSAA store/resolve, query prefix·present/retirement tail이다. 이는 측정 우선 후보이지 확인된 병목 순위가 아니다. 별도 소스 검수가 안전한 작은 생략을 발견한 경우에만 한 변경씩 비교한다.
4. UI/해상도/AA/CUS/NoGS를 낮춰 점수를 만드는 방식이나 완료·수명·세마포어 대기를 무조건 삭제하는 방식은 개선으로 채택하지 않는다. R87 late Store-only resolve 수정은 알려진 correctness 조건 때문에 보류된 상태다.

## 확인한 summary SHA256

| Summary | SHA256 |
|---|---|
| r86-r85-comparison-20261008/comparison-summary.json (project path `artifacts/validation/r86-r85-comparison-20261008/comparison-summary.json`) | `84da5f20c0dec9d8f6495551eda831425bfc1a2f2ed16412081a7255ae1c8637` |
| r82-asyncwait-metal4-pair-20261008/comparison-summary.json (project path `artifacts/validation/r82-asyncwait-metal4-pair-20261008/comparison-summary.json`) | `e5895322c219fcc1d1045e5b62f77480ea545a37aa2d8d4de5c9c5cb2b1f3792` |
| r85-metal4-battery-20261008/combined-battery-summary.json (project path `artifacts/validation/r85-metal4-battery-20261008/combined-battery-summary.json`) | `3cc5c9f2015d33f20e081046b35497baf4c4e7e61d5eb130a6b456408db67686` |
| r70-full-comparison-30s-ac-lowpower-20261006/performance-summary.json (project path `artifacts/validation/r70-full-comparison-30s-ac-lowpower-20261006/performance-summary.json`) | `f410946d89750a625a2d3b50079397dea8cf6d34a235840f675f04a4276d4a30` |
| r85-metal3-wait-alternating-ac-20261008/comparison-summary.json (project path `artifacts/validation/r85-metal3-wait-alternating-ac-20261008/comparison-summary.json`) | `979d162ee87659ae44da57848815578438c5b271302b2e9ea326208f8a41c996` |
| r92-submit-wait-battery-pair-20261009/comparison-summary.json (project path `artifacts/validation/r92-submit-wait-battery-pair-20261009/comparison-summary.json`) | `3c022e6c8287f5bb7dde88b43a3b1a42fbafefd0714cd2f4fc48dc7ba804ddb8` |
