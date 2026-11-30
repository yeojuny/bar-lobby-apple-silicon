from bisect import bisect_right
from collections import Counter
from pathlib import Path
import json
import math

root = Path(__file__).resolve().parent
arm = root/'diagnostic-metal3'
receipt_path, = arm.glob('sessions/*/execution-receipt.json')
receipt = json.loads(receipt_path.read_bytes())
assert receipt['status']=='completed-not-promoted' and receipt['gracefulQuit']
outcome = json.loads((arm/'outcome.json').read_bytes())
log_path = Path(receipt['runtimeUUID']['driverLog']['path'])
events = {}
for row in log_path.read_text().splitlines():
    if row.startswith('BARCLEAR '):
        _, tag, timestamp, first, second, third = row.split()
        events.setdefault(tag,[]).append(tuple(map(int,(timestamp,first,second,third))))
benchmark = receipt['benchmark']['benchmark']
context = [{'trackRenderPasses':bool(a),'driverCallsFlushNotify':bool(b),
            'vulkanDriverID':c} for _,a,b,c in events.get('threaded_context',[])]
reasons = []
if outcome['status']!='completed':
    reasons.append(outcome['error'])
if len(events.get('measure_begin',[]))!=1 or len(events.get('measure_end',[]))!=1:
    reasons.append('Native timing markers did not identify both boundaries')
if reasons:
    output = {
        'status':'diagnostic-window-excluded', 'reasons':reasons,
        'receipt':str(receipt_path),'trace':str(log_path),
        'wholeProcessTraceEvents':{key:len(events.get(key,[])) for key in (
            'threaded_context','tc_ring','clear_enqueue','clear_submit',
            'clear_with_explicit_boundary','swap','measure_begin','measure_end')},
        'threadedContexts':context,
        'engineSimulationFrames':benchmark['simulationFrames'],
        'engineElapsedSeconds':benchmark['wallSeconds'],
        'slowFrameCorrelation':None,
        'observationScope':'Observed whole-process diagnostic route counts. No qualified frame-window correlation.',
    }
    with (root/'diagnostic-analysis.json').open('x') as f:
        json.dump(output,f,indent=2)
        f.write('\n')
    print(json.dumps(output))
    raise SystemExit(0)
assert json.loads((arm/'input-window.json').read_bytes())['noInputObserved']
start, = events['measure_begin']
end, = events['measure_end']
lo, hi = start[0], end[0]
duration = (hi-lo)/1e9
assert abs(duration-benchmark['wallSeconds'])<0.1
swaps = sorted((t0,t1) for t1,t0,ok,_ in events['swap'] if ok and lo<=t0<=t1<=hi)
assert len(swaps)>100 and abs(len(swaps)-benchmark['drawFrames'])<=5
assert all(end_a<=start_b for (_,end_a),(start_b,_) in zip(swaps,swaps[1:]))
starts = [t for t,_ in swaps]
deltas = [n-p for p,n in zip(starts,starts[1:])]
ordered = sorted(deltas)
percentile = lambda p: ordered[math.ceil(p*len(ordered))-1]
p95 = percentile(.95)
slow = {i for i,duration_ns in enumerate(deltas) if duration_ns>=p95}
queued = {row[1]:row for row in events.get('clear_enqueue',[])}
assert len(queued)==len(events.get('clear_enqueue',[]))
submissions = {row[1]:row for row in events.get('clear_submit',[])}
assert len(submissions)==len(events.get('clear_submit',[]))
overlap_rows = []
for origin, (enqueue,_,target,flags) in sorted(queued.items()):
    if not lo<=enqueue<hi:
        continue
    assert origin in submissions
    finished,_,started,result = submissions[origin]
    assert origin<=enqueue<=started<=finished and result==0
    overlapped = [i for i in range(len(deltas)) if starts[i]<finished and started<starts[i+1]]
    i = bisect_right(starts,started)-1
    overlap_rows.append({
        'ring':bool(target),'flushFlags':flags,'cpuSubmitMs':(finished-started)/1e6,
        'recordToSubmitMs':(started-origin)/1e6, 'submitStartFrame':i if 0<=i<len(deltas) else None,
        'overlapFrames':overlapped,'overlapSlowFrames':sorted(set(overlapped)&slow),
    })
ring = [row for row in events.get('tc_ring',[]) if lo<=row[0]<hi]
required_boundaries = [row for row in events.get('clear_with_explicit_boundary',[]) if lo<=row[0]<hi]
output = {
    'receipt':str(receipt_path),'trace':str(log_path),'measurementClock':'CLOCK_UPTIME_RAW ns',
    'engineSimulationFrames':benchmark['simulationFrames'],'engineDrawFrames':benchmark['drawFrames'],
    'engineDrawIntervals':benchmark['drawIntervals'],'engineElapsedSeconds':benchmark['wallSeconds'],
    'diagnosticTimingInFPSComparison':False,
    'measuredMarkerSeconds':duration,'swaps':len(swaps),'intervals':len(deltas),
    'swapFrameMs':{'p50':percentile(.50)/1e6,'p95':p95/1e6,'p99':percentile(.99)/1e6,
                   'max':ordered[-1]/1e6},
    'slowFrames':len(slow),'definition':'Swap start-to-start at or above diagnostic p95',
    'threadedContexts':context,
    'halfRingFlushes':len(ring),'halfRingFlipsFromClear':sum(row['ring'] for row in overlap_rows),
    'clearOnlySubmissions':len(overlap_rows),'clearOnlySlowFrameOverlap':sum(bool(r['overlapSlowFrames']) for r in overlap_rows),
    'slowFramesWithClearOverlap':len({i for r in overlap_rows for i in r['overlapSlowFrames']}),
    'clearOnlyRows':overlap_rows,
    'clearAtExplicitBoundary':len(required_boundaries),
    'explicitBoundaryFlags':dict(Counter(row[2] for row in required_boundaries)),
    'observationScope':'zink_flush empty-to-work during pending-clear section, plus actual VkQueueSubmit of that batch. Explicit frame/export boundaries reported separately. No GPU fencing or timing change.',
}
with (root/'diagnostic-analysis.json').open('x') as f:
    json.dump(output,f,indent=2)
    f.write('\n')
print(json.dumps(output))
