class phanso:
    def __init__(self, tu, mau ):
        if mau == 0:
            raise ValueError("Mẫu số không được bằng 0")
        self.tu = tu
        self.mau = mau
        self.__toigian__()

    def __add__(self, other):
        tu_moi = self.tu * other.mau + other.tu * self.mau
        mau_moi = self.mau * other.mau
        return phanso(tu_moi, mau_moi)

    def __sub__(self, other):
        tu_moi = self.tu * other.mau - other.tu * self.mau
        mau_moi = self.mau * other.mau
        return phanso(tu_moi, mau_moi)

    def __mul__(self, other):
        tu_moi = self.tu * other.tu
        mau_moi = self.mau * other.mau
        return phanso(tu_moi, mau_moi)

    def __truediv__(self, other):
        tu_moi = self.tu * other.mau
        mau_moi = self.mau * other.tu
        return phanso(tu_moi, mau_moi)
    def __display__(self):
        return f"{self.tu}/{self.mau}"
    def __toigian__(self):
        def gcd(a, b):
            while b:
                a, b = b, a % b
            return a
        ucln = gcd(abs(self.tu), abs(self.mau))
        self.tu //= ucln
        self.mau //= ucln
        if self.mau < 0:
            self.tu = -self.tu
            self.mau = -self.mau
a = phanso(10, 2)
b = phanso(30, 40)

print("Phân số a:", a.__display__()),
print("Phân số b:", b.__display__()),

print("a + b =", a.__add__(b).__display__())
print("a - b =", a.__sub__(b).__display__())
print("a * b =", a .__mul__(b).__display__())
print("a / b =", a.__truediv__(b).__display__())