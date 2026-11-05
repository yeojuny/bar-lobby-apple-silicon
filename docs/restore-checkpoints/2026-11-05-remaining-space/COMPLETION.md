# 남은15.79GB 분석과 추가 정리 — 2026-11-05

현재 사용하는 소스와 두 앱을 유지하면서 더 줄여 달라는 요청에 따라, 과거 소스 사본·중복 도구·이미 공개한 배포 파일을 추가 정리했다. 프로젝트 할당량은 **15.79GB → 약12.17GB**, **약3.62GB 감소**했다. 복원 보관본을 새로 만든 비용과 공유 파일의 중복 제거를 포함한 프로젝트 전체 수치다.

## 무엇이 차지하고 있었나

정리 전에는 build5.45GB, 소스/Git3.71GB, 보존 앱2개1.14GB, 앱 밖의artifacts4.64GB, 기타약0.85GB였다. `build`에는 빌드 결과뿐 아니라 여러 시대의 소스 전체 사본과 Git 데이터베이스가 있었다. 앱 두 개 자체가 대부분의 공간을 차지하는 상태는 아니었다.

추가 정리 후 구성은 다음과 같다. 하드링크는 한 번 계산하고, 공유Git 팩은 소스/Git 쪽으로 분류했다. 파일별 집계와du전체의 작은 차이는 마지막 항목에 포함했다.

| 남은 항목 | 약GB | 실제 내용 |
| --- | ---: | --- |
| 유지한 앱2개 |1.14|정식1.0.3, 선택된Small 후보 |
| sources의 소스·Git 저장소 |2.82|현재 런처·엔진·콘텐츠 소스와 Git 이력·하위모듈 |
| build의 소스·의존성·빌드 정의 |3.03|현행Recoil/Mesa/MoltenVK/SDL 등, 비교 입력, 남긴 최종 라이브러리와 빌드 설정 |
| 앱 외 개발·보관 자료 |4.32|소스 원본·패키징 입력약2.32GB, 컴파일러약0.68GB, 개발 의존성322MB·과거 소스680MB 등 |
| 기타·집계 차이 |0.86|Node 도구, 참조 소스, 압축 보관 자료, 사용자 백업, Markdown과 도구 |

680MB는 과거 수정 소스와 Git 자료를 복원하는 데이터다. 단순 실행 로그가 아니다. 그 밖의 약494MB 공유Git 팩은 현재 Git 저장소와 같은 파일 내용을 한 번만 저장하며, 표에서 중복 가산하지 않는다. 개별 폴더에 따로du를 실행한 결과는 하드링크를 어느 폴더에 먼저 귀속했는지에 따라 이 표와 다를 수 있다.

## 이번에 줄인 것

| 대상 | 처리 |
| --- | --- |
| Run54 소스2개, Run60 소스2개, 옛Run94 동기화 비교 소스2개 및 옛Git 작업자료3개 |약2.99GB의 펼친 사본을 제거. 추가 보관 압축본약680MB, 기존Git과 같은27팩/494,369,999bytes는 별도 보관 이름으로 하드링크 공유 |
| 1.0.3 배포용DMG·ZIP·소스 압축본 |843,448,835bytes의 로컬 사본 제거. GitHub에서 세 파일을 실제로 전부 다시 내려받고 크기·SHA256이 일치한 뒤 실행 |
| Node 설치 도구 중복 |중복4676개 항목을 제거하고 기존 정본으로 상대 심볼릭 링크. 실행·패키지 내용·권한·링크가 모두 같았고 정본에만 Finder의.DS_Store가 하나 더 있었음 |
| GCC 설치 압축본 중복 |163,782,922bytes의 같은 압축본을 상대 심볼릭 링크로 통합 |
| Electron 다운로드ZIP 캐시 |130,455,620bytes 제거.273개 파일·링크가 앞서 남긴 의존성 복구 압축본과 일치함을 확인 |

선택한63,261개 항목을 제거하거나 경로 별칭으로 바꿨고, 빈 디렉터리7,534개를 제거했다. 선택 파일 논리 크기는4,162,071,606bytes, 파일별 할당량 합은4,315,078,656bytes다. 이 수치는 복구본 준비 전부터의 프로젝트 순감소량과 구분한다.

삭제 구간 전체 볼륨 여유 공간은174,351,597,568→178,694,647,808bytes로4,343,050,240bytes 증가를 관측했다. APFS 공유·스냅샷·동시 작업을 분리한 인과적 회수량은 아니다. 복구본 준비는 이 구간 전에 수행했다.

## 소스와 이력을 어떻게 보존했는가

옛 소스와 Git 자료의59,451개 파일·링크를 목록화하고24,397개 고유 내용을 검증했다. 모든 항목의 파일 내용·권한·링크 대상과 복원용mtime을 저장했다.869개Markdown과 현재LuaVAO 검사 도구가 직접 읽는 작은원본2개는 제자리에 유지했다. 과거 전체 빌드나 진단 방법이 이 옛 소스 폴더를 요구하면 먼저 복원해야 한다.

초기 점검에서Git이 옛 작업폴더3개를 정리 가능하다고 표시했지만, 옮겨진Run60 소스의.git 연결이 남아 있었다. 폴더가 없다는 이유만으로Git을 넓게prune하지 않았다. 해당 소스와 연결된Git 자료를 함께 보관한 다음, 정확한 파일 목록에 한해서만 처리했다. 복구는 당시 파일 상태를 되돌리는 것이며, 원래 이동 경로의 불일치 자체를 수리한 것은 아니다.

공유한 것은 내용 주소로 식별되는 불변Git.pack 파일27개뿐이다. 편집하는 소스는 하드링크로 연결하지 않았다. 복구 자료 쪽에도 별도 하드링크 이름이 있으므로 일반Git GC가 저장소 쪽 경로를unlink해도 복구용 파일은 남는다. 보관 폴더의 압축본·목록·shared-git-pack-objects는 한 묶음으로 유지한다. 이 과거Git 설정·자료는 로컬 보관이며 GitHub에 새로 올리지 않았다.

최종 저장 형태로 옛Run60 소스8,243개, 옛Run54 Recoil 소스/Git9,847개, 옛작업Git 자료398개를 실제 복원해 파일 내용·권한·링크를 대조했다. 앞서 옛Mesa 소스/Git12,895개 실제 복원도 통과했다. 다른 항목은 모든 고유 데이터 해시와 목록 참조를 대조했다. 전체 빌드나 게임 실행 검증은 수행하지 않았다.

## 현재 제품 보호 결과

선택 대상 외133,223개 항목의 비교 메타데이터와 현재 소스·빌드 정의78,829개 파일의 집계SHA256이 정리 전후 일치했다. 비교 메타데이터는 종류·모드·크기·mtime·링크 대상이며, 공유를 위해 의도적으로 바꾼하드링크 수/ctime은 동일하다고 주장하지 않는다. 이후 변경은 완료 보고서와 지정 관리 문서다.

실제 런처HEAD/index/status/diff는 그대로다. 원래Recoil·콘텐츠 저장소의HEAD/index/status/diff/refs도 그대로다. 현재 소스와 주Git 객체 데이터베이스는 유지했다. Lobby `build/run91-recoil-src-694e9df7`, Chobby `artifacts/runtime/run94-chobby-official-20260704-20260924/source`, Mesa/MoltenVK/Loader의run66 소스 등 현행 제품 경로는 삭제 대상이 아니다.

보존 앱 두 개는 각각1,194개 항목의 바이트·권한·링크가 이전 기준 목록과 정확히 일치했다.

- `artifacts/runtime/healthbar-standalone-1.0.3-20261018/app-builder-output/mac-arm64/BAR.app`
- `artifacts/runtime/v104-r-small-bundle-candidate-20261021/BAR.app`

## 복원 방법과 다음 작업의 영향

현재 런처 개발 의존성은 앞선 정리 때 만든322MB 압축본에 있다. 다음 런처 빌드 전에 `sources/bar-lobby`에서 다음 명령으로 복원한다.

```sh
tar -xzpf ../../artifacts/validation/further-slim-20261105/dependencies.tar.gz
```

과거 소스·Git 전체를 원래 프로젝트 안으로 복원하려면 프로젝트 루트에서 다음을 사용한다. 기존 파일이 보관본과 다르면 덮어쓰지 않는다. 새 디렉터리를 대상으로 먼저 복원해 살펴볼 수도 있다.

```sh
python3 artifacts/validation/remaining-space-20261105/restore-trees.py --all --destination .
```

일부만 필요하면 `--list`와 `--root <표시된경로>`를 사용한다. Run60의Git 작업에는 해당Git 자료도 함께 복원한다. 보관 압축본SHA256은 `2060a2da9787dbf3886c0e69f3248ebb903a40434129cadb37e21f25fe15d328`, 목록SHA256은 `b934cb8f0da91b6df67613f80774cbc5e14ee88316528a501702dadad3fde819`다.27개 공유 팩도 복원 도구가 각SHA256으로 검사한다.

앞선 정리에서 로컬 유지라고 설명한 `BAR-1.0.3-sources.tar.gz`는 이제 공개GitHub에 보관한다. 이전 엔진 소스 차이 복원 도구를 사용하기 전에 다음 명령으로 정확한 원본을 먼저 내려받는다.

```sh
python3 artifacts/validation/remaining-space-20261105/restore-release-assets.py --name BAR-1.0.3-sources.tar.gz
```

[공개1.0.3 배포 파일](https://github.com/yeojuny/bar-lobby-apple-silicon/releases/tag/v1.0.3)은 수정하지 않았다. DMG·ZIP도 같은 도구에 해당 파일 이름을 지정해 복원할 수 있다. 공개 파일이 실제로 다시 내려오는 것을 확인하기 전에는 로컬 사본을 제거하지 않았다. 첫 요청의HTTP504는 캐시 우회 재시도로 해결했고, 최종 세 파일 전체 해시 검사가 모두 통과했다.

Ninja 자동 생성 대상으로 확인된큰Mesa .c 파일2개/101,335,581bytes는 기록된Python3.12 경로가 현재 없어 유지했다. 다른 실행도구를 임의로 끼우거나 현재 빌드를 바꾸지 않았다. 앞선 작업에서 제거한 네이티브 중간 파일은 다음 빌드에서 다시 생성해야 한다.

앱/게임/제품 빌드 실행, 설치, 제품 코드·기능·기본값·Release/master/Homebrew·자동화 변경은 없다. 사용자 데이터와 다른 프로젝트도 건드리지 않았다. 완료 선택은 재실행하지 않으며 추가 실행을 예약하지 않는다.

정확한 자료: `artifacts/validation/remaining-space-20261105/`의 `completion.json`, `remaining-breakdown.json`, `selection.jsonl.gz`, `historical-tree-recovery.json`, `historical-tree-catalog.json.gz`, `historical-tree-objects.zip`, `shared-git-pack-objects/`, `actual-restore-verification-final.json`, `release-recovery.json`, `aliases.json`, `nonselected-before.json`, `nonselected-after.json`, `two-apps-verification.json`, `other-source-repositories-after.json`.
