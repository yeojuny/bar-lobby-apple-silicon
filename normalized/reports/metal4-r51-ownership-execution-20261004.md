# r51 BAR 단일 실행 — 2026-10-04

사용자의 ‘절전모드+전원 연결임 r51 한 번 돌려봐’ 지시에 따라 r51-final/r51-r43만 한 번 실행했다. Seths Ravine Remake 1.3.1, Ultra/CUS/NoGS/4x MSAA, 1432×902, 고정 frame240→2040의 1,800 simulation frames를 60.068초 측정했다. 기존 실행기를 메모리에서 재사용했으며 새 측정·감사 도구 파일은 만들지 않았다.

| 버전 | 이번 실행 | 평균 FPS | p50 ms | p95 ms | p99 ms | 100ms 초과 |
|---|---|---:|---:|---:|---:|---:|
| r49 | 이전 유효 결과 | 26.6258 | 36.648 | 51.740 | 60.100 | 2 |
| r50 | 이전 유효 결과 | 25.8485 | 37.110 | 52.229 | 62.270 | 5 |
| r51 | 1회 | 26.2145 | 36.656 | 52.668 | 64.497 | 2 |

r51 평균 FPS는 이전 r50 대비 **+1.42%**, 이전 r49 대비 **-1.54%**다. r50 대비 p95는 +0.84%, p99는 +3.58%로 길어졌다. 평균 FPS와 지연 꼬리가 엇갈려 확실한 성능 향상으로 인정하지 않는다. r49/r50은 이번에 다시 돌리지 않은 이전 AC+절전ON+thermal0의 유효 단일 결과다. 경쟁 부하를 통제하지 않았고 반복성·인과관계를 입증하지 않는다.

실제 MVK UUID prefix fb35b9c3와 Mesa git a3e46d8fac를 확인했고 측정 전후 Mesa identity가 일치한다. Native Metal4 큐 완료, 숨김 실행, 전원/절전 모든 표본 통과와 thermal0 유지, 정상 게임 종료/Lobby 복귀, owned 프로세스와 전원 기록 종료, private fixture/cache 정리가 확인됐다.

MVK7252/Headers89/Mesa12909 source inputs, 역사적 파일 18개, 실행기/컴포넌트 고정 파일 89개와 기존 host의 app inventory 7개 검사도 통과했다. root/Run95+VBO, 엔진/내용/CUS/NoGS/Ultra/AA/설정 및 !40962/Run96 제외가 유지된다. 후보는 승격하지 않았고 일반 진단이나 추가 게임도 예약하지 않았다.

이번 실행은 별도 완료 단계다. [r51 소스 완료 기록](metal4-r51-texture-ownership-20261004.md)의 당시 게임 미측정 상태와 원본 r49/r50 증거를 수정하지 않았다.

- 실행 영수증 (project path `artifacts/validation/metal4-r51-ownership-execution-20261004/sessions/lobby-no-native-hook-1791165975051/execution-receipt.json`)
- 비교 데이터 (project path `artifacts/validation/metal4-r51-ownership-execution-20261004/historical-comparison.json`)
- 입력 보존/종료 확인 (project path `artifacts/validation/metal4-r51-ownership-execution-20261004/post-execution-verification.json`)
- 기존 실행기 재사용 명세 (project path `artifacts/validation/metal4-r51-ownership-execution-20261004/execution-recipe-replay.json`)
