"""Alternative endpoint-based mission probability evaluator for the supplied AND-only graph.
Assumptions: independent component groups; rescue starts immediately after failed phase;
baseline groups age throughout; advanced inactive groups repair only; shocks at every
phase transition. This is not a continuous-uptime or aerospace-certified model.
"""
import numpy as np
from scipy.linalg import expm


def mission_probability(engine, particle, graph, logic, advanced=False):
    matrices, initial, cache = {}, {}, {}
    for c, config in particle.items():
        if advanced:
            damage, repair, n = engine._build_base_matrices(c, *config)
            active, idle = damage + repair, repair.copy()
            for q in (active, idle):
                np.fill_diagonal(q, 0)
                np.fill_diagonal(q, -q.sum(axis=1))
            shock = engine._build_shock_matrix(c, n)
        else:
            active, n = engine._build_ctmc_matrix(c, *config)
            idle, shock = active, np.eye(n)
        matrices[c] = active, idle, shock
        initial[c] = np.eye(n)[0]

    def walk(phase, distribution, first=False):
        if phase in (0, 1, 2):
            return float(np.prod([v.sum() for v in distribution.values()])) if phase else 0.0
        terms = logic[phase]
        if len(terms) != 1 or any(v != 'survive' for v in terms[0].values()):
            raise ValueError('Only single conjunctions of survival requirements supported')
        required = list(terms[0])
        after = {}
        for c, v in distribution.items():
            key = c, phase, first
            if key not in cache:
                active, idle, shock = matrices[c]
                q = active if c in required else idle
                cache[key] = (np.eye(len(v)) if first else shock) @ expm(q * engine.phase_durations[phase])
            after[c] = v @ cache[key]
        success = {c: v.copy() for c, v in after.items()}
        for c in required:
            success[c][-1] = 0
        total = walk(graph[phase]['success'], success)
        for i, c in enumerate(required):
            fail = {k: v.copy() for k, v in after.items()}
            for earlier in required[:i]:
                fail[earlier][-1] = 0
            fail[c][:-1] = 0
            total += walk(graph[phase]['fail'], fail)
        return total
    return walk('1', initial, True)
