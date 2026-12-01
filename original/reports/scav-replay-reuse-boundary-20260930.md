# Scav replay: repeated prefix and checkpoint limits

The current diagnostic runners reconstruct the original simulation from frame zero. Increasing playback speed changes scheduling, not the number of simulation frames. Existing captures preserve the complete checksums and selected scalar inputs so subsequent comparisons and candidate F32 checks reuse files rather than replaying the prefix.

The pinned engine **does have** CREG save/load support: the actual native executable contains the substantive `CCregLoadSaveHandler::SaveGame` and `LoadGame` implementations. However, its normal save is not a qualified exact replay checkpoint for this incident.

`rts/System/LoadSave/CregLoadSaveHandler.cpp:87` collects engine state, COB state, unit-script state, Lua state, projectiles and other handlers. It does not collect `CGameHelper`. `rts/Game/GameHelper.h:265` keeps pending explosion damage in `waitingDamages`, and there is no registered/explicit serializer for this queue in the pinned source. `GameHelper.cpp:62` consumes this queue to call `CUnit::DoDamage`. The actual silo experience-write stacks in this investigation pass through that operation. A save made while these delayed damages are pending would lose an incident-relevant input on reload. No save/load was executed or claimed to preserve checksums.

`rts/Net/GameServer.cpp:403` implements replay skip by reading and sending all intervening demo packets. It still delivers intervening simulation frames. The client-side `CGame::StartSkip` acceleration block at `rts/Game/Game.cpp:2014` is compiled out with a desync comment. This is not an established safe direct seek to frame 89322.

For this unchanged incident binary, retain original-prefix replay for game evidence. Keep each new run purposeful, capture the related narrow inputs together, and reuse actual evidence for source reasoning and standalone scalar regressions. A future engine checkpoint correction/qualification would need its own scope and explicit engine rebuild approval; it was not folded into this investigation.

Source: `artifacts/runtime/run94-chobby-official-20260704-20260924/source`, official incident base `de69361239d8c8b1012dba3f5aa3122954ea4da3`. Native executable SHA256 `2339edaa15d165ffd45fe3c3429ef150958407296906997692c834ae1b1ea0e3`.
