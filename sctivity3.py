import array as arr
array_num = arr.array("i",[1,3,5,3,7,9,3])
print("this is original array ",array_num)
num = array_num.count(3)
print("the 3 is there ",num," time")
array_num.reverse()

print("the reverse array is ",array_num)