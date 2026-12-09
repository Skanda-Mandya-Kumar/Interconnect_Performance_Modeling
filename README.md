# Trace-Driven Interconnect Performance Modeling

## Motivation
While exploring CPU memory systems and AI accelerators, I kept coming back to a question: even if compute is fast, how do we know that the fabric feeding it is fast enough? I wanted to approach this from the architect's perspective, starting with communication traces rather than choosing a link width arbitrarily.

## Problem statement
Average bandwidth hides bursts, response traffic and contention. A useful link specification must account for directional wire traffic, transaction mix, outstanding requests, ordering constraints and tail latency. This project explores those tradeoffs using reproducible trace replay rather than claiming that a theoretical peak bandwidth guarantees performance.

## Architecture
```mermaid
flowchart LR
 A[Workload CSV] --> B[Trace characterization]
 A --> C[Request response replay]
 B --> D[Candidate link parameters]
 D --> C
 C --> E[Latency and throughput metrics]
 E --> F[Constraint screening]
 F --> G[Link specification]
```
Protocol-independent educational transaction model, not a compliant AXI/CHI implementation.

## What the tool actually does
| Stage | Implementation |
|---|---|
| Trace input | Validated CSV, unique transaction IDs, nanosecond units |
| Traffic analysis | Directional offered wire bytes, mean and windowed peak/P99 bandwidth, transaction mix |
| Replay | Independent directed links, packet serialization, propagation, destination service, source credits, bounded admission queue |
| Ordering | Strict source order, per-source/domain order, relaxed order, source barriers |
| Arbitration | FIFO, priority, earliest deadline among eligible admissions |
| Specification | Python parameter sweep, latency/throughput/deadline screening, lowest sampled cost proxy |
## Quick start
Requires Python 3.10+, CMake 3.16+, C++17 compiler. No Python dependencies.
```sh
git clone https://github.com/Skanda-Mandya-Kumar/Interconnect_Performance_Modeling.git
cd Interconnect_Performance_Modeling
python3 python/main.py workloads/example.csv --window 100 --target 250 --sweep
python3 python/generate.py 200 > /tmp/mixed.csv
python3 python/main.py /tmp/mixed.csv --sweep > results.json
cmake -S . -B build
cmake --build build
./build/simulator workloads/example.csv
ctest --test-dir build --output-on-failure
python3 -m unittest discover -s python -v
```
## Engineering walkthrough
A 64-byte read has an assumed 16-byte request and 80-byte response. On a 128-bit, 1 GHz link, serialization takes 1 ns and 5 ns respectively. With 5 ns propagation each way and 10 ns service, the isolated transaction takes 26 ns. This is an analytical example, not a measured result.
Raw link bandwidth in GB/s = width_bits * frequency_GHz / 8. Serialization is rounded up to integer nanoseconds. Ideal outstanding count = ceil(payload_GBps * RTT_ns / payload_bytes). Real concurrency also depends on ordering, burstiness and service variation.
## Trace schema
See [trace format](docs/trace_format.md). The example trace is synthetic. Real gem5, RTL or GPU traces require instrumentation and conversion to the canonical schema. The C++ parser accepts simple unquoted CSV endpoint labels.
## Reading the results
- Directional bandwidth includes assumed headers; response demand is attributed to request arrival for characterization, not measured response time.
- P99 latency uses nearest rank over completed transactions, including admission wait.
- Payload throughput is logical payload divided by elapsed replay time, aggregated across endpoints; it is not per-link wire throughput.
- Deadline misses compare completion latency against each nonzero relative deadline.
- A null recommended configuration means no sampled candidate passed constraints.
- The default sweep keeps per-ID ordering fixed; relaxing correctness requirements is not a performance optimization.
- Cost proxy = width_bits * buffer_entries + 64 * credits. This is a ranking heuristic, not ASIC area or power.
## Architecture tradeoffs
Wider links reduce serialization but increase wiring. More credits hide round-trip latency but require tracking state. More buffering absorbs bursts but can increase queueing latency. Strict ordering limits concurrency; per-ID ordering allows independent domains to progress. Ordering requirements must come from the protocol and workload contract.
## Repository map
- cpp/: independent event-driven replay, parser, packet accounting, tests.
- python/: characterization, replay, sweep, JSON specification, synthetic traces and tests.
- python/topology.py, credits.py, arbitration.py: standalone routing and flow-control examples.
- rtl/: standalone round-robin arbiter and credit counter.
- workloads/: reproducible sample input.
## Limitations and future work
The replay model reserves response serialization when admitting requests, rather than arbitrating responses at their actual ready times. This can overestimate response head-of-line blocking. Directed endpoint-pair links do not share a physical fabric or destination service resource. Buffer capacity limits admission waiting entries, not flits; credits are per-source transaction limits. No actual virtual channels, multihop congestion, coherent atomics, AXI channels or deadlock analysis are integrated. Ordering models are abstract. RTL modules are not connected to the simulator. Tests and CI are provided but successful execution and synthesis have not yet been verified.
## References
- Dally and Towles, Principles and Practices of Interconnection Networks.
- Arm AMBA AXI protocol specification: https://developer.arm.com/documentation/ihi0022/latest/
- BookSim: https://github.com/booksim/booksim2
- gem5 Garnet: https://www.gem5.org/documentation/general_docs/ruby/garnet-2/
