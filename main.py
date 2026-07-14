def jumlahkan(num_1, num_2=10):
    return num_1 + num_2


class Angka:
    def __init__(self, number):
        self.number = number

    def add_new(self, other_num):
        self.number = jumlahkan(self.number, other_num)
