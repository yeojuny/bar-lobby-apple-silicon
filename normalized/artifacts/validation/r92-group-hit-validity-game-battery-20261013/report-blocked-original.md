# R5 수정 전후 기존6회 비교 — 전원 조건 대기 (2026-10-13)

**6회 입력은 준비됐고 실제 게임·측정은0회다.** 요청은 Battery+LowPower이며 순서는 S1 Metal3, S1 Metal4, R5 Metal4, R5 Metal4, S1 Metal4, R5 Metal3다. 현재 활성 source/build/별도 앱은3560905b, 수정 전 비교 앱은16a9718e다. 두 앱의 기존 기능 검증을 확인했으며 재실행하지 않았다.

초기 live는 잠금 해제·배터리·저전력 ON·thermal0였다. 기존 scoped guard를 mandatory hash와 private runtime 준비 전에 취득했다. 기존 historical private-Lobby fullscreen·native hidden·900 simulationframes·Ultra4MSAA·normal timer·cold private cache·CPUwaitOFF·costOFF를 유지해6개 plan/host를 준비했다. 원본 host는 private identity만 바뀌었고 scene/controller/workload는 동일하다. 기존 Node inventory 함수로 보호26앱과 선택 앱을 확인했다.

새 live preflight의 power 조건 assert가 게임 grant 전에 중단했다. 해당 assert는 live row를 저장하지 않아 정확한 그 순간을 단정하지 않는다. 직후 기존 inspection은 AC Power·charging·LowPower·thermal0·unlocked를 확인했다. 요청한 배터리 조건이 맞지 않아 게임을 실행하지 않았다. 원래 실패·후속 검사·준비한6개 입력을 보존했다.

전원 분리로 요청 조건을 충족하거나 인간이 고정 조건을 명시적으로 변경해야 실행할 수 있다. 준비한6회는 모두 unlaunched이고 retry나 기준 완화는 없다. 대기 동안 scoped guard는900→0→900 복원, owned awake 해제, 남은 비교 프로세스0이다. 재개 시 fresh live 확인 직후 같은 기존 guard를 재취득한 뒤 mandatory hash/preflight부터6회 cleanup까지 유지한다. 잠금 해제·보안·전원 설정을 자동 변경하지 않는다.

S1/R5 source/build/app·기존 full rollback·보호26앱·사용자5핀·일반 BAR.app Run95·선정6085는 보존했다. CPU/GPU/build/source/app 변경·새 도구·벤치 설계·계측·하위 에이전트·승격·rollback0이다. 자동화는 PAUSED이며 실행이 예약되어 있지 않다. 과거 AC 또는 배터리 FPS와 합치지 않고, 새 FPS/성능/종료 신뢰성 결과를 주장하지 않는다.

준비 입력 확인 (project path `artifacts/validation/r92-group-hit-validity-game-battery-20261013/prepared-six-input-verification.json`) · 차단 기록 (project path `artifacts/validation/r92-group-hit-validity-game-battery-20261013/blocked-attempt-outcome.json`) · 복원 확인 (project path `artifacts/validation/r92-group-hit-validity-game-battery-20261013/blocked-cleanup.json`)
