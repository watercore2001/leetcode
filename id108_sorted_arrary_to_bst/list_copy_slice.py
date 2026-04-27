nums = [1, 2, 3, 4, 5]
left = nums[:2]
right = nums[3:]

print("=== list 切片会创建新列表 ===")
print(f"id(nums)  = {id(nums)}")
print(f"id(left)  = {id(left)}")
print(f"id(right) = {id(right)}")
print(f"nums  = {nums}")
print(f"left  = {left}")
print(f"right = {right}")

left[0] = 999
print("\n修改 left[0] 之后：")
print(f"nums  = {nums}")
print(f"left  = {left}")
print("说明：修改切片得到的新列表，不会影响原列表。")


print("\n=== 但切片复制的是元素引用，不是深拷贝 ===")
nested = [[1], [2], [3]]
part = nested[:2]

print(f"id(nested) = {id(nested)}")
print(f"id(part)   = {id(part)}")
print(f"id(nested[0]) = {id(nested[0])}")
print(f"id(part[0])   = {id(part[0])}")

part[0].append(99)
print("\n对 part[0] 追加 99 之后：")
print(f"nested = {nested}")
print(f"part   = {part}")
print("说明：外层列表是新的，但内部元素对象还是同一个。")
