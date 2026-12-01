# BAR macOS 개발 대화 18

## 답변 1

이어갈게. 지금은 “공유 가능한가”를 바로 결론내기보다, 백업본은 확보했고 Run54 안에 실제로 어떤 커스텀 패치와 배포 리스크가 남아있는지 좁혀보는 단계야.

## 답변 2

공유 요청이 들어온 상태면 기준이 조금 달라져서, “내 컴퓨터에서 실행됨”보다 “개인 상태와 로컬 경로가 묻지 않고 다른 Apple Silicon에서 재현될 수 있음”이 핵심이야. 그래서 패치 적용 여부와 배포 오염물을 같이 볼게.

## 답변 3

HQ 상태를 보니 이미 경고가 박혀 있네: Run54 자체는 런타임 실험으로는 꽤 좋았지만, 공개 배포물로는 `BAR-data`를 그대로 내보내면 안 된다는 상태야. 이제 Run54 안의 실제 루아/런타임 패치와 개인 상태를 확인해서 “어디까지 정리하면 공유 가능”인지 나눠볼게.

## 답변 4

확인 중간결론: Run54는 엔진/메사 쪽 최신 스택 검증은 꽤 되어 있고, `flushsync` 기본값도 이미 “끄는 쪽”으로 정리된 흔적이 있어. 다만 Run54의 `BAR-data/data` 안에는 데모, 로그, 설정, 사용자 위젯/진단 위젯이 그대로 남아 있어서 공유 후보로는 아직 날것에 가까워.

## 답변 5

좋은 단서 하나 나왔어: 현재 Run54 `BAR.app` 서명 검증이 실패해. 이유는 `bundled-assets/LuaUI/Widgets/gui_pip.lua`가 서명 이후 수정된 상태라서, 지금 폴더를 그대로 zip해서 보내면 다른 Mac에서 Gatekeeper/무결성 쪽 문제가 날 가능성이 높아. 패치 자체가 나쁘다는 뜻은 아니고, 공유 전 재서명/패키징 단계가 반드시 필요하다는 뜻.

## 답변 6

하나 더 중요한 게 보였어. 일부 Run54 로그 안에 런타임 env가 `ReleaseCandidate-run53-pinned-test30272` 경로를 가리키는 줄이 남아 있어. 이게 단순히 오래된 로그 잔재인지, 현재 `app.asar`/runner에 아직 박혀 있는 하드코딩인지 확인해야 해. 후자면 공유 전에 치명적이야.

## 답변 7

경로 하드코딩은 최신 실행 기준으로는 괜찮아 보여. 오래된 로그에는 RC53 경로가 남아 있지만, 이후 Run54 실행 로그는 `SPRING_DATADIR`, `DYLD_LIBRARY_PATH`, `VK_DRIVER_FILES`를 Run54 자신의 앱 내부로 계산하고 있어. 그러니 이건 “로그 잔재는 정리 대상, 현재 runner 경로 계산은 정상” 쪽으로 분류할 수 있어.

## 답변 8

`app-update.yml`은 Run54 안에서는 아예 안 잡혀. 예전 흰 화면 원인이던 업데이트 메타 파일류는 여기 공유 후보에는 현재 남아있지 않은 쪽이야. 대신 PIP 파일은 06AI artifact와도 해시가 달라서, “어떤 PIP 패치가 최종인지”를 패치 목록에 명시해야겠다. Lua 문법은 통과했어.

## 답변 9

PIP 최종 파일은 “현재 Run54에 손으로 들어간 최신본”이고, 06AI보다 한 단계 뒤의 06AK 계열로 보인다. 정확히는 `DrawTexturedQuad` forward 선언/콜백 문제를 더 고친 형태라서 기능상은 필요한 패치지만, 앱 번들 안 파일을 나중에 수정했기 때문에 서명만 다시 맞춰야 해.

## 답변 10

내용 채널 쪽도 확인됐어: `byar:test`는 `test-30440-535fc79`로 잡혀 있고, Run54는 그 패키지를 실제 사용한 로그가 있어. 30435/30432/30272도 캐시에 남아 있지만 최신 test 선택 기준은 30440이 맞아.

## 답변 11

OS 버전 쪽은 답이 분명해졌어. 앱 껍데기/Electron은 `minos 11.0`지만, Run54의 핵심 `spring`과 Mesa `libEGL`은 `minos 27.0`로 빌드되어 있어. 그래서 이 빌드는 “macOS 15 이상이면 될 수도”가 아니라, 현재 바이너리 기준으로는 macOS 27 계열 빌드라고 보는 게 맞아. macOS 15+ 공유를 원하면 낮은 deployment target으로 다시 빌드해야 해.

## 답변 12

패치 적용 상태는 “대체로 들어가 있음” 쪽이야. Healthbars는 06E artifact와 완전 일치하고 8192 설정도 들어가 있어. Nano/EEP/Decals는 예전 06F/06J artifact와 해시가 다르지만, 이건 30440 기반으로 리베이스된 파일이라 NoGS 패턴 자체가 빠진 것은 아닌지 추가로 확인 중이야.

## 답변 13

NoGS 철학 기준으로 보면 주요 렌더 패치는 대체로 맞아: Nano는 `NanoParticlesGL4_Shape_NoGS` + 인스턴스 VBO + `GL.TRIANGLES`, EEP도 `UnitEnergyExplosionParticlesGL4_NoGS`, Decals도 NoGS 셰이더/메시 VBO 경로야. 즉 단순 fallback으로 낮춘 흔적보다는 우리가 원하던 “GS 없이 동등한 경로를 재구성”한 쪽에 가깝다.

## 답변 14

한 가지 정리 포인트: Run54의 `BAR-data/data/LuaUI/Widgets`에는 아직 테스트용 사용자 위젯들이 살아 있어. FPS logger, map A/B camera, build placement 실험 파일, DLGL4 콘솔 진단 등이야. 우리 내부 테스트에는 편하지만, “공식적으로 공유”할 패키지에는 그대로 넣으면 안 될 파일들로 보는 게 맞아.

## 답변 15

`gui_ecostats.lua`와 `gui_build_placement_extension.lua`는 앱 번들 파일이 아니라 `BAR-data/data`의 loose override로만 존재해. 즉 공식 컨텐츠 패키지 위에 사용자 데이터가 덮어쓰는 형태라서, 공유용으로는 “필요한 커스텀 패치인지 검증 후 포함” 또는 “제거하고 공식 컨텐츠 로딩” 둘 중 하나를 택해야 해. 지금 단계에서는 그대로 공유하면 테스트 찌꺼기가 섞인 상태라고 보는 게 안전해.

## 답변 16

동적 링크 쪽은 현재까지는 괜찮아 보여. 런타임 dylib들이 `/opt/homebrew`, `/usr/local`, `〈로컬 파일〉` 같은 외부 install name을 물고 있는 증거는 안 나왔고, symlink들도 프레임워크/런타임 내부 상대 symlink야. 공유 리스크는 링크보다 서명/OS min target/사용자 상태 쪽이 훨씬 커.

## 답변 17

또 하나 눈에 띄는 공유 정리 대상: 앱 번들 `Contents/Resources` 안에 `app.asar.backup-*` 파일들이 남아 있어. 실행에는 안 쓰이지만 배포물 안에 과거 백업이 같이 들어가는 형태라, 공개/공식 공유 전에는 제거하고 `app.asar`만 남긴 뒤 재서명하는 게 맞아.

## 답변 18

지도 쪽도 잡혔어. `BAR-data/assets/maps`에 이미 있는 `all_that_simmers`와 `charlie_in_the_hills`가 `BAR-data/data/maps`에도 중복으로 있어서 최신 infolog의 duplicate archive 경고를 만든다. 공유 정리본에서는 `data/maps`의 중복 두 파일은 빼고, 다운로드/자산용 `assets/maps`만 유지하는 게 맞아.

## 답변 19

현재 Mesa `libgallium`은 보고서의 원래 해시가 아니라 타이밍 계측이 들어간 해시야. `BAR_ZINK_MVK_ASYNC_WAIT_STATS=1`일 때만 출력되는 형태라 실행 위험은 낮아 보이지만, “공식 공유” 관점에서는 계측 없는 릴리스용 dylib로 되돌릴지 결정해야 하는 지점이야.

## 답변 20

이제 검토 결과를 보고서로 남길게. 지금은 원본 Run54를 고치는 단계가 아니라, 백업 완료 상태에서 공유 전 블로커와 적용 패치 인벤토리를 정리하는 문서만 추가할게.

## 답변 21

검토 완료. 백업 먼저 떠뒀고, 보고서도 남겼어: run54-share-readiness-review-20260622.md

짧게 결론은 이거야:

- Run54에 주요 NoGS/GL4 패치는 거의 다 들어가 있음: Healthbars 8192, Nano NoGS, EEP NoGS, Decals NoGS, PIP 06AK, FlowUI progress `GL.TRIANGLES`.
- `byar:test`는 현재 `Beyond All Reason test-30440-535fc79`로 잡혀 있음.
- 하지만 지금 폴더 그대로 공식 공유하면 안 됨.
- 핵심 이유는 `spring`/Mesa가 `minos 27.0`이라 현재 바이너리는 macOS 27용이고, macOS 15+라고 말하면 안 됨.
- `gui_pip.lua`가 서명 이후 수정되어 현재 `codesign --verify` 실패.
- `BAR-data`에 로그, 데모, IndexedDB, 설정, 콘솔 히스토리, 진단 위젯, 절대경로 캐시가 남아 있음.
- `BAR.app` 안에도 `app.asar.backup-*` 백업 파일들이 약 265MB 남아 있음.

백업 위치:

`backups/portables/Run54-stack-refresh-mesa42341-recoil3037-20260621-pre-share-20260622T000000`

다음 단계는 원본 Run54는 두고, 공유용 staging copy를 따로 만들어서 청소하고 재서명하는 쪽이 맞아. 지금 상태는 “로컬 실험 후보로는 꽤 좋음, 공개/공식 공유물로는 아직 날것”이야.

## 사용자 22

gui_pip.lua가 서명 이후 수정되어 현재 codesign --verify 실패.

## 답변 23

`bar-macos-port` 기준으로 보면 이건 렌더링 패치 문제가 아니라 배포 무결성 문제라서, 고치기 전에 원인을 정확히 분리해서 답할게.

## 답변 24

맞아. 이건 `gui_pip.lua` 코드가 “실행 불가”라는 뜻은 아니고, **서명된 앱 번들 안의 파일을 나중에 수정해서 macOS 코드 서명 봉인이 깨졌다**는 뜻이야.

해결은 단순해:

```bash
codesign --force --deep --sign - 〈로컬 파일〉
codesign --verify --deep --strict --verbose=4 〈로컬 파일〉
```

다만 지금 바로 원본 Run54에 재서명하는 건 임시처방이고, 공유용으로는 먼저 `app.asar.backup-*`, 로그/cache/user state/진단 위젯 등을 정리한 **staging copy**를 만든 뒤 마지막에 재서명하는 게 맞아.

공식/불특정 다수 공유면 ad-hoc 서명으로는 부족하고 Developer ID 서명 + notarization까지 가야 해. Trusted tester용이면 ad-hoc 재서명으로 일단 무결성 문제는 해결 가능.
