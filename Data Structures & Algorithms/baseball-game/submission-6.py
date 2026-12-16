class Solution:
    def calPoints(self, operations: List[str]) -> int:
        record = []
        for op in operations:

            if op == "+":
                rec_len = len(record)
                record.append(int(record[rec_len - 1]) + int(record[rec_len - 2]))
            elif op == "C":
                record.pop()
            elif op == "D":
                rec_len = len(record)
                record.append(record[rec_len - 1] * 2)
            else:
                record.append(int(op))
        
        return sum(record)
