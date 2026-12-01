# Run94 Zink 0011 — Mesa 후보 빌드 준비

최신 상태: **0011만 추가한 Mesa 라이브러리 빌드와 별도 runtime-delta 보관 완료. 검사·테스트·앱 패키징·배포·GPU/게임 확인은 하지 않음.** 후보는 19,864,368 bytes(18.9 MiB), 빌드 복구점은 35,143,388 bytes(33.5 MiB)다. 실제 결과와 명령은 아래 「승인 후 빌드 결과」 및 `build-result.json`이 현재 기록이다.

## 초기 준비 기록 — 이후 승인으로 해소된 중단

처음에는 git 호출 금지를 기존 생성기가 충족하지 못해 빌드 시작 전에 멈췄다. 다음 준비 기록의 미생성/미실행 표기는 그 시점의 상태이며, 이후 승인된 대체 진입 파일로 진행한 결과와 구분한다.

## 유지한 입력과 예정 범위

- 활성 소스: `build/run66-mesa-src-20260903`, Mesa pin `590bf21d918c86908d96d1f4590ecd25b9657171`와 기존 유지 패치, 앞서 적용한 0011만.
- 0011 기록: `artifacts/runtime/run94-zink-vertex-input-0011-20260922/source-delta.json` 및 `reports/run94-zink-vertex-input-0011-implementation-20260922.md`.
- 기존 소스 복구점: `backups/runtime/run94-zink-vertex-input-0011-20260922/`. 변경하지 않았다.
- 기존 빌드 디렉터리: `build/run66-mesa-zink-build-20260903`.
- 예정 최소 target: `src/gallium/targets/dri/libgallium-26.3.0-devel.dylib` 하나. EGL·MoltenVK·SPIRV-Cross·Loader·엔진은 재빌드 대상이 아니다.
- 예정 후보 위치: `artifacts/runtime/run94-zink-vertex-input-0011-20260922/runtime-delta/mesa-zink/lib/`. 아직 생성·복사하지 않았다. 후보 build identity도 미할당이다.

이번에 필요한 기존 빌드 metadata만 읽었다. 기록상 toolchain은 Apple clang 21.0.0 (`clang-2100.3.34.2`), `/Applications/Xcode.app/Contents/Developer/Toolchains/XcodeDefault.xctoolchain/usr/bin`, arm64 release/Zink-only 구성이다. 기존 compiler/link 옵션을 바꾸거나 재설정하지 않았다. MoltenVK headers는 Run92 runtime prefix를 계속 가리킨다. 설치 prefix가 기존 Run92 runtime이므로 install 명령을 실행해서는 안 된다.

## 실행 전 발견한 git 호출

`build.ninja`의 identity-header rule은 PHONY 의존 custom command다:

```text
/opt/anaconda3/bin/python3.12 ../run66-mesa-src-20260903/bin/git_sha1_gen.py --output src/git_sha1.h
```

이번에 처음 읽은 `bin/git_sha1_gen.py`의 관련 표현식은 다음과 같다:

```python
os.environ.get('MESA_GIT_SHA1_OVERRIDE', get_git_sha1())[:10]
```

Python은 메서드 호출 전에 인자를 평가하므로 override가 있어도 `get_git_sha1()`이 실행되고 내부에서 `git rev-parse`를 호출한다. 따라서 override만 지정한 표준 Ninja 빌드는 이번의 git 금지 조건을 지키지 못한다. generator 자체를 고치는 추가 Mesa 소스 변경도 하지 않았다.

HQ에 제안한 최소 대안은 **기존 build.ninja와 필요한 산출물을 먼저 보존한 뒤 identity-header command 한 줄만 명시적 후보 identity를 쓰는 git-free 단계로 일시 대체**하는 것이다. 실제 compiler/linker 규칙, 옵션, toolchain 및 Mesa 소스는 유지한다. 다른 선택은 해당 read-only git 호출에 한정한 명시적 예외다. 현재는 어느 쪽도 추가 승인으로 간주하지 않았다.

## 복구 범위 산정만 완료

기존 Ninja dependency metadata를 읽는 다음 명령만 사용했으며 빌드나 테스트는 아니다:

```text
/opt/homebrew/bin/ninja -C build/run66-mesa-zink-build-20260903 -t deps
```

후보 identity header가 직접 영향을 주는 기존 object는 여섯 개다:

- `src/loader/libloader.a.p/loader.c.o`
- `src/mesa/libmesa.a.p/main_context.c.o`
- `src/mesa/libmesa.a.p/main_version.c.o`
- `src/gallium/frontends/dri/libdri.a.p/drisw.c.o`
- `src/gallium/frontends/dri/libdri.a.p/dri2.c.o`
- `src/gallium/frontends/dri/libdri.a.p/kopper.c.o`

실제 빌드 승인 경계가 정리되면 이 object들과 0011의 `zink_draw.cpp.o`, 관련 static archive, 기존 최종 dylib, identity header 및 필요한 Ninja/Meson 구성·incremental 기록만 파일 단위로 보존할 예정이다. 아직 산출물을 덮지 않으므로 새 빌드 백업도 생성하지 않았다. 전체 소스/빌드/앱/게임 콘텐츠 복제는 없다.

## 산출물 상태와 다음 게이트

신규 파일은 이 준비 보고서와 `artifacts/runtime/run94-zink-vertex-input-0011-20260922/build-preparation.json`뿐이다. 원본·수정 소스, 기존 유지 패치, 기존 build configuration/output, 앱/런타임/프로필/사용자 설정/root `BAR.app`는 이번 단계에서 변경하지 않았다. 본래 source-only 0011 상태가 유지된다.

컴파일·테스트·별도 검증·소스 재감사·git·GPU/게임·프로세스/라이브 로그·화면/키체인·서명·설치·배포·프로모션·삭제·외부 게시를 하지 않았다. 기존 빌드 metadata와 필요한 생성기 내용을 읽은 것이 새 그래픽 소스 감사나 스택 갱신은 아니다.

당시 다음 게이트는 HQ의 git-free 빌드 절차 변경 또는 한정 예외 결정이었다. 이후 HQ는 git 예외나 Mesa 생성기 소스 변경 없이 대체 Ninja 진입 파일만 사용하는 방법을 승인했다. 후보 생성 이후 앱 패키징·검증·게임 증상 해결 판정은 여전히 별도다.

## 승인 후 빌드 결과

완료: `2026-09-22T23:12:41.660Z`. 결과 기록은 `artifacts/runtime/run94-zink-vertex-input-0011-20260922/build-result.json`이다.

| 항목 | 결과 |
| --- | --- |
| 후보 라이브러리 | `artifacts/runtime/run94-zink-vertex-input-0011-20260922/runtime-delta/mesa-zink/lib/libgallium-26.3.0-devel.dylib` |
| 크기 | 19,864,368 bytes, 약 18.9 MiB |
| 산출물 SHA-256 | `f5f1786eb00d03d15bac95ae757ac4b902cf66070ec5c4dce08b63bc9eb3e958` |
| aggregate build digest | `ebcc1b712395683f2232eda82a1516b7e8fdb8bb8ecba89a35ed447110ae47db` |
| 생성 header identity | `git-ebcc1b7123` — Mesa upstream commit이 아님 |
| 성공한 빌드 | 23:12:09.658–23:12:17.620 UTC, exit 0 |

정확한 부모 pins, 기존 유지 패치 3개와 0011의 순서·해시를 `candidate-manifest.json`에 기록했다. 새 식별자는 그 manifest의 UTF-8 파일 바이트(마지막 newline 포함)의 SHA-256이다. 빌드 성공 여부나 GPU 수용 상태를 입력 manifest에 사후 삽입하지 않았다.

### 소스와 원본 graph를 보존한 실행 방식

원본 `build.ninja`를 후보 staging의 `candidate-build.ninja` 한 파일로 복사하고, 이미 확인한 `src/git_sha1.h` 생성 command 한 줄만 전용 `write-candidate-identity.mjs` 호출로 바꿨다. 이 helper는 원래 header 바이트 형식으로 manifest digest 앞 10자리를 쓰며 subprocess/git 호출이 없다. 알려진 부모 header 또는 해당 후보 header만 허용하고, 실패 후 정확히 복원한 부모 줄의 마지막 newline도 허용한다. 이 둘은 **후보 빌드용 산출물**이지 Mesa 유지 소스 패치가 아니다.

원본 graph에는 상대 include/subninja가 없고 재생성 edge의 출력은 원래 `build.ninja`다. 현재 cwd는 기존 빌드 디렉터리이며 `-f`에는 대체 파일의 절대 경로를 준다. 대체 파일 자체를 재생성하는 edge는 없고 원본 graph 재생성도 target에 요청하지 않았다. 실제 출력에도 Meson 재설정/재생성은 없었다. 원본 `build.ninja`, `git_sha1_gen.py`, compiler/linker rule 및 추가 Mesa 소스는 수정하지 않았다.

실제 명령:

```text
cwd: ${PROJECT_ROOT}/build/run66-mesa-zink-build-20260903
/usr/bin/nice -n 10 /opt/homebrew/bin/ninja -f ${PROJECT_ROOT}/artifacts/runtime/run94-zink-vertex-input-0011-20260922/candidate-build.ninja -j 1 -l 2 src/gallium/targets/dri/libgallium-26.3.0-devel.dylib
```

성공한 호출의 환경은 기존 Run92 recipe와 동일한 Homebrew/bison PATH prefix + 상속 환경, `MACOSX_DEPLOYMENT_TARGET=27.0`, `CPM_LOCAL_PACKAGES_ONLY=ON`이며 컴파일 캐시에 새 항목을 쓰지 않도록 `CCACHE_READONLY=1`만 사용했다. `SDKROOT`/`DEVELOPER_DIR`는 추가 지정하지 않았다. 좁은 실패 대응에서 `xcode-select --print-path`는 기록된 `/Applications/Xcode.app/Contents/Developer`를 반환했다. 별도 compiler 버전 테스트는 하지 않았다.

### 첫 시도 실패와 제한된 대응

첫 시도는 identity header 생성 다음, 2/13 단계의 기존 `loader.c` 컴파일에서 `src/util/u_endian.h:31:10: 'endian.h' file not found`로 exit 1했다. 0011의 `zink_draw.cpp` 컴파일 전이었다. 당시 호출에 추가한 명시적 SDKROOT/DEVELOPER_DIR 및 직접 Xcode-toolchain PATH prefix가 원래 Run92 recipe 환경과 달랐다.

하드 실패에 한정해 기존 recipe의 환경 정의와 과거 header 감지 기록을 읽었다. 새 header, source fix, compile flag, dependency 설치를 추가하지 않고 원래 호출 환경으로 복원하여 한 번 더 빌드했다. 초기 식별자 `d269810bba857963a25b5a0db6d03945113fc9efe4de9fc9ddb4cce0aad94cc9`의 manifest는 `failed-attempt1-manifest.json`으로 남겼다. 수정한 후보 manifest는 성공한 환경을 기술하므로 새 digest를 사용한다. 실패 후 생성 header만 정확한 부모 값으로 돌린 뒤 새 git-free generator가 다시 기록했다.

두 번째 시도는 예정한 13단계(header 1, object 7, static archive 4, 최종 dylib 1)를 모두 완료했다. 링크 경고는 중복 `-lSystem`, `-lz` 무시 한 건이며 이를 없애기 위한 옵션 변경은 하지 않았다. 성공 후 새 라이브러리 한 파일만 독점 생성 방식으로 runtime-delta에 복사했다. 해시는 이 보관 과정에서 산출물 식별용으로 기록한 것이며 별도 정적/런타임 검증이 아니다. install/strip/relocation/별도 signing 명령은 없었다.

### 복구점과 용량

`backups/runtime/run94-zink-vertex-input-0011-build-20260922/recovery.json`에 16개 원본의 경로·크기·SHA-256·mtime을 기록했다. 복사량 합계 35,143,388 bytes는 약 33.5 MiB다. 대상은 원본 graph 참고본, Ninja metadata 2개, header, object 7개, archive 4개, 원래 raw dylib 하나뿐이다. mode/mtime을 보존했다. 원본 graph 자체는 계속 변경하지 않았다.

대체 graph 한 파일은 약 4.1 MiB이고 후보 library는 약 18.9 MiB다. 수치는 파일 길이 합계이며 새 전역 용량 조사는 아니다. 앱·콘텐츠·소스·전체 build tree 복제는 없고, 앞서 만든 93.4 KiB 소스 복구점도 유지한다.

현재 활성 빌드 디렉터리의 header/object/archive/dylib 및 incremental metadata는 후보 제작 상태다. 기존 앱의 설치된 library가 바뀐 것은 아니다. 나중에 복구하려면 그 시점 파일을 먼저 보존하고, 이후 다른 빌드나 수정이 없는지 소유권을 확인한 뒤 이 checkpoint 단위로 결정해야 한다. 후속 변경이 섞였다면 자동 덮어쓰기를 멈춘다. 원본 graph는 변경 파일이 아니므로 통상 복구 대상이 아니다. 전체 tree 복구·git reset·삭제·앱 배포는 복구 절차에 포함하지 않는다.

### 남은 게이트

실제 소스 변경은 0011 한 건이고 0010은 보류다. MoltenVK/SPIRV-Cross/Loader/headers, 엔진, synced 콘텐츠, Lua/TexRect·Unit Info, NoGS/CUS, 공식 BuildSquare, AA/SS, safe-area 및 양 lane의 활성 런타임 정책은 그대로다. Run91·Run94·격리 앱과 프로필, 사용자 설정, root `BAR.app`에 쓰지 않았다.

별도 검증·테스트·GPU/게임·라이브 게임 프로세스/로그·화면/키체인·앱 패키징·별도 서명·배포·승격·git·사용자 자료 삭제·외부 게시를 하지 않았다. **후보가 컴파일·링크됐다는 사실만 확정이며, 랩터 증상 해결·GPU 정합성·playability·멀티플레이 수용을 입증하지 않는다.** 다음 후보 검사와 앱 패키징/실행 범위는 HQ가 별도로 결정한다.
