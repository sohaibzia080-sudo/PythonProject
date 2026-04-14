class ComputeStatistics:

    def __init__(self, file):
        self.file = file

    def read_int(self):
        data = []
        try:
            with open(self.file, "r") as f:
                for line in f:
                    data.append(int(line.strip()))
        except IOError:
            print("Error reading file")
        return data

    def count(self):
        data = self.read_int()
        return len(data)

    def summation(self):
        data = self.read_int()
        sum_val = 0
        for num in data:
            sum_val += num
        return sum_val

    def average(self):
        return self.summation() / self.count()

    def minimum(self):
        data = self.read_int()
        return min(data)

    def maximum(self):
        data = self.read_int()
        return max(data)

file = "random_nums.txt"
cs = ComputeStatistics(file)

print("Values:", cs.read_int())
print("Total values:", cs.count())
print("Summation:", cs.summation())
print("Average:", cs.average())
print("Minimum:", cs.minimum())
print("Maximum:", cs.maximum())