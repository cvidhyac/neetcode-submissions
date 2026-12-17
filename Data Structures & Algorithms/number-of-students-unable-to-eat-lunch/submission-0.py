class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        unable_to_eat = len(students)
        sandwich_pref = Counter(students)

        for s in sandwiches:
            if sandwich_pref[s] > 0:
                unable_to_eat -= 1
                sandwich_pref[s] -= 1
            else:
                break
        return unable_to_eat