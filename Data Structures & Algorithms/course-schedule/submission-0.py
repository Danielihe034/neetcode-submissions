class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        prevMap = defaultdict(list)
        visted = set()
        for courses, preq in prerequisites:
            prevMap[courses].append(preq)

        def dfs(current):
            if current in visted:
                return False
            if not prevMap[current]:
                return True
            visted.add(current)

            for preq in prevMap[current]:
                if not dfs(preq):
                    return False
            visted.remove(current)
            prevMap[preq] = []
            return True
        
        for course in range(numCourses):
            if not dfs(course):
                return False
        return True

            