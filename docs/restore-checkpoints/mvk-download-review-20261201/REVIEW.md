# MVK 설치본의 공식 다운로드 경로 대조 (2026-12-01)

**결론.** MVK 1.0.3과 선택된 Small에는 공식 BAR CDN을 사용하는 Rapid 전송 설정이 이미 있다. 새로 검토할 변경은 Recoil 기본 자료를 앱 밖에서 준비하고 해시를 검증하는 설치 절차다.

| 확인 항목 | 네이티브 배포 이력 | MVK 설치본과 Small |
|---|---|---|
| Rapid 게임 다운로드 | 1.11.72에서 초기 설치 프로그램에 문자열 `false`로 streamer를 끄는 설정과 공식 검색 URL을 추가. 공식 repo master는 1.11.71에도 지정돼 있었다. 1.11.8·81·82에서도 공식 데이터 준비 방식을 계승 | 로비 다운로드 기본값은 `PRD_RAPID_USE_STREAMER=false`, `PRD_RAPID_REPO_MASTER=https://repos-cdn.beyondallreason.dev/repos.gz`, `PRD_HTTP_SEARCH_URL=https://files-cdn.beyondallreason.dev/find`. Chobby 다운로드와 게임 런처의 다운로드 코드에서도 동일 설정을 확인 |
| 게임 데이터와 기본 자료 | 1.11.71부터 첫 실행에 고정 공식 게임을 내려받고 코드 변경분으로 대상 패키지를 재구성. pool 객체의 크기·MD5·CRC를 검사. Recoil 공식 소스로부터 기본 아카이브 4개와 별도 폰트 자료를 구성하고 멤버별 해시를 확인 | 로비에 공식 pool 초기 다운로드와 Rapid 경로가 있다. 두 엔진에 각각 `springcontent.sdz`, `maphelper.sdz`, `cursors.sdz`, `spring/bitmaps.sdz`를 이미 넣어 배포한다. 네이티브 실험판의 게임 ID와 코드 델타는 MVK용이 아니다 |
| 설치 배포 상태 | 참조한 것은 네이티브의 공개 버전별 변경 기록 | MVK Homebrew cask는 1.0.3을 가리키고 2026-11-28자로 배포 검토 중 비활성화됐다 |

**패키지 확인.** 설치된 1.0.3, 보존한 정식 앱, 선택된 Small의 `app.asar` SHA-256은 모두 `3e723fc2e06664b9caf8e357b25e77c574da4f026e653e002d31bece29174d29`이었다. 아카이브 안의 실제 `.vite/build/main.cjs`에서 기본값과 자식 프로세스 전달 지점 세 곳을 읽었다. 패키지에 포함된 두 downloader에도 세 옵션이 있다. 일반 로비는 설정값을 사용하고 두 보조 경로는 상수를 사용한다. 네이티브 준비기는 상속된 인증서 검사 우회 옵션도 제거한다. MVK 코드의 환경 상속 정책까지 같다는 뜻은 아니다.

**동작 확인.** 설치본의 Lobby 및 Chobby용 `pr-downloader` 각각에 Recoil의 기존 `test_simple_download_ok`, `test_redownload_is_ok`를 실행했다. 두 바이너리 모두 2/2 통과했고 임시 로컬 HTTP 서버에서 개별 `pool/…gz` GET을 관측했다. 테스트마다 임시 쓰기 경로를 사용했다. 공식 CDN을 통한 새 Mac 전체 설치, 실제 TLS 연결, 게임 성능은 이 시험의 측정 대상에서 제외했다.

**통합 판단.** Rapid 전송 설정은 그대로 사용한다. MVK에도 첫 설치 시 기본 자료를 구성하는 방식을 도입하려면 Lobby·Chobby 각각의 Recoil 리비전과 멤버 목록을 고정하고 신규 설치, 기존 설치, 중단 후 재개를 검증해야 한다. 이 검토에서는 설치 파일과 배포 상태를 변경하지 않았다.

- [네이티브 1.11.71 첫 설치](https://github.com/yeojuny/BAR-Metal4/releases/tag/v1.11.71) · [1.11.72 수정 diff](https://github.com/yeojuny/BAR-Metal4/compare/v1.11.71...v1.11.72) · [기본 자료 준비 코드](https://github.com/yeojuny/BAR-Metal4/blob/8b77ba200a39d8c8055ff8aff4ffb864a5cfe0f5/distribution/official-content-recipe/prepare-official-engine-base.pl)
- [MVK 1.0.3 공식 전송 설정](https://github.com/yeojuny/bar-lobby-apple-silicon/blob/e213e890559210e135dccab5342de55b9e1a7c08/src/main/json/model/config.ts#L19-L22) · [로비 다운로드](https://github.com/yeojuny/bar-lobby-apple-silicon/blob/e213e890559210e135dccab5342de55b9e1a7c08/src/main/content/pr-downloader.ts#L93-L96) · [Chobby](https://github.com/yeojuny/bar-lobby-apple-silicon/blob/e213e890559210e135dccab5342de55b9e1a7c08/src/main/game/chobby-launcher-loopback.ts#L550-L560) · [cask 기록](https://github.com/yeojuny/homebrew-bar/blob/e81dc49dd46e2b167afe5a386957525d84e582ed/Casks/bar-apple-silicon.rb)
