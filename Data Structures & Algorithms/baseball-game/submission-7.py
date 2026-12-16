class Solution:
    def calPoints(self, operations: List[str]) -> int:
        record = []
        for op in operations:

            if op == "+":
                record.append(int(record[-1]) + int(record[-2]))
            elif op == "C":
                record.pop()
            elif op == "D":
                rec_len = len(record)
                record.append(record[-1] * 2)
            else:
                record.append(int(op))
        
        return sum(record)
