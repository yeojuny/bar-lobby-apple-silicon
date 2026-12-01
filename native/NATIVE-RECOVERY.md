# Run54·58·60 네이티브 빌드 자료 복원

보관 대상은 실행 파일과 라이브러리 112개, 게임 기본 자료 SDZ 16개, SDL 아키텍처 검사 오브젝트를 담은 ar 1개, Meson 설정 기록 18개입니다. Python 3.9 이상에서 아래 명령을 복구 자료가 있는 폴더에서 실행합니다. 대상은 새 디렉터리나 이미 복원한 같은 내용의 디렉터리를 사용합니다.

```sh
python3 restore-native.py --destination historical-copy
python3 stage-native-runtime.py --destination historical-copy --app "Formal App/BAR.app"
"historical-copy/build/run60-recoil-engine-2025.06.24-gcc16.1-final/spring" --version
"historical-copy/build/run60-recoil-engine-2026.06.08/spring" --sync-version
```

첫 번째 명령은 공개 기본값으로 검증된 파일을 복원하며 원래 개발자 정보가 필요하지 않습니다. 시스템 경로는 보관 객체 속의 역할과 경로 구성요소에서 복원합니다. 과거 개발 위치의 진단·소스 표시는 상대경로입니다. 두 번째 명령의 앱 인수에는 보유한 정식 v1.0.3 앱 위치를 지정합니다. 도구가 그 앱의 일반 의존성 18개와 복원한 역사적 라이브러리 9개의 해시를 확인하고 원래 빌드별 그래픽 구성을 준비합니다. 공개 복구 객체에는 정식 앱 의존성 18개가 들어 있지 않습니다. 복원된 전체 폴더를 함께 옮기면 실행 파일은 자기 위치에서 라이브러리를 찾습니다.

`--only`에 보관 경로 또는 디렉터리를 지정하면 일부만 복원할 수 있습니다. 완전한 런타임 배치는 위의 전체 복원을 기준으로 검증했습니다. `--check-only`는 대상에 쓰기 전에 내용을 확인합니다. 재실행 시 내용과 모드가 같은 파일은 재사용하며 기존의 다른 파일이나 심볼릭 링크를 덮어쓰지 않습니다.

원래 역사적 바이트를 복원할 때는 소유자가 별도로 보관하는 비공개 검증 프로필을 사용합니다. 같은 복원 폴더에서 공개 모드와 원본 모드를 혼용하면 충돌 검사가 동작합니다.

```sh
python3 restore-native.py --mode exact --context local-verification.json --destination original-copy
python3 stage-native-runtime.py --mode exact --context local-verification.json --destination original-copy --app "Formal App/BAR.app"
```

원본 모드는 원래 작업공간에서 실행한 경우 현재 홈과 작업공간을 사용합니다. 다른 Mac이나 다른 작업 위치에서는 `--original-home`과 `--original-checkout`으로 원래 값을 지정할 수 있습니다. 프로필에는 역사적 임시 경로의 고유 부분과 원래 바이트 확인에 필요한 값이 있습니다. 개인 위치가 포함되었던 26개 파일의 원본 해시는 이 비공개 프로필로만 검증합니다. 이 중 원본 Mach-O 14개의 코드 서명 페이지 해시는 복원한 바이트에서 다시 계산합니다.

CMake와 Meson 검사기는 정상적인 사용에서도 프로그램별로 정의된 0 이외의 값으로 종료할 수 있습니다. Meson의 pickle은 당시 구성 정보를 설명하는 자료입니다. 이 복구본 전체가 완전한 CMake·Meson 빌드 트리를 제공하지는 않습니다. 과거 엔진과 그래픽 라이브러리에 대한 검증은 CLI 실행, 기본 자료 검사와 저수준 라이브러리 로드 범위입니다. 전체 게임 세션과 다른 기기에서의 성능 검증은 별도입니다.
