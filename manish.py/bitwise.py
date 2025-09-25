a=int(input('enter valuse of a: '))
b=int(input('enter valuse of b: '))
#bitwise and
bitwise_and=a & b

#bitwise or
bitwise_or=a|b

#bitwise xor
bitwise_xor=a^b

#bitwise not
bitwise_not_a= ~a
bitwise_not_b= ~b

#bitwise left shift
bitwise_left_shift_a=b<<1

#bitwise right shift
bitwise_right_shift_b= b>>2


print("bitwise and = ",bitwise_and)
print("bitwise or = ",bitwise_or)
print("bitwise xor = ",bitwise_xor)

print('bitwise not a = ',bitwise_not_a)
print('bitwise not b = ',bitwise_not_b)

print(f"bitwise left shift of {a}<<1= ",bitwise_left_shift_a)
print(f"bitwise right shift of {b}>>2= ",bitwise_right_shift_b)


