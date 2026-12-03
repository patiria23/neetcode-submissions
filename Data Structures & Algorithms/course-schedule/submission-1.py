class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # create an empty list for each course to add its pre recs into it
        preMap = {i: [] for i in range(numCourses)}

        for crs, pre in prerequisites:
            preMap[crs].append(pre)

        # for each dfs path, we store the courses we have visited
        visiting = set()

        def dfs(crs):
            # if there is a cycle, then you can't take the courses
            if crs in visiting:
                return False
            
            # base case
            if preMap[crs] == []:
                return True
            
            visiting.add(crs)
            for pre in preMap[crs]:
                # for each pre rec for this course, if there is a cycle, return false
                if not dfs(pre):
                    return False
            visiting.remove(crs)
            # explored everything for this course, so you can set to empty
            preMap[crs] = []
            return True
        
        for c in range(numCourses):
            if not dfs(c):
                return False
        return True
        

        