'''Hướng đối tượng đặc biệt'''
class DiemSo:
    def __init__(self, gpa):
        self.gpa = gpa

    def __lt__(self, other):  #* Dạy dấu '<' (less than)
        return self.gpa == other.gpa


print(DiemSo(8.5) < DiemSo(8.5))  #* -> True!