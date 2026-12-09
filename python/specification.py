def specification(trace,rows,requirements):
    feasible=[r for r in rows if r["feasible"]]
    return {"requirements":requirements,"transaction_types":sorted({t.kind for t in trace}),"observed_domains":sorted({t.domain for t in trace}),"candidate_count":len(rows),"feasible_count":len(feasible),"recommended":feasible[0] if feasible else None,"scope":"lowest proxy cost among sampled feasible candidates; ordering is constrained by externally approved policy; default per-ID"}
