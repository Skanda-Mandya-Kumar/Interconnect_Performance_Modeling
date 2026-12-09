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
