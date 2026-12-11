import heapq
import os


def main():
    input_dir = os.environ.get("INPUT_DIR", "/input")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    input_name = next(
        name for name in os.listdir(input_dir) if os.path.isfile(os.path.join(input_dir, name))
    )

    with open(os.path.join(input_dir, input_name), "rb") as input_file:
        values = map(int, input_file.read().split())

    value_iter = iter(values)
    n = next(value_iter)
    m = next(value_iter)
    q = next(value_iter)

    adjacency = [[] for _ in range(n)]
    for _ in range(m):
        u = next(value_iter)
        v = next(value_iter)
        w = next(value_iter)
        adjacency[u].append((v, w))

    queries = []
    query_groups = {}
    answers = {}
    for _ in range(q):
        source = next(value_iter)
        target = next(value_iter)
        pair = (source, target)
        queries.append(pair)
        if pair not in answers:
            answers[pair] = 0 if source == target else -1
            if source != target:
                query_groups.setdefault(source, []).append(target)

    if m != 0:
        dist = [None] * n
        touched = []
        targets = bytearray(n)
        heappop = heapq.heappop
        heappush = heapq.heappush
        adj = adjacency

        for source, source_targets in query_groups.items():
            remaining = len(source_targets)
            for target in source_targets:
                targets[target] = 1

            dist[source] = 0
            touched.append(source)
            heap = [(0, source)]
            while heap and remaining:
                distance, node = heappop(heap)
                if distance != dist[node]:
                    continue
                if targets[node]:
                    targets[node] = 0
                    remaining -= 1
                    if not remaining:
                        break

                for neighbor, weight in adj[node]:
                    candidate = distance + weight
                    old_distance = dist[neighbor]
                    if old_distance is None or candidate < old_distance:
                        if old_distance is None:
                            touched.append(neighbor)
                        dist[neighbor] = candidate
                        heappush(heap, (candidate, neighbor))

            for target in source_targets:
                answers[(source, target)] = dist[target] if dist[target] is not None else -1
                targets[target] = 0
            for node in touched:
                dist[node] = None
            touched.clear()

    os.makedirs(output_dir, exist_ok=True)
    output_name = os.path.splitext(input_name)[0] + ".out"
    with open(os.path.join(output_dir, output_name), "w", encoding="ascii") as output_file:
        output_file.write("\n".join(str(answers[pair]) for pair in queries))
        if queries:
            output_file.write("\n")


if __name__ == "__main__":
    main()
