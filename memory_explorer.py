
import sys
import gc

# 1. Dynamic typing
x = 42
print("Integer:", x)

x = "Hello"
print("String:", x)

# 2. Names point to objects
a = [1, 2, 3]
b = a

b.append(4)

print("a:", a)
print("b:", b)

# 3. == versus is
a = [1, 2, 3, 4]
c = [1, 2, 3, 4]

print("Equal values:", a == c)
print("Same object:", a is c)

x = None
print("Is None:", x is None)

# 4. Mutable versus immutable
n = 10
old_id = id(n)
n += 1
print("Integer changed:", n)
print("New integer object:", id(n) != old_id)

nums = [1, 2, 3]
old_id = id(nums)
nums += [11]
print("Updated list:", nums)
print("Same list object:", id(nums) == old_id)

# 5. Reference counting
value = []
print("Reference count:", sys.getrefcount(value))

# 6. Garbage collection
class Node:
    pass

node1 = Node()
node2 = Node()

node1.other = node2
node2.other = node1

del node1
del node2

print("Collected objects:", gc.collect())
