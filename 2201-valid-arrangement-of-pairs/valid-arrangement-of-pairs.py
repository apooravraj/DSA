class Solution(object):
    def validArrangement(self, pairs):
        x = defaultdict(list)
        y = defaultdict(int)

        for a,b in pairs:
            x[a].append(b)
            y[a] = y[a] + 1
            y[b] = y[b] - 1

        z = pairs[0] [0]
        for m in y:
            if y[m] == 1:
                z = m
                break

        p = [z]
        q = [] 
        while p:
            while x[p[-1]]:
                p.append(x[p[-1]].pop())
            q.append(p.pop())

        q.reverse()
        return [[q[i], q[i + 1]] for i in range(len(q) - 1)]                  
        