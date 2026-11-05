# 개발 의존성·과거 소스 압축본 추가 정리 — 2026-11-05

사용자가 “좀 더 지울 수 있을 거 같은데?”라고 요청했다. 현재 소스와 정식1.0.3·선택된Small 앱은 유지하면서, 개발 의존성의 펼친 사본과 중복 역사 보관본을 정리했다.

프로젝트 파일 할당량은 이전 정리 완료 시점 **17.93GB → 이번 삭제 후15.79GB**, 약 **2.15GB 감소**했다. 복구용 압축본과 GitHub 보관 준비 과정에서 생긴 로컬Git 객체까지 포함한 수치다. 최종 관리 문서 크기만큼 소폭 달라질 수 있다.

| 정리 대상 | 이전 내용 | 보존·복구 방법 |
| --- | --- | --- |
| 런처 node_modules | 약1.36GB,63,877개 파일·링크 | 모든 내용을 약322MB의 로컬 압축본1개로 보관 |
| 옛 엔진 소스 압축본15개 | 905,441,767bytes | 유지한1.0.3 소스 압축본 + GitHub의188개 고유 변경 파일과 복원 목록, 총약4.95MB |
| 중복 Git 보관본2개 | 220,173,629bytes | 현재 유지 중인Git 저장소의 동일593개·280,419개 객체, 기존 브랜치와 공개GitHub 커밋 |

63,894개 파일·링크와 빈 의존성 디렉터리4,728개를 제거했다. 선택 파일의 논리 크기는2,280,666,056bytes다. 파일별 할당량 합2,491,113,472bytes는 하드링크를 중복 계산할 수 있으므로 프로젝트 전체 감소량과 구분한다.

삭제 직전/직후 전체 볼륨 여유 공간은156,892,495,872→159,396,655,104bytes, **2,504,159,232bytes 증가를 관측**했다. 이는 압축본을 준비한 뒤의 삭제 구간이며, APFS 공유·스냅샷·동시 작업을 분리한 인과적 회수량이 아니다. 작업 시작부터 이 시점까지의 볼륨 변화 전체를 이번 정리에 귀속하지 않는다.

## 무엇을 확인했는가

현재 소스·빌드 정의128,239개 파일의 집계SHA256과 선택 대상 외196,441개 항목의 메타데이터가 삭제 전후 일치했다. 실제 런처HEAD/index/status/diff도 같다. 이후 변경은 이 보고서와 명시된 관리 문서뿐이다. 두 보존 앱은 각각1,194개 항목의 바이트·권한·링크가 이전 보존 목록과 일치했다.

- 정식1.0.3: `artifacts/runtime/healthbar-standalone-1.0.3-20261018/app-builder-output/mac-arm64/BAR.app`
- 선택된Small: `artifacts/runtime/v104-r-small-bundle-candidate-20261021/BAR.app`

node_modules는 Git 추적 파일0개인 무시 디렉터리다. 잠금 파일의 설치 버전과 실제 버전이 일치했지만, 수동으로 넣은ARM64 sevenzip 등을 단순 재설치로 잃지 않도록 전체를 압축했다. Electron 실행 파일, 네이티브 산출물, 의존성Markdown과 수동 수정분도 포함한다. 압축본을 다시 읽어63,877개 파일·링크의 내용·권한·링크 대상을 모두 대조했다. 압축본은 실제 실행 앱과 별개이며, 앱 실행 성능이나 기능을 바꾸지 않는다.

15개 엔진 소스 압축본은 이전 후보·alpha·1.0.0·1.0.1·1.0.2의 배포 소스 제공용이다. 이름이 가리키는 해당 버전의 변경을 버리지 않고, 현재 보관한1.0.3 소스와의 차이로 저장했다.135,978개 과거 항목의 파일 내용·권한·종류·링크를 비교했고, 모든 소스 트리의 복원 결과가 일치했다. 가장 오래된Lobby 트리를 실제로 만들었으며, GitHub에서 익명으로 내려받은 도구로 옛Chobby 트리8,934개 항목도 실제 복원했다. 예전gzip/tar의 컨테이너 바이트·소유자·시각까지 재현하는 보관 방식은 아니다. 현재 소스·도구에서 옛 압축본 이름을 직접 참조하는 항목은 발견되지 않았다. 계산해 만드는 경로 전체를 증명한 것은 아니며, 과거 재현 방법이 그 압축본을 요구하면 새 복원 도구부터 사용한다.

중복Git 보관본은 단순히 커밋 이름만 비교하지 않았다. 각 팩을 검사해 모든593개·280,419개 객체가 유지 중인 해당Git 저장소에 존재하는지 확인했다. 기존 로컬 브랜치가 커밋을 보존하며, 두 커밋은 공개GitHub에서도 읽혔다. 원래 압축된Git 보관본의 비트열은 제거했지만 Git 객체와 이력은 그대로다. 첫 외부 디렉터리 검사에서 발생한 도구 오류 기록과, 해당 저장소 안에서 성공한 재검사 결과를 모두 남겼다.

## 다음 런처 빌드 전 복원

로컬 압축본:
`artifacts/validation/further-slim-20261105/dependencies.tar.gz`

SHA256: `0a64511880bb81d429a228b1879a88f080c554a57aecfa8c14aead2f459b0507`

`sources/bar-lobby`에서 다음과 같이 푼다. 네트워크는 필요 없다.

```sh
tar -xzpf ../../artifacts/validation/further-slim-20261105/dependencies.tar.gz
```

`-p`는 현재 사용자의umask와 관계없이 보관한 권한을 복원한다. 복원한 트리를 그대로 사용할 때 수동 수정분도 돌아온다. 별도로 새 설치를 선택할 수는 있지만, 일반`npm ci`가 이 수동 수정까지 동일하게 복원한다고 가정하지 않는다. 이전 작업에서 제거한 네이티브 중간 파일은 여전히 다시 컴파일해야 한다. 실제 전체 빌드는 수행하지 않았다.

## GitHub 보관과 기록

소스 복구 자료6개/4,949,466bytes를 기존 보관 브랜치에 추가하고, 삭제 전에 모두 익명 다운로드해 바이트를 대조했다. 현재 제품Release/master/Homebrew에는 변경이 없다.

[소스 복원 자료](https://github.com/yeojuny/bar-lobby-apple-silicon/tree/36b2a6f5fb485c61e55e5fd0ab75087207cbd60a/docs/restore-checkpoints/2026-11-05-further-slim), [옛 런처 커밋](https://github.com/yeojuny/bar-lobby-apple-silicon/commit/089777038401b7a7db1da96fa96d643886ef5b2f), [옛 엔진 커밋](https://github.com/yeojuny/RecoilEngine-apple-silicon-/commit/9fdfaad50126a42259c39308a654eef31ea11968).

정확한 선택·복원·공간·비교 결과는 `artifacts/validation/further-slim-20261105/`의 `selection.jsonl.gz`, `dependency-recovery.json`, `source-recovery.json`, `bundle-exact-object-retry-proof.json`, `bundle-retention-refs.json`, `downstream-reference-check.json`, `remote-certification.json`, `nonselected-before.json`, `nonselected-after.json`, `two-apps-verification.json`, `completion.json`에 있다. 사용자 데이터, 다른 프로젝트, 실제Git 저장소·작업 소스·도구체인·최종 런타임 라이브러리는 유지했다. 앱/게임/빌드 실행, 설치, 제품 기능·기본값·자동화 변경은 없다. 완료된 선택을 반복하거나 추가 실행을 예약하지 않는다.
