# BAR 1.0.3 체력바 수정 — 로컬 앱 완료

사용자 승인: “그래 그럼 그렇게 해서 v1.0.3으로 올리자 (그 간단한 작업을 하는데 난리 부루스 치지말고)”.

완성 앱: `$WORKSPACE/artifacts/runtime/healthbar-standalone-1.0.3-20261018/app-builder-output/mac-arm64/BAR.app`

1.0.2 최종 앱과 기존 패키징 자산은 그대로 보존했다. 추가 설치나 앱/게임 실행·종료는 하지 않았다. 이후 사용자가 “1로 해 내가 다른 맥에서 테스트할게”로 기존 배포 담당 전달과 GitHub·Homebrew 배포 진행을 승인했다. 다른 Mac 실사용 검증은 사용자 담당이며 사전 게임/GPU 검증 완료를 주장하지 않는다.

## 변경

- 두 엔진의 실제 unsynced BAR LuaUI에서 체력바와 unit tracker 두 개만 불변 내장 소스로 제공한다. 게임 아카이브를 읽는 일반 위젯 로더를 사용하므로 체력바 로딩은 `barwidgets.lua` 전체 해시 허용목록에 의존하지 않는다.
- RAW 파일 내용에 아카이브 권한을 주지 않는다. 두 고정 이름은 RAW 위젯 열거에서 제외하고 아카이브 위젯으로 한 번만 열거한다. LuaRules, synced Lua, LuaIntro, 다른 게임에는 새 경로를 적용하지 않는다.
- 우리 체력바 vertex와 그에 맞는 fragment를 `LuaUI/BARMacOS/Healthbars/` 아래로 분리했다. 공식 NoGS fallback과 같은 경로를 사용하던 충돌을 없앴다. vertex·tracker·시각 표현 코드는 보존했고 위젯의 두 shader 경로만 바꿨다.
- fragment는 31383과31671 양쪽 공식 콘텐츠에서 동일한 702바이트 원문이다. 원문의 MIT SPDX·저작권 표기를 그대로 포함한다. 출처와 검증 hash는 `official-content-receipt.json`에 있다.
- 다른 UI delegate의 전체-handler 검사와 LuaRules helper 검사, 나노·NoGS capability 정책은 유지했다. 새 probe나 진단 위젯은 추가하지 않았다.
- 앱/ASAR/plist와 native 표시를1.0.3/BAR-1.0.3으로 맞췄다. 공식 sync 번호는 Lobby `2026.09.01-24-g01efdf4 master`, Chobby `2026.07.04` 그대로다.

## 필요한 검사만 수행

기존 canonical CPU28개, 실제31383·31671의 InstanceVBO 모듈에 기존 NoGS lifecycle 각10개, 두 native 증분 빌드, CLI 버전/sync 번호, 패키지7그룹 및 엄격한 중첩 서명 검사를 통과했다. native 빌드는 각4.16초/6.31초였다. 새 GPU/게임/벤치마크는 실행하지 않았다.

컴파일·수치 계산 설정은 버전 문구 외 동일하다. 앱 안 launcher 코드는1.0.2와 바이트 동일하고 ASAR의 package 버전만 달라졌다.1.0.2의1192개 항목은 기존 고정 기록과 완전히 일치한다. 새 앱1194개 항목에서25개 차이는 버전·서명·두 엔진·체력바 파일·manifest/input lock으로 설명된다. 나머지 runtime·폰트·Chobby 프로필·고지는 동일하다. 실제 launcher HEAD/index도 유지했다.

검사 호출 실수 두 건은 제품 실패가 아니었다. 전용 Lua runner의 인자 개수와 일치하지 않아 시험 전 종료2가 발생해 일반 Lua5.4로 기존 검사를 실행했다. 첫 패키지 비교에서는 ASAR 경로 형식과 기존 inventory의 link 표기 차이를 바로잡은 후 실제 바이트를 대조했다.

## 남은 범위

실제1.0.3 게임 화면·GPU·전체 멀티플레이 검증은 미실행이다. 이번 수정은 체력바·tracker에 한정된다. 다른 위젯의 기존 전체-handler 제한은 남으므로31383에서 그 별도 진단이 계속 나올 수 있다. 향후 공식 widget API나 atlas 자체가 호환되지 않게 바뀌는 경우에는 별도 유지보수가 필요하다. 모든 미래 콘텐츠에 대한 무조건적 호환을 주장하지 않는다.

## 배포 담당이 사용할 정본

- 앱: 위 완성 경로 한 개.
- 자산: `$WORKSPACE/artifacts/runtime/healthbar-standalone-1.0.3-20261018/assets`
- 기록: `$WORKSPACE/artifacts/validation/healthbar-standalone-1.0.3-20261018`
- `completion.json`, `source-scope-review.json`, `source-edits.json`, `applied-source.patch`
- `presentation-source-pins.json`, `presentation-header-generation.json`, `input-lock.json`, `build-env.json`
- `component-integration.json`, `native-build.json`, `native-verification.json`, `packaged-readback.json`, `nested-signing.json`, `package-delta.json`, `final-app-inventory.json`

원격 배포를 진행할 때는 기존 공개1.0.2 기준에서 새v1.0.3 source/tag/Release/Homebrew를 만들고,1.0.2/1.0.1/alpha.3와 복구 이력을 보존한다. 기존 tag를 이동하지 않는다. 추가 전체 시험·정리·설치·자동 종료는 이 수정에 포함하지 않는다. RAE/SWIV/다른 Metal4 포트는 대상 밖이다. 자동화는 PAUSED다.
