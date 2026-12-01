# Run96 세 패치 숨김 실행 검토

2026-10-02. [`benchmark-summary.json`](../artifacts/validation/run96-three-patch-20261002/benchmark-summary.json) (SHA-256 `1a294e3385810e215c153abdb7b669be4e7b6e494729d20f0283fc3a20202f06`), 네 실행 영수증과 원본 로그를 읽기 전용으로 재검사했다. 집계기 [`summarize-run96-three-patch-benchmark.py`](../tools/summarize-run96-three-patch-benchmark.py)는 완료된 영수증의 plan/결과/품질/캐시 주요 조건을 확인한다. 아래의 독립 점검은 각 영수증 해시, 숨김 창 이벤트, 보호 입력, 런타임 식별, 종료 및 캐시 연결까지 확인했다. 추가 게임 실행이나 계측은 하지 않았다.

| 실행 순서 | 앱·캐시 | 평균 FPS | p95 프레임 간격 | 실행 전 OFF 단계 FPS |
| --- | --- | ---: | ---: | ---: |
| 1 | Run95+VBO 기준, cold | 47.498 | 25.140 ms | 109.48 |
| 2 | Run96 세 패치, cold | 40.609 | 29.143 ms | 90.09 |
| 3 | Run96 세 패치, warm | 28.021 | 49.599 ms | 81.70 |
| 4 | Run95+VBO 기준, warm | 21.355 | 62.797 ms | 57.65 |

네 실행 모두 Seths Ravine Remake 1.3.1, 같은 1432×902 화면·카메라·Ultra 옵션 값, 요청 VSync/VSyncGame 0, 실제 EGL 4× MSAA 설정 및 DrawScreen `GL_SAMPLES=4`를 기록했다. 1800 simulation frames와 공식 gadget/native report의 생성 544·파괴 377도 일치한다. Map Edge는 Seths의 void-water 조건에 따라 모든 실행에서 같은 공식 예외로 비활성 상태였다. OFF/ON/OFF 비용 자격도 네 번 모두 통과했다. VSync의 실제 Vulkan present mode는 직접 관찰되지 않았고 엔진의 마지막 `interval=0 (disabled)` 요청과 소스 추론만 확인했다.

숨김 창 생성 확인 이벤트, 전면 감시 87–95회, 정상 native 종료, Lobby 복귀, 소유 프로세스 0개, 사설 콘텐츠 복제 정리, 보호 앱/입력 불변 조건이 모두 통과했다. 기준의 실제 Mesa ID `c1fa8cf0a9`와 MoltenVK UUID 접두사 `c1fa8cf0`, 세 패치 후보의 Mesa ID `a5d7eacfcc`와 UUID 접두사 `a5d7eacf`가 각각 계획과 일치한다. cold 캐시는 각기 빈 상태였고, warm 시작 inventory digest는 해당 앱 자신의 cold 종료 digest와 정확히 같다. 두 앱의 캐시는 서로 다르며 공유하지 않았다. 기준 warm에는 288→289 항목으로 한 항목이 추가됐고, 후보 warm은 288→288로 유지됐다. 이는 사설 Mesa shader 디스크 캐시 식별일 뿐 시스템 전체 캐시를 고정한 증거는 아니다.

두 앱의 infolog에서 `error`/`failed` 단어가 들어간 줄을 시간·사설 실행 경로만 제거해 대조했다. 냉/온 모두 후보에만 생긴 오류 문구는 없었다. 공통의 Lua 파일 `no GetInfo()`, blueprints.json 읽기 메시지, Fontconfig/Mesa rectangularLines 경고가 반복된다. 이 표본에서 새 crash 또는 device-lost 신호는 찾지 못했다.

**성능 판정은 유보한다.** 집계 JSON의 cold `−14.5%`, warm `+31.2%`는 각각 다른 실행 시점의 단일 표본 비율이다. 기준 앱 자체가 순서 1의 47.50 FPS에서 순서 4의 21.36 FPS로 하락했고, benchmark 이전 OFF 단계도 109.48→57.65 FPS로 순서에 따라 낮아졌다. 품질·장면·공식 생성/파괴 수가 맞았어도 이 정도 시간 경향이면 어느 부호도 세 패치의 성능 효과로 해석할 수 없다. 외부 작업, 열 상태, 진행 중인 Metal 4 작업 중 무엇이 하락을 일으켰는지도 이 증거로 확정할 수 없다. 단발 `pmset`에서 경고가 보이지 않았다는 관찰만으로 열 영향을 배제할 수도 없다. 따라서 지금 !40962를 느리다고 단정하거나 세 패치가 빠르다고 홍보해서는 안 된다. 이 검증이 입증한 것은 해당 숨김 BAR.app 장면에서의 실행·품질·정리 수락이며, 개별 패치 원인이나 안정적인 FPS 이득은 아니다.
