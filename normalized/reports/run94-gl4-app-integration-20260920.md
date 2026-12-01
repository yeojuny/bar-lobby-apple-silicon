# Run94 GL4 후보 앱 통합 — 2026-09-20

상태: **정확한 overlay delta 적용 및 후보 앱 외부 ad-hoc 서명 완료. 게임 수용은 미실시이며 후보는 승격되지 않았다.**

이 기록은 R94-QS-2의 패키징 부분만 다룬다. `bar-macos-port` 지침과 `GL4-CAPABILITY-CONTRACT.md`에 따라 CUS와 Run57 NoGS 경계를 보존했고, bar-chobby의 synced-content 순도·공식 BuildSquare 표현·AA/SS·전체화면·1512×950 안전영역 정책을 바꾸지 않았다. BAR.app, GUI, 게임, GPU, shader compile/warm-up, 성능, simulation desync 및 멀티플레이는 실행하거나 판정하지 않았다.

## 모델 배분과 확인 한계

HQ가 요청한 배분은 **`gpt-5.6-terra + high`**다. 이 작업자는 호스트의 실제 task-model 설정을 읽을 수 없고 모델 설정 변경도 수행하지 않았으므로, 요청된 배분과 실제 적용값을 동일시하지 않는다. 모델 정책 (project path `reports/model-effort-policy-20260908.md`) 및 품질·안전성 로드맵 (project path `reports/run94-gl4-quality-safety-roadmap-20260920.md`)의 다음 자연스러운 단계에서 HQ가 실제 선택값·이유를 별도로 기록한다.

## 적용 결과

- 입력 앱: BAR-run94-bounded-vbo-candidate.app (project path `artifacts/runtime/run94-buildsquare-bounded-recovery-20260920/BAR-run94-bounded-vbo-candidate.app`)
- 통합 후보: BAR-run94-gl4-candidate.app (project path `artifacts/runtime/run94-gl4-remediation-20260920/BAR-run94-gl4-candidate.app`)
- 적용 대상: `Contents/Resources/bundled-assets/macos-luaui-overlays`
- stage: overlay-candidate (project path `artifacts/runtime/run94-gl4-remediation-20260920/overlay-candidate/`)

stage의 `apply-to-overlay.mjs`와 `changes.json` SHA-256을 각각 `3d82fcb1c481fa4543c1e074d058a46861295be0d74feceb3eb3db9d2a0a8f25`, `8d76976a6b6c4f83fba9ba8c0dbda475fa09199d6a897d3d8c34a6ec6898d06d`로 확인했다. `apply`는 자체 preflight를 포함해 한 번만 실행했고 다음 결과를 반환했다.

```text
copied: 20
removed: 2
postimagesVerified: true
recoverableFrom: overlay-candidate/preimage
```

기존 명세상 84개 overlay 파일은 변경 대상이 아니고 두 lane의 공유 payload 경로 48개는 동일하다. 이미 완료된 16개 Lua 구문 검사, 44개 CPU 계약 검사, 2 lane/8 protected delegate 패키징 계약은 재실행하지 않았다. 이는 과거 CPU 증거이며 게임/GPU 수용 증거가 아니다.

## 서명과 한정된 신원 확인

후보 앱의 **외부 bundle만** 명시적 ad-hoc identity `-`로 다시 서명했다. 서명 명령에는 `--deep`를 사용하지 않았고, 허용된 검증에서만 `codesign --verify --deep --strict`를 사용했다. 검증 결과는 `valid on disk` 및 `satisfies its Designated Requirement`이다.

| 항목 | 적용 전 | 적용 후 |
| --- | --- | --- |
| 서명 | ad-hoc | ad-hoc |
| CodeDirectory flags | `0x2(adhoc)` | `0x2(adhoc)` |
| hardened runtime | 없음 | 없음 |
| outer CDHash | `a27c99025e91c391740cffbca30dae8055db5284` | `6a672341da6ed497c269639f353e73360f6a5aca` |

Keychain·인증서 접근은 없었다. Info.plist, bundle ID, ASAR, engine/runtime binary, 사용자 profile·계정, root `BAR.app`, baseline designation, managed source, 입력 앱은 변경하지 않았다. 새 closure 전역 감사도 수행하지 않았다.

제공된 엔진 신원은 통합 후보와 입력 앱에서 서로 일치한다.

| 엔진 경로 | SHA-256 |
| --- | --- |
| `2025.06.24/spring` | `d9241b0d967ef42ec6ee488cd5129e8252d2438d1421d4aa237fe6144cca65ed` |
| `2026.06.08/spring` | `4e438075dade3b71e67108b2334d8df4ba73d65c007a10b3c578ea4ce4be377e` |
| `2026.09.10-0-g694e9df7/spring` | `6a28609d19f6bf7809e18515f4d15c439e3fbe6765b9cdd28fe71754b96c8707` |

이 비교는 번들 내부의 알려진 engine bytes가 유지됐다는 한정된 사실만 보여 준다. 런타임이 선택하는 engine, 실제 loader/cache closure, CUS shader compile·warm-up·렌더링은 아직 확인하지 않았다.

## 복구와 HQ 다음 게이트

overlay만 되돌려야 하면 apply-to-overlay.mjs (project path `artifacts/runtime/run94-gl4-remediation-20260920/overlay-candidate/apply-to-overlay.mjs`)를 이 정확한 후보의 overlay 경로에 `--mode restore`로 실행한다. 도구는 예상 postimage가 맞을 때만 106파일 preimage에서 영향 받은 22개 경로를 복구한다. 신원이 다르면 강제 복구하지 말고 보존된 입력 앱 또는 보호된 Run91 절차로 HQ가 복구한다. 사용자 설정은 변경하지 않았고 HQ 백업은 `${PROJECT_ROOT}/backups/runtime/run94-gl4-remediation-20260920`에 있다.

다음은 HQ 소유의 UI/게임 수용 게이트다. 특히 effective VFS ownership, 실제 CUS material/pass compile과 warm-up, CUS/NoGS 표시, selection·IdleBuilder·Firestate·Decals·Settings·기본 진단 OFF, PIP의 한정된 수정 및 플레이 가능성을 기능별로 확인해야 한다. `Ready`/`Loaded`, 이번 서명 검증, engine hash는 그 수용 기준을 대체하지 않는다.

기계 판독 결과는 app-integration-20260920.json (project path `artifacts/runtime/run94-gl4-remediation-20260920/app-integration-20260920.json`)에 있다.
