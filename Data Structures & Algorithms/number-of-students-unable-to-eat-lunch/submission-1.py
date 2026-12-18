class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        unable_to_eat = len(students)
        student_pref = Counter(students)
        for s in sandwiches:
            if student_pref[s] > 0:
                unable_to_eat -= 1
                student_pref[s] -= 1
            else:
                break
        return unable_to_eat