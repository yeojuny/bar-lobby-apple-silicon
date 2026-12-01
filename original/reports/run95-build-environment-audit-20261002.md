# Run95 build environment 입력 감사 — 2026-10-02

기존 lock `40ce5962c9dfc16e42155daf0e5937bac110f2c800dc4565fec238e2d366c8cc`와 실행 recipe, 생성된 SDL CMake 설정 및 이전 Mesa generator 기록을 읽었다. **실제 누락 입력은 기존 libusb 헤더/탐색 정보, gmake, 실제 Python3.12 생성기와 Python package 내용이다.** recipe·lock·제품 source·실행 중인 빌드는 수정하지 않았다. [정확한 파일·package manifest](../artifacts/runtime/run95-stack-update-20261002/build-environment-audit.json)에 hash를 기록했다.

## SDL: 새 의존성 추가가 아닌 기존 선택의 명시

이전 `run66-sdl-build-20260903`과 새 `run95-sdl-20261002`의 생성된 `SDL_build_config.h`에서 활성 `#define` 집합은 완전히 같다. 두 설정 모두 libusb1.0.30, HAVE_LIBUSB=1, HIDAPI/libusb shared backend이며 `SDL_LIBUSB_DYNAMIC="libusb-1.0.dylib"`다.

새 SDL3-shared의 실제 flags.make는 `/opt/homebrew/Cellar/libusb/1.0.30/include/libusb-1.0`를 include한다. 따라서 libusb.h는 확실한 compile input이고 libusb-1.0.pc는 configure의 선택/버전/경로 입력이다. dylib는 직접 링크 대신 선택적 HIDAPI dlopen 대상으로 기록해야 한다. otool에 없다고 dependency가 없는 것이 아니며, 이번 업데이트가 새로운 mandatory 외부 runtime을 추가한 것도 아니다.

- libusb.h SHA `a61260ab145b051b86df2b0575956f01810190abe2c7df6aca831c33bdc8082c`
- libusb-1.0.pc SHA `5622ae80695e77742ea0b545cc6e7bf7bb750082d94bc7d91f410ab194b30ffe`
- resolved libusb-1.0.0.dylib SHA `d4d61d9f4e5291e64c09783cb61bd1b4c67e202b514f40989504a5852f7560b9`

새 CMakeCache의 FFmpeg9.0.2는 tests ON으로 조회된 optional test 의존성이다. 선택된 SDL3-shared/SDL3_test/testautomation의 inspected include/link flags에는 없다. 제품 의존성으로 합산하지 않는다. 실제 CMake make program은 gmake4.4.1이며 기존 tool list의 ninja만으로 이를 pin할 수 없다. gmake SHA `12a51e784b90bd1aa2e9c207e3dfd6fc6390771c331ff03c073bd16950d5fdfd`.

## Mesa: Python executable 하나만으로 생성기 내용은 고정되지 않음

현재 Homebrew Python3.14에는 Mako/PyYAML/packaging이 없지만, Mesa source는 versioned 후보를 순회하므로 이것만으로 configure 실패가 확정되지 않는다. 이전 configure/build.ninja는 실제 `/opt/anaconda3/bin/python3.12` 3.12.4를 사용했다. 현 환경에서도 그 실행 파일로 Mako1.3.10, MarkupSafe2.1.3, PyYAML6.0.1, packaging26.2 import가 성공했다. packaging은 user-site에 있으므로 interpreter hash만으로 버전을 잠글 수 없다. 이것은 이전부터 사용한 build dependency이며 제품 runtime에 Anaconda를 추가했다는 뜻이 아니다.

위 네 package의 모든 비-bytecode 파일 및 `.so` 확장을 ledger에 hash했다. Meson executable도 작은 Python entry script이므로 실제 mesonbuild1.12.1 package 내용을 함께 기록했다. Python bytecode cache는 제외했고 source/resource/C extension은 포함했다.

native file에서 `python3` 하나만 지정하면 먼저 검사하는 `python3.16`…`python3.12`를 덮어쓰지 못한다. 기존 generator를 유지하려면 versioned `python3.12` 경로를 명시하고 configure/build.ninja의 실제 선택 경로를 gate해야 한다. 앞선 후보의 모듈 가용성과 PYTHONPATH/user-site 영향을 함께 고정하거나 discovery를 명시적으로 제한해야 한다. 여기서는 환경을 변경하거나 package를 설치하지 않았다.

## 한계와 r2 lock에 필요한 조치

부모가 r2 lock에 위 manifest/hash를 포함하고 실제 새 configure 선택을 확인하는 것이 적절하다. old lock·기존 산출물의 identity를 역사 기록으로 보존하고 새 cache identity를 산출해야 한다. 이전 Mesa dependency 기록의 추가 항목은 system zlib1.2.12 `-lz`, 이미 pin된 Lua5.4, SDK Metal/QuartzCore였다.

이 감사는 SDK 전체 바이트나 모든 Python 표준 라이브러리를 전수 잠근 증명이 아니다. 기존 lock에는 SDK 버전/settings와 Metal header tree가 있지만 다른 Cocoa/Foundation/libc SDK headers 전체 manifest는 없다. inspected SDL feature configuration에는 새 hidden dependency가 없었다. 이 결론을 모든 runtime dlopen closure의 완전한 clean-machine 인증으로 확대하지 않는다.
