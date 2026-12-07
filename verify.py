"""Verify the explicit Graffiti.pc 253 counterexample (Python 3, stdlib only)."""
import json
from collections import Counter, deque
from itertools import combinations
from pathlib import Path


def require(ok, message):
    if not ok:
        raise ValueError(message)


def verify(data):
    V = set(data['vertices'])
    require(len(V) == len(data['vertices']) == 36 and V == set(range(36)), 'Invalid vertices')
    adj = {u: set() for u in V}
    edges = set()
    for u, v in data['edges']:
        require(u in V and v in V and u != v, 'Invalid edge')
        e = tuple(sorted((u,v)))
        require(e not in edges, 'Duplicate edge')
        edges.add(e)
        adj[u].add(v)
        adj[v].add(u)
    require(len(edges) == 69, 'Wrong edge count')
    seen = {0}
    queue = deque([0])
    while queue:
        for v in adj[queue.popleft()] - seen:
            seen.add(v)
            queue.append(v)
    require(seen == V, 'Disconnected')
    require(all(not (adj[u] & adj[v]) for u,v in edges), 'Triangle')
    require(all(len(adj[u] & adj[v]) <= 1 for u,v in combinations(V,2)), '4-cycle')
    cycle = data['five_cycle']
    require(len(cycle) == len(set(cycle)) == 5 and all(v in adj[u] for u,v in zip(cycle,cycle[1:]+cycle[:1])), 'Invalid 5-cycle')
    freq = Counter(map(len,adj.values()))
    require(freq == {1:5,2:6,3:6,4:6,5:6,7:7}, 'Wrong degree distribution')
    modes = sorted(d for d,c in freq.items() if c == max(freq.values()))
    require(modes == [7], 'Wrong mode')
    D = set(data['total_dominating_set'])
    require(len(D) == 7 and D == {u for u in V if len(adj[u]) == 7}, 'Invalid dominating certificate')
    require(all(adj[u] & D for u in V), 'Not total dominating')
    W = data['packing_witness']
    require(len(W) == len(set(W)) == 7 and set(W) <= V, 'Invalid lower bound witness')
    require(all(adj[u] for u in W), 'Empty witness neighborhood')
    require(all(not (adj[u] & adj[v]) for u,v in combinations(W,2)), 'Witness neighborhoods overlap')
    require(len(D) == len(W) < 1 + modes[0], 'No contradiction')
    print(f'Vertices: {len(V)}; edges: {len(edges)}; connected: yes')
    print('Triangles: 0; 4-cycles: 0; girth: 5')
    print('Degree frequencies:', dict(sorted(freq.items())))
    print('Unique mode:', modes[0])
    print('Total dominating set:', sorted(D))
    print('Pairwise disjoint open neighborhoods:')
    for u in W:
        print(f'  {u}: {sorted(adj[u])}')
    print('Exact total domination number: 7')
    print('Conjectured lower bound: 8')
    print('PASS: Graffiti.pc Conjecture 253 fails (7 < 8).')


if __name__ == '__main__':
    verify(json.loads(Path(__file__).with_name('graph.json').read_text(encoding='utf-8')))
