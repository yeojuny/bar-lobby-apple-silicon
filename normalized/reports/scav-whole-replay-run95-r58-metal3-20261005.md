# Scav 전체 경기: 원조 / r58 Metal3 런타임 비교

2026-10-05, 원조 Run95+VBO와 r58 앱을 한 번씩 순차 숨김 실행했다. 이번 표본에서 두 번역 런타임의 성능은 거의 같았다. 후반 평균 FPS +0.53%, p95 간격 +0.65%, p99 간격 -1.02%로 지표가 엇갈리며, 한 번의 비교로 실질적인 개선이나 악화를 확정할 수 없다.

## 측정 결과

| 범위 / 지표 | 원조 Metal3 | r58 Metal3 | r58 변화 |
|---|---:|---:|---:|
| 전체 평균 FPS (8배속 요청 + 후반 1배속 혼합) | 23.30 | 23.29 | -0.02% |
| 전체 p95, ms | 84.75 | 84.86 | 0.13% |
| 전체 p99, ms | 130.72 | 127.68 | -2.33% |
| 후반 1분 평균 FPS | 24.09 | 24.22 | 0.53% |
| 후반 p50, ms | 38.59 | 38.34 | -0.66% |
| 후반 p95, ms | 58.94 | 59.33 | 0.65% |
| 후반 p99, ms | 113.15 | 112.00 | -1.02% |
| 후반 간격 표준편차, ms | 17.44 | 16.82 | -3.56% |
| 후반 변동계수 (표준편차 / 평균 간격) | 0.420 | 0.407 | -3.05% |
| 후반 100ms 초과 간격 | 16 / 1480 | 16 / 1496 | — |
| 후반 최장 간격, ms | 293.63 | 256.58 | — |

측정된 전체 구간의 실제 시간은 998.66 / 999.49초, 후반 1800 시뮬레이션 프레임은 61.50 / 61.83초였다. 앞부분의 실효 시뮬레이션 진행 속도는 요청8배속 대비 3.192 / 3.190배속이다. 후반 실제 속도 표본 평균은 0.9978 / 0.9916배속이었다. 평균 FPS, 경기 진행 속도, 프레임 간격 변동은 서로 다른 지표다. p95/p99만으로 균일성을 판정하지 않는다.

고정 카메라에서 측정한 후반 1분에는 500ms 이상 간격이 없었다. 사용자가 겪은 지속적인1–2FPS 상태는 이 후반 측정에서 재현되지 않았다. 원래 플레이 카메라와 화면 표시 상태를 재현했다는 뜻은 아니다.

## 동일 조건과 정확한 범위

- 녹화: Full Metal Plate1.7, Beyond All Reason test-31443-11f7f95, 녹화 엔진2026.07.04. 양쪽 모두 앱에 기존 포함된 같은 엔진 SHA256 03ad431b7bd161fdb10e01d84db03c433e39097735a960df8b64e680e6d7211e를 사용했다. 엔진을 교체하거나 다시 빌드하지 않았다.
- 리플레이를 프레임0부터 실제 경기 종료 기록 프레임90427까지 재생했다. 측정은 Ultra 확인을 마친 프레임240부터90427까지90187프레임이다. 초기 설정 확인용0–239프레임과 종료 뒤 녹화 꼬리249프레임은 통계에서 제외했다.
- 앞부분은8배속 요청, 프레임88027에서1배속 요청, 원조88030 / r5888029에서 요청 확인. 마지막88627–90427의1800프레임을 따로 집계했다. 전체 혼합 통계를 일반적인1배속 플레이 FPS로 해석하지 않는다.
- 카메라와 drawable 일치: 지도 중앙, 높이2400, FOV45, 1432×902. 원래 플레이어의 카메라 이동을 재현하지 않고 지도 중앙에 고정했다.
- Ultra, CUS GL4, 기존 NoGS, 실제 EGL4×MSAA, VSync0. 사용자 sample-shading 설정0을 유지했다. 공식 프레젠테이션과 synced content를 수정하지 않았다.
- 원조 MVK c1fa8cf0 / 원조 Mesa, r58 MVK09489468 / r43 Mesa a3e46d8fac. 양쪽 MVK_CONFIG_USE_METAL4=0 및 실제 native Metal4 queue 부재를 확인했다.
- 같은 AC 고성능 모드(powermode2), LowPowerMode=false, 주기적으로 기록된 thermalState0. 두 실행 중과 종료 후 전원 설정 스냅샷이 같았다. 시스템 설정을 변경하지 않았다.
- 기존 FPS 간격 수집만 사용했다. 네이티브 cost / timeline / stats / capture를 껐고, 추가 GPU 데이터 읽기 진단이나 GPU 타임스탬프 수집은 하지 않았다.
- 각 실행은 새 private Mesa cache를 사용했으나 OS/Metal 전역 캐시는 지우지 않았다. 원조 다음 r58 고정 순서, 각1회다.

**이것은 동일한 녹화 엔진에서 Mesa·MoltenVK를 비교한 결과다. r58의 최신2026.09.10 엔진, r57/r58 엔진 최적화 효과 또는 Metal4 백엔드는 시험하지 않았다.** 이전 Seths의 최신 엔진 결과와 직접 합치거나, 이 결과만으로 CPU/GPU 원인을 분리하지 않는다. 간격은 Lua DrawScreen 호출 사이 시간이며 실제 디스플레이 표시 간격이나 GPU 완료 시간을 측정한 것은 아니다.

## 종료 및 증거

두 실행 모두 completed-not-promoted, 실제 숨김 창 생성 확인, foreground 전환 없음, 앱·사용자 설정 및 pinned 입력 보존 확인, 소유 프로세스 잔여0. 배치 전원 모니터도 종료됐다. 앱 승격이나 root BAR.app 재지정은 하지 않았다.

요약 및 계산 (project path `artifacts/validation/scav-whole-replay-run95-r58-metal3-20261005/summary.json`) · 실행 배치 (project path `artifacts/validation/scav-whole-replay-run95-r58-metal3-20261005/batch-result.json`) · 사용자 승인 (project path `artifacts/validation/scav-whole-replay-run95-r58-metal3-20261005/user-authorization.json`) · 측정 방법 (project path `artifacts/validation/scav-whole-replay-run95-r58-metal3-20261005/source-and-method.json`)

원조 실행 영수증 (project path `artifacts/validation/scav-whole-replay-run95-r58-metal3-20261005/sessions/lobby-no-native-hook-1791236098524/execution-receipt.json`) · r58 실행 영수증 (project path `artifacts/validation/scav-whole-replay-run95-r58-metal3-20261005/sessions/lobby-no-native-hook-1791237188787/execution-receipt.json`)
