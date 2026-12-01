# r44 실제 텍스처 캐시 적용 해석

ON 실행의 내부 57초, collector bins `[43,100)`를 원본 receipt에서 다시 합산했다. 텍스처 캐시는 실제로 적용되었지만, 새 Flat invariant 증명은 이 구간에서 적용되지 않았다. 캐시 계수는 작업 빈도이며 CPU 시간이나 GPU 병목 비율이 아니다.

| 관측 항목 | 횟수 | 의미 |
|---|---:|---|
| MAB 텍스처/샘플러 binding 방문·형식상 eligible | 4,820,582 | 관측된 방문은 모두 broad eligibility 통과 |
| 캐시 hit | 2,045,797 (42.44%) | 4,091,594 resource-slot 검증 walk 생략 |
| 캐시 miss | 2,774,785 (57.56%) | 기존 payload/live/retention 경로 수행 |
| Negative memo | 1,813,478 | miss의 65.36%; proof 재획득만 생략 |
| 실제 proof 시도 | 961,307 | ready 682,837 / rejected 278,470 |
| Flat invariant admitted / proof rejected draw | 0 / 510,899 | 이 증명에 따른 변환 제거는 관측되지 않음 |

`directTextureBindings=0`이다. 위 방문은 shader-used MAB texture/sampler binding의 반복 방문이며, 고유 텍스처 수·render attachment 수·GPU 샘플링 횟수가 아니다. hit가 argument-buffer root 재바인딩이나 실제 GPU 텍스처 연산까지 없애는 것도 아니다.

**Negative memo는 이미 의도대로 작동한다.** binding 경로 (project path `build/run66-moltenvk-src-20260903/MoltenVK/MoltenVK/Commands/MVKCommandEncoderState.mm:142`)는 동일 descriptor incarnation/binding/revision의 hit를 먼저 확인한다. proof 실패를 저장한 negative entry에서는 재증명을 하지 않지만, 뒤의 payload 읽기·live lock·submission resource retention은 유지한다. 따라서 181만 회를 “불필요한 재증명”으로 보고 지울 수 없다. 전체 miss 경로는 약 48,680 binding visits/s지만 시간 비용은 미측정이다.

**현재 수치로 heap 원인을 고를 수 없다.** proof 획득 (project path `build/run66-moltenvk-src-20260903/MoltenVK/MoltenVK/Commands/MVKCommandEncoderState.mm:192`)은 첫 실패 후 해당 binding의 추가 proof 수집을 중단한다. live registry (project path `build/run66-moltenvk-src-20260903/MoltenVK/MoltenVK/GPUObjects/MVKDevice.mm:3907`)는 nil/nonlive, identity 없음, parent owner 만료를 같은 빈 proof로 반환할 수 있다. 실패한 대상이 texture인지 sampler인지도 현재 계수에 없다. 이미지 생성 (project path `build/run66-moltenvk-src-20260903/MoltenVK/MoltenVK/GPUObjects/MVKImage.mm:95`)의 import/IOSurface/texel-buffer/alias/heap 선택과 heap admission (project path `build/run66-moltenvk-src-20260903/MoltenVK/MoltenVK/GPUObjects/MVKDeviceMemory.mm:206`)의 backing-buffer·외부 노출·range/overlap 거절은 가능한 원인 목록이지, 이번 게임의 원인별 측정값이 아니다.

**Ready 682,837회는 cache insertion 성공 수가 아니다.** 캐시 (project path `build/run66-moltenvk-src-20260903/MoltenVK/MoltenVK/GPUObjects/MVKMetal4PreparedResource.h:100`)는 revision 변경·proof 만료 때 entry를 지우며, `remember()`는 최대 256 entry 또는 재검사 중 만료 때문에 저장하지 않을 수 있다. 새 recording에서도 캐시를 비운다. 현재 miss 계수는 cold/revision/expiry/capacity를 구분하지 않는다.

다음 작업은 이미 저장된 실제 shader 중 `proofRejected` 사례를 분석하는 것이 우선이다. Flat 증명의 실제 미적용은 확인됐기 때문이다. 텍스처 쪽은 최초 proof 실패의 texture/sampler·nil/nonlive·identity 없음·owner 만료를 기존 검사 지점에서 구분하고, cache miss의 revision/expiry/capacity를 분리한 뒤 개선 대상을 정해야 한다. 새 프레임 관측기나 GPU readback은 필요 없다.

구체적인 후속 후보는 binding별 revision이다. descriptor write (project path `build/run66-moltenvk-src-20260903/MoltenVK/MoltenVK/GPUObjects/MVKDescriptorSet.mm:1370`)와 copy (project path `build/run66-moltenvk-src-20260903/MoltenVK/MoltenVK/GPUObjects/MVKDescriptorSet.mm:1426`)가 현재 set 전체 revision을 갱신하므로 다른 binding의 변경도 캐시를 무효화할 수 있다. 다만 이번 miss 중 그 비율은 알려져 있지 않다. recording 간 캐시를 그대로 유지하거나 ownership 조건을 넓히는 변경은 별도의 retention/residency 증명 없이 제안하지 않는다.

수치·해시·관측 범위 JSON (project path `artifacts/validation/metal4-r44-adoption-20261004/texture-cache-findings.json`)에 원본 receipt와 소스 pin을 기록했다. 소스 변경·빌드·테스트·게임 추가 실행은 없었다. ON FPS 16.84는 이 문서의 성능 개선 근거가 아니다.
