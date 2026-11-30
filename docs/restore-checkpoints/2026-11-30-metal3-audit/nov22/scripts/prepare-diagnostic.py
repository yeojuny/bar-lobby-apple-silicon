from pathlib import Path
import subprocess
import shutil
import os

area = Path(__file__).resolve().parent
root = area.parents[2]
source = root/'build/run66-mesa-src-20260903'
scratch = area/'mesa-diagnostic'
scratch.mkdir()
tree = scratch/'mesa'
subprocess.run(['/bin/cp','-cR',str(source),str(tree)],check=True)

header = r'''#ifndef BAR_CLEAR_TRACE_H
#define BAR_CLEAR_TRACE_H
#include <stdint.h>
#include <inttypes.h>
#include <stdio.h>
#include <time.h>
#include <unistd.h>

extern _Thread_local unsigned bar_clear_tc_ring;

static inline uint64_t
bar_clear_clock(void)
{
   return clock_gettime_nsec_np(CLOCK_UPTIME_RAW);
}

static inline void
bar_clear_trace(const char *event, uint64_t t, uint64_t a, uint64_t b, uint64_t c)
{
   char line[192];
   int n = snprintf(line, sizeof(line), "BARCLEAR %s %" PRIu64 " %" PRIu64 " %" PRIu64 " %" PRIu64 "\n",
                    event, t, a, b, c);
   if (n > 0 && (size_t)n < sizeof(line))
      (void)write(STDERR_FILENO, line, n);
}
#endif
'''
(tree/'src/util/bar_clear_trace.h').write_text(header)

def edit(rel, pairs):
    p = tree/rel
    original = p.read_text()
    text = original
    for search, replacement in pairs:
        assert text.count(search)==1, (rel, search)
        text = text.replace(search,replacement)
    assert text!=original
    p.write_text(text)


def include(rel, pairs):
    edit(rel,pairs)
    p = tree/rel
    text = p.read_text()
    i = text.index('#include')
    p.write_text(text[:i]+'#include "util/bar_clear_trace.h"\n'+text[i:])


include('src/gallium/auxiliary/util/u_threaded_context.c', [
    ('static void\ntc_batch_flush(', '_Thread_local unsigned bar_clear_tc_ring;\n\nstatic void\ntc_batch_flush('),
    ('      if (batch->buffer_list_index % half_ring == half_ring - 1)\n         pipe->flush(pipe, NULL, PIPE_FLUSH_ASYNC);',
     '''      if (batch->buffer_list_index % half_ring == half_ring - 1) {
         ++bar_clear_tc_ring;
         pipe->flush(pipe, NULL, PIPE_FLUSH_ASYNC);
         --bar_clear_tc_ring;
      }'''),
])
edit('src/gallium/drivers/zink/zink_types.h',[
    ('struct zink_batch_state {','struct zink_batch_state {\n   uint64_t bar_clear_origin_ns;'),
])
include('src/gallium/drivers/zink/zink_context.c', [
    ('   /* triggering clears will force state->has_work */',
     '''   struct zink_batch_state *bar_entry_state = ctx->bs;
   bool bar_work_before_clear = ctx->bs->has_work || ctx->bs->has_reordered_work || ctx->bs->has_unsync;
   bool bar_pending = !deferred && ctx->clears_enabled;
   uint64_t bar_start = bar_pending && !bar_work_before_clear ? bar_clear_clock() : 0;
   if (bar_clear_tc_ring)
      bar_clear_trace("tc_ring", bar_clear_clock(), bar_pending, bar_work_before_clear, flags);

   /* triggering clears will force state->has_work */'''),
    ('   if (flags & PIPE_FLUSH_END_OF_FRAME) {',
     '''   bool bar_new_work = bar_start && ctx->bs == bar_entry_state &&
                       (ctx->bs->has_work || ctx->bs->has_reordered_work || ctx->bs->has_unsync);
   if (flags & PIPE_FLUSH_END_OF_FRAME) {'''),
    ('      else\n         flush_batch(ctx, false, flags & PIPE_FLUSH_ASYNC);',
     '''      else {
         if (bar_new_work && !(flags & (PIPE_FLUSH_END_OF_FRAME | PIPE_FLUSH_FENCE_FD))) {
            bs->bar_clear_origin_ns = bar_start;
            bar_clear_trace("clear_enqueue", bar_clear_clock(), bar_start, bar_clear_tc_ring != 0, flags);
         } else if (bar_new_work) {
            bar_clear_trace("clear_with_explicit_boundary", bar_clear_clock(), bar_start, flags, 0);
         }
         flush_batch(ctx, false, flags & PIPE_FLUSH_ASYNC);
      }'''),
    ('      ctx->track_renderpasses = screen->driver_workarounds.track_renderpasses;',
     '''      ctx->track_renderpasses = screen->driver_workarounds.track_renderpasses;
      bar_clear_trace("threaded_context", bar_clear_clock(), ctx->track_renderpasses,
                      !screen->driver_workarounds.track_renderpasses, zink_driverid(screen));'''),
])
include('src/gallium/drivers/zink/zink_batch.c', [
    ('   simple_mtx_lock(screen->queue_lock);\n   VRAM_ALLOC_LOOP(result,\n      VKSCR(QueueSubmit)(screen->queue, num_si, submit, VK_NULL_HANDLE),',
     '''   simple_mtx_lock(screen->queue_lock);
   uint64_t bar_origin = bs->bar_clear_origin_ns;
   bs->bar_clear_origin_ns = 0;
   uint64_t bar_submit_start = bar_origin ? bar_clear_clock() : 0;
   VRAM_ALLOC_LOOP(result,
      VKSCR(QueueSubmit)(screen->queue, num_si, submit, VK_NULL_HANDLE),'''),
    ('   simple_mtx_unlock(screen->queue_lock);\n\n   unsigned i = 0;',
     '''   simple_mtx_unlock(screen->queue_lock);
   if (bar_origin)
      bar_clear_trace("clear_submit", bar_clear_clock(), bar_origin, bar_submit_start, result);

   unsigned i = 0;'''),
    ('reset_batch_state_internal(struct zink_screen *screen, struct zink_batch_state *bs)\n{',
     '''reset_batch_state_internal(struct zink_screen *screen, struct zink_batch_state *bs)
{
   bs->bar_clear_origin_ns = 0;'''),
])
include('src/mesa/main/debug_output.c',[
    ('   struct gl_debug_message *emptySlot;\n\n   if (_mesa_is_desktop_gl(ctx))',
     '''   struct gl_debug_message *emptySlot;

   if (source == GL_DEBUG_SOURCE_APPLICATION && (id == 26112201 || id == 26112202))
      bar_clear_trace(id == 26112201 ? "measure_begin" : "measure_end", bar_clear_clock(), 0, 0, 0);

   if (_mesa_is_desktop_gl(ctx))'''),
])
include('src/egl/main/eglapi.c',[
    ('eglSwapBuffers(EGLDisplay dpy, EGLSurface surface)\n{',
     '''eglSwapBuffers(EGLDisplay dpy, EGLSurface surface)
{
   uint64_t bar_swap_start = bar_clear_clock();'''),
    ('      ret = disp->Driver->SwapBuffers(disp, surf);\n   }',
     '''      ret = disp->Driver->SwapBuffers(disp, surf);
   }
   bar_clear_trace("swap", bar_clear_clock(), bar_swap_start, ret, 0);'''),
])
controller = (area/'recovery/controller.lua').read_text()
controller = controller.replace('  benchmark.stopped=true\n  benchmark.profilerFinish',
    "  if benchmark.measuring then gl.PushDebugGroup(26112202, 'bar-clear-end');gl.PopDebugGroup() end\n"
    '  benchmark.stopped=true\n  benchmark.profilerFinish')
controller = controller.replace("benchmark.samples={};benchmark.lastDraw=nil;benchmark.measuring=true;note='benchmark-running'",
    "gl.PushDebugGroup(26112201, 'bar-clear-begin');gl.PopDebugGroup()\n"
    "      benchmark.samples={};benchmark.lastDraw=nil;benchmark.measuring=true;note='benchmark-running'")
assert all(f'gl.PushDebugGroup({i},' in controller for i in [26112201,26112202])
(scratch/'controller.lua').write_text(controller)
app = root/'artifacts/runtime/v104-r-small-bundle-candidate-20261021/BAR.app'
mvk = app/'Contents/Resources/bundled-assets/runtime/moltenvk-pr2746'
build = scratch/'build'
cmd = ['/opt/homebrew/bin/meson','setup',str(build),str(tree),'--buildtype=release',
       '--prefix='+str(scratch/'install'),'--libdir=lib',
       '-Dplatforms=macos','-Dgallium-drivers=zink','-Dvulkan-drivers=','-Dglx=disabled','-Degl=enabled',
       '-Dgles1=disabled','-Dgles2=disabled','-Dllvm=disabled','-Dshared-llvm=disabled','-Dgbm=disabled',
       '-Dxmlconfig=disabled','-Dzstd=disabled','-Dzlib=enabled','-Dbuild-tests=false','-Dtools=',
       '-Dmoltenvk-dir='+str(mvk),'-Dvulkan-loader-rpath=@loader_path/../../vulkan-loader/lib']
env = os.environ.copy()
env.update(PATH='/opt/anaconda3/bin:/opt/homebrew/opt/bison/bin:'+env['PATH'],
           MESA_GIT_SHA1_OVERRIDE='45019c28811991cc02f87f0360235b8e4c369155',
           MACOSX_DEPLOYMENT_TARGET='27.0')
with (scratch/'configure.log').open('x') as log:
    subprocess.run(cmd,env=env,stdout=log,stderr=subprocess.STDOUT,check=True)
with (scratch/'compile.log').open('x') as log:
    subprocess.run(['/opt/homebrew/bin/ninja','-C',str(build),'-j','10',
                    'src/egl/libEGL.1.dylib','src/gallium/targets/dri/libgallium-26.3.0-devel.dylib'],
                   env=env,stdout=log,stderr=subprocess.STDOUT,check=True)
