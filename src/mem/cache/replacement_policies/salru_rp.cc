/**
 * Copyright (c) 2018-2020 Inria
 * All rights reserved.
 *
 * Redistribution and use in source and binary forms, with or without
 * modification, are permitted provided that the following conditions are
 * met: redistributions of source code must retain the above copyright
 * notice, this list of conditions and the following disclaimer;
 * redistributions in binary form must reproduce the above copyright
 * notice, this list of conditions and the following disclaimer in the
 * documentation and/or other materials provided with the distribution;
 * neither the name of the copyright holders nor the names of its
 * contributors may be used to endorse or promote products derived from
 * this software without specific prior written permission.
 *
 * THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS
 * "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
 * LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR
 * A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT
 * OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL,
 * SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT
 * LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE,
 * DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY
 * THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
 * (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
 * OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
 */

#include "mem/cache/replacement_policies/salru_rp.hh" //Rishabh

#include <cassert>
#include <memory>
/* Rishabh Mahanta- needed for CacheBlk::Status / getStatus() so that the
 * victim selection below can take hot/cold/default classification into
 * account. */
#include "mem/cache/cache_blk.hh"
//mod. end


#include "params/SALRURP.hh"
#include "sim/cur_tick.hh"

namespace gem5
{

GEM5_DEPRECATED_NAMESPACE(ReplacementPolicy, replacement_policy);
namespace replacement_policy
{

SALRU::SALRU(const Params &p)
  : Base(p)
{
}

void
SALRU::invalidate(const std::shared_ptr<ReplacementData>& replacement_data)
{
    // Reset last touch timestamp
    std::static_pointer_cast<LRUReplData>(
        replacement_data)->lastTouchTick = Tick(0);
}

void
SALRU::touch(const std::shared_ptr<ReplacementData>& replacement_data) const
{
    // Update last touch timestamp
    std::static_pointer_cast<LRUReplData>(
        replacement_data)->lastTouchTick = curTick();
}

void
SALRU::reset(const std::shared_ptr<ReplacementData>& replacement_data) const
{
    // Set last touch timestamp
    std::static_pointer_cast<LRUReplData>(
        replacement_data)->lastTouchTick = curTick();
}

/*
 * Rishabh Mahanta- Status-aware victim selection.
 *
 * Stock LRU always evicts the candidate with the oldest lastTouchTick.
 * We extend this so that a block's Hot/Cold/Default classification acts
 * as a higher-priority tie-breaker than recency:
 *
 *   - Cold blocks are evicted before Default blocks.
 *   - Default blocks are evicted before Hot blocks.
 *   - A Hot block is only evicted once no Cold or Default candidate
 *     remains, i.e. when every candidate in the set is Hot. In that
 *     case, plain LRU (oldest lastTouchTick) decides among the Hot
 *     candidates, same as stock behavior.
 *
 * Within the same status class, ties are still broken by lastTouchTick,
 * exactly like stock LRU.
 */
namespace {
/** Lower value = evicted first (less "protected" from eviction). */
inline int
protectionLevel(const CacheBlk* blk)
{
    switch (blk->getStatus()) {
      case CacheBlk::Cold:
        return 0;
      case CacheBlk::Default:
        return 1;
      case CacheBlk::Hot:
        return 2;
      default:
        return 1;
    }
}
 
} // anonymous namespace
//mod. end


ReplaceableEntry*
SALRU::getVictim(const ReplacementCandidates& candidates) const
{
    // There must be at least one replacement candidate
    assert(candidates.size() > 0);

    // Visit all candidates to find victim
    ReplaceableEntry* victim = candidates[0];
    for (const auto& candidate : candidates) {
         /* Rishabh Mahanta- compare by status "protection level" first,
         * falling back to the original LRU timestamp comparison when
         * both candidates share the same level. */
        const CacheBlk* candidate_blk =
            static_cast<const CacheBlk*>(candidate);
        const CacheBlk* victim_blk =
            static_cast<const CacheBlk*>(victim);
 
        const int candidate_level = protectionLevel(candidate_blk);
        const int victim_level = protectionLevel(victim_blk);
 
        const Tick candidate_tick = std::static_pointer_cast<LRUReplData>(
                candidate->replacementData)->lastTouchTick;
        const Tick victim_tick = std::static_pointer_cast<LRUReplData>(
                victim->replacementData)->lastTouchTick;
 
        if (candidate_level < victim_level ||
            (candidate_level == victim_level &&
             candidate_tick < victim_tick)) {
            victim = candidate;
        }
        //mod. end

    }

    return victim;
}

std::shared_ptr<ReplacementData>
SALRU::instantiateEntry()
{
    return std::shared_ptr<ReplacementData>(new LRUReplData());
}

} // namespace replacement_policy
} // namespace gem5
