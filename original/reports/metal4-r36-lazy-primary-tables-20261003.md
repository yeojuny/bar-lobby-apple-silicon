# r36: primary argument table 지연 준비

기존 native 경로는 모든 Vulkan command recording 시작 때 Vertex/Fragment/Compute primary table 묶음을 빌렸다. r36은 실제 일반 draw 또는 dispatch 준비 시 처음 한 번만 빌린다. transfer-only나 내부 helper만 사용하는 recording에서는 해당 준비·초기화를 생략한다. 이미 존재하는 table pool을 새 성과로 계산하지 않는다.

`MVKCommandEncoder::encode`는 매 recording의 primary 포인터를 null로 시작한다. `prepareMetal4Draw`와 `prepareMetal4ComputeDispatch`는 자원 setter 앞에서 `ensureMetal4ArgumentTables`의 성공을 확인한다. 이후 DrawID와 zero-divisor vertex binding도 이 성공 경로 안에 있다. lease 소유권은 기존 submission에 남고, GPU 완료 전 재사용·반환하지 않는다. helper의 compute-only 표는 별도로 유지한다. 실패하면 기존 encoding-failure 경로로 draw/dispatch를 중지한다.

독립 검토는 모든 getter 사용 경로를 확인해 blocker를 발견하지 않았다. 기존 source pool/lifetime 정책을 유지하며, 동시 recording 간 공유나 더 넓은 재사용은 추가하지 않았다.

GPU 검증은 [25항목 suite](../artifacts/validation/metal4-vulkan-integration-20261002/full25-r36/receipt.json)와 [argument-buffer/비동기 제출 변형](../artifacts/validation/metal4-vulkan-integration-20261002/full25-r36-mab1-async/receipt.json)에서 통과했다. 새 항목은 한 queue/pool에서 transfer → compute+helper → texture render → transfer를 두 번 반복하고 각 단계의 실제 출력과 guard를 읽는다. 이 검사는 초기화·pool 재사용 정확성을 확인하며, table 생략 횟수나 CPU 절감 시간을 측정하지 않는다. 실제 성능은 별도 Lobby 비교 결과를 따른다.

변경 파일과 SHA-256:

- `Commands/MVKCommandBuffer.h`: `ab8790edb85d4e16676022908fc337da8fd33223b0f8bb0403cd0fa9b9dd25dc`
- `Commands/MVKCommandBuffer.mm`: `3412e446e9661446973160a78611a580e4b89163b8429c07b4dbccd53c9108c5`
- `Commands/MVKCommandEncoderState.mm`: `c531d580e962a92dc9bc93853090acf8f996366e5c239dc39ddf404f1d3fa292`

fixture: `tools/tests/metal4-vulkan-integration.mm`, SHA-256 `e070473474fb057449d0d2798f2ca2bed560207bffde7a6e8849be2f06032f74`.
