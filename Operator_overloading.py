class Complex:
    def __init__(self, real=0, imag=0):
        self.real = real
        self.imag = imag

    def __add__(self, other):
        return Complex(self.real + other.real, self.imag + other.imag)

    def __sub__(self, other):
        return Complex(self.real - other.real, self.imag - other.imag)

    def __mul__(self, other):
        real_part = self.real * other.real - self.imag * other.imag
        imag_part = self.real * other.imag + self.imag * other.real
        return Complex(real_part, imag_part)

    def __str__(self):
        return f"{self.real} + {self.imag}i"

# --- MAIN ---
print("Enter first complex number:")
r1 = float(input("Real part: "))
i1 = float(input("Imaginary part: "))
c1 = Complex(r1, i1)

print("\nEnter second complex number:")
r2 = float(input("Real part: "))
i2 = float(input("Imaginary part: "))
c2 = Complex(r2, i2)

print("\nResults:")
print("Addition:", c1 + c2)
print("Subtraction:", c1 - c2)
print("Multiplication:", c1 * c2)
