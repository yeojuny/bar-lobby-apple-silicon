# Old Lobby 再촬영 이후: component 통제 우선순위

기존 canonical Lobby 재촬영1790986709646에서도 두 지정 지점의 어두운 RGB가 재현됐다는 상위 결과를 반영한다. 단순 transient-only 가설의 순위를 내린다. 실제 새 GPU 실행이나 빌드는 하지 않았다.

1. **Mesa component 먼저**: 다른 새 Run95 구성은 고정하고 기존 Mesa EGL+Gallium을 한 묶음으로 비교하면 영향층을 좁힐 수 있다. 이것은 수정/승인 제안이 아니라 root 소유의 제한된 비교 제안이다. 새 Mesa 공통 `17d6f7`이 state preparation을 draw 호출 안으로 이동했으며, native LOS combiner의 `glBegin(GL_QUADS)`가 사용하는 immediate VBO→DrawGalliumMultiMode 경로도 변경됐다. !44707은 이 새 체계의 중복 prepare/index bounds 보정이다. 잘못된 state를 확인한 것은 아니지만 실제 소비 경로 접점이 명확하다. NIR !43440도 shader compile 공통 경로이므로 Mesa component 결과 후에만 세부 분리가 의미 있다.
2. **MoltenVK+동반 SPIRV-Cross 묶음 다음**: Mesa 통제 결과가 안 바뀌면 동일 Mesa 아래 이 component를 비교한다. shader MSL 생성·Metal attachment/blend/storage·resolve가 공통 접점이다. 두 컴파일러/라이브러리 입력을 임의로 뒤섞는 비교는 피한다.
3. **Loader/SDL**은 이미지 내부 fog 값의 직접 producer가 아니므로 현재 소스 증거에서 우선순위가 낮다. 단 feature query/context/sRGB surface 차이를 확인한 것은 아니므로 영구 배제는 아니다.

fresh 공식 GitLab diff 5개(완전 응답, collapsed/too_large=false)를 `mesa-path-diffs.json`과 각 commit JSON에 저장했다:

- `17d6f7cc7f5166b0bba2f67183f40a547a7768a7`: `vbo_exec_vtx_flush`의 준비를 `st_draw_gallium_multimode` 등으로 이동. native 즉시 모드 quad에 적용 가능한 경로.
- `aa97db4315a1dabafb7c1e14d7335b60048223e2`: advanced blend native mode bitmask. source상 `_AdvancedBlendMode != NONE`인 분기가 대상이며 평범한 SRC_ALPHA/ONE_MINUS_SRC_ALPHA fog blend를 바꾸는 직접 조건은 확인되지 않았다.
- `de0170c6c8dcf83b1b5bd0fb5d68c41053b1d588`: GL_RGBA8 **texture buffer** format 변경. native R16/R8 및 RGBA8 FBO와 다른 대상이다.
- `933c11a63e7e091eeed49d9806f2f87b2fe214e4`: Zink의 line rasterization 타입/enum promoted alias. 안개 대각선은 GL line primitive가 아니라 fullscreen triangle shader이므로 직접 line-rasterization 수정 대상이 아니다.
- `75cbbccc60bc46df99b127fc4f797e6e55b2441c`: 명시적 `lower_txl_mag_switchover` opt-in 및 txl 대상. 통합 source의 설정자는 etnaviv/freedreno뿐이고 Zink가 아니다. LOS texture2D mip 동작 변경의 직접 근거로 삼을 수 없다.

4 retained 패치는 old/new 양쪽에 보존됐다. 그것이 새 upstream과 상호작용할 수는 있지만 기존 patch 자체를 신규 원인으로 이중계상하지 않는다. !38708은 CPU RGBA/BGRA byte 교환으로 native R16 LOS upload/GPU 누적과 직접 맞지 않는다.

## sin 난수·평탄부 사고실험

선택433 engine infoLOS shader에서 4tap의 groundLOS/airLOS/radar/jam가 모두 0이면 표본 위치가 달라도 0의 평균은 0이다. 결과는 `alwaysColor`, 기본 fog .4×opacity .66=.264다. 따라서 이 조건을 만족하는 평탄부의 RGB7 차이를 **MSL sin 난수 정밀도 하나만으로 직접 설명할 수 없다**. 실제 지정 지점이 그 조건인지 texture 내용은 관측하지 않았다.

Fog Diagonal Lines의 별도 노이즈는 sin이 아니라 `fract/hash21`이고 phase는 timeInfo.x=gameFrame이다. 이 shader 전체의 수치 변환이나 depth→world 복원 변화는 별도 후보지만, 현재 잘못된 값/명령을 확인하지 못했다.

RGB10 누적에 이상적인 round-to-nearest를 가정하면 alpha .03에서 한 채널의 반-LSB/alpha는 `(0.5/1023)/.03 ≈ .01629`다. 누적의 양자화 고정 구간이 있을 수 있다는 수치 상한 사고실험이지 실제 GPU rounding 규칙이나 이번 RGB 차이를 입증한 계산이 아니다. 최종 terrain multiplication·색공간·overlay 값이 없어 이를 화면 7/255로 바로 환산할 수 없다.

결론: **stack×engine/context 상호작용을 대상으로 Mesa 한 component 통제를 우선**한다. 아직 Mesa 결함 확정, MVK 결함 배제, fog 변화 허용 판정은 아니다.
