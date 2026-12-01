# BAR macOS 개발 대화 27

## 사용자 1

<〈별도 프로젝트〉_delegation>
  <source_thread_id>〈개인·작업 식별자〉</source_thread_id>
  <input>WIP47 visible runtime evidence is now available; update the WIP47 report, master, HQ, and performance gate, then close this task without Recoil/lobby edits. OpenGL state: state-opengl; lobby lobby-20260719T235731.log; selector requested/selected opengl; Mesa/Zink Vulkan MoltenVK; dualRenderer=false; exact engine version; GameID 〈해시·식별값〉; armcom; logical 1101x668 BUT actual OpenGL custom-layer drawable=1101x668 (cocoaScale=2, drawableScale=1); user QuitAction at sim frame 1161; child exit 0; demo gzip pass SHA 0a932258...c429; infolog SHA bf6dca01...a815; console 397c8f02...f050; lobby 57e29697...9a4f. SDL_GPU state: state-sdlgpu; lobby lobby-20260719T235926.log; selected=sdlgpu api SDL_GPU driver=metal glContext=none translationLayers=none noFallback; GameID same; armcom start position 2048,449.983,2048; camera position 6144,12698.350,12282.658 and focus 6144,449.981,6143.999; logical 1101x668, drawable=2202x1336; user interactions include move/manual-fire/attack and FireBall; shutdown at sim frame 1131, 5070/5070/5070, Lua 4->0, world 125->0, liveResources=0, demo gzip pass SHA d2745be8...fbb8; infolog 03297650...2ef8; console 20d6f9a1...897a; lobby 07e22db2...52de. The lobby was closed before its async child-exit callback, so SDL child exit code is UNOBSERVED; do not claim code 0, only clean internal teardown + Electron session 0. Critical result: runtime identity succeeds but A/B performance is REJECTED because drawable pixels differ 1x vs 2x, present mode remains unproven, workloads materially differ, and OpenGL exact camera telemetry is absent. Root cause candidate from source: common high-DPI window + MacSDL3EGL default BAR_NATIVE_COCOA_DRAWABLE_SCALE=1.0 vs SDL_GPU SDL_GetWindowSizeInPixels=2x; next slice should first test OpenGL with BAR_NATIVE_COCOA_DRAWABLE_SCALE=retina and separately resolve present-mode parity. Also record user confusion: WIP47 app bundle/window title says SDL_GPU even when selector runs OpenGL; classify as cosmetic observability debt, not renderer identity failure.</input>
</〈별도 프로젝트〉_delegation>

## 답변 2

`bar-macos-port`와 `bar-sdlgpu-renderer` 스킬을 다시 적용해 가시 BAR.app 증거, renderer identity, 종료 경계, 성능 유효성을 구분하겠습니다. Recoil·lobby·동결 fixture/state에는 쓰지 않고, 실제 로그와 해시를 재검증한 뒤 WIP47·master·HQ·performance 문서만 갱신합니다.

## 답변 3

두 가시 실행은 성능 표본이 아니라 런타임 정체성·수명주기 증거로만 반영하겠습니다. 지금 원본 상태 디렉터리는 읽기 전용으로 유지하면서 전체 SHA와 로그 표식을 대조하고, 네 문서만 수정한 뒤 문서 diff와 보호 상태를 재검증하겠습니다.

## 사용자 4

<〈별도 프로젝트〉_delegation>
  <source_thread_id>〈개인·작업 식별자〉</source_thread_id>
  <input>시간·범위를 제한한다. 이미 전달된 런타임 사실과 실제 로그 대조만으로 충분하니 subagent 결과를 오래 기다리거나 범위를 확장하지 말고, 지금 네 문서에 직접 patch→diff/보호 상태 검증→final로 닫아라. Recoil/lobby/fixture/state는 절대 수정하지 마라. 특히 제목 혼동은 cosmetic observability debt, GL 1x vs SDL 2x + GL VSync off vs SDL default VSYNC 때문에 timing rejected, SDL child exit code unobserved를 명시하라.</input>
</〈별도 프로젝트〉_delegation>

## 답변 5

런타임 판정은 확정됐습니다: 동일 엔진/fixture의 backend 정체성은 통과했지만, OpenGL 1×·VSync off와 SDL_GPU 2×·기본 VSYNC가 갈려 성능 비교는 거부됩니다. 이제부터 네 문서 외에는 쓰지 않겠습니다.

## 사용자 6

<〈별도 프로젝트〉_delegation>
  <source_thread_id>〈개인·작업 식별자〉</source_thread_id>
  <input>추가 로그 사실을 정확히 반영하라: OpenGL은 초기 logical/drawable 1101x668/1101x668, frame 443에 사용자가 창을 최대화/리사이즈해 logical/drawable 1512x949/1512x949로 변했다. 따라서 고정 drawable 계약은 더더욱 실패다. GL seed VSync=0은 초기 실제 log interval=0 disabled였지만 BAR unsynced 설정이 -1→4→-1로 바꿨고 모든 경우 SDL_GL 요청 실패 후 log상 effective disabled로 fallback했다. SDL_GPU는 여전히 claim 기본 VSYNC이며 config 변경을 적용하는 swapchain call이 없다. 이 사실을 과장 없이 timing rejection에 넣고 이제 문서를 바로 닫아라.</input>
</〈별도 프로젝트〉_delegation>

## 답변 7

문서 패치는 끝났습니다. 마지막 검증은 모순 문구가 남지 않았는지, Recoil/lobby가 clean인지, WIP45·production 보호 해시와 서명이 그대로인지에만 한정하겠습니다.

## 사용자 8

<〈별도 프로젝트〉_delegation>
  <source_thread_id>〈개인·작업 식별자〉</source_thread_id>
  <input>루트가 방금 독립 검증했다: Recoil worktree clean e575d62/tag WIP44, production 4 SHA exact, WIP47 app/asr/plist/engine SHA exact, production과 WIP47 deep/strict codesign 모두 pass, 네 문서 핵심 문구도 대조 완료. 추가 감사나 확장 없이 지금 final로 task를 종료하라.</input>
</〈별도 프로젝트〉_delegation>

## 답변 9

WIP47을 문서화하고 종료했습니다.

결론:

- 동일 e575 엔진·content·GameID·backend 정체성: 통과
- 성능 A/B: 거부
  - OpenGL: 1× drawable, frame 443에서 사용자 리사이즈 후에도 1×, effective VSync disabled
  - SDL_GPU: 2× drawable, claim 기본 VSYNC이나 effective mode 미관측
  - OpenGL 카메라 telemetry 부재 및 workload 불일치
- SDL_GPU child exit code: `UNOBSERVED`; clean internal teardown과 Electron session 0만 기록
- OpenGL 실행 중 SDL_GPU로 보이는 표기: cosmetic observability debt
- 다음 gate: 새 상태에서 `BAR_NATIVE_COCOA_DRAWABLE_SCALE=retina` 검증 후 present-mode·카메라·workload parity를 별도로 확립

수정한 문서는 네 개뿐입니다.

- WIP47 보고서
- Renderer master checklist
- HQ status
- Performance gate

Recoil, lobby, fixture, runtime state는 수정하지 않았습니다. 보호 해시와 deep/strict 서명도 독립 검증 결과 그대로 통과했습니다.
