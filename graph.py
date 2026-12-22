"""Graf kampus: BFS dan DFS."""
from antrean import Queue


class Graph:
    """Graf tak berarah berbobot dengan adjacency list."""
    def __init__(self):
        self.adj = {}

    def tambah_edge(self, u, v, jarak):
        self.adj.setdefault(u, []).append((v, jarak))
        self.adj.setdefault(v, []).append((u, jarak))

    def bfs(self, awal, tujuan):
        """Rute dengan transit paling sedikit. Return (rute, urutan kunjungan)."""
        antrean = Queue()
        antrean.enqueue(awal)
        induk = {awal: None}
        urutan = []
        while not antrean.kosong():
            u = antrean.dequeue()
            urutan.append(u)
            if u == tujuan:
                rute = []
                while u:
                    rute.append(u)
                    u = induk[u]
                return rute[::-1], urutan
            for v, _ in self.adj[u]:
                if v not in induk:
                    induk[v] = u
                    antrean.enqueue(v)
        return None, urutan

    def dfs(self, awal, tujuan=None):
        """DFS dengan stack. Return (rute, urutan kunjungan).
        Tanpa tujuan: menelusuri semua gedung yang terjangkau."""
        stack = [(awal, None)]          # (gedung, induk)
        induk, urutan = {}, []
        while stack:
            u, p = stack.pop()
            if u in induk:
                continue
            induk[u] = p
            urutan.append(u)
            if u == tujuan:
                rute = []
                while u:
                    rute.append(u)
                    u = induk[u]
                return rute[::-1], urutan
            for v, _ in reversed(self.adj[u]):
                if v not in induk:
                    stack.append((v, u))
        return None, urutan

    def jarak_rute(self, rute):
        return sum(dict(self.adj[a])[b] for a, b in zip(rute, rute[1:]))
