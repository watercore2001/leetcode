from __future__ import annotations
from typing import Callable, List, Dict
import random
import time
import tracemalloc
import math


# =========================
# 1. 各种排序算法实现
# =========================

def bubble_sort(nums: List[int]) -> List[int]:
    arr = nums[:]
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            # early stop
            break
    return arr


def selection_sort(nums: List[int]) -> List[int]:
    arr = nums[:]
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr


def insertion_sort(nums: List[int]) -> List[int]:
    arr = nums[:]
    n = len(arr)
    for i in range(1, n):
        cur = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > cur:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = cur
    return arr


def shell_sort(nums: List[int]) -> List[int]:
    arr = nums[:]
    n = len(arr)
    gap = n // 2
    while gap > 0:
        for i in range(gap, n):
            cur = arr[i]
            j = i
            while j >= gap and arr[j - gap] > cur:
                arr[j] = arr[j - gap]
                j -= gap
            arr[j] = cur
        gap //= 2
    return arr


def merge_sort(nums: List[int]) -> List[int]:
    arr = nums[:]

    def sort(sub: List[int]) -> List[int]:
        if len(sub) <= 1:
            return sub
        mid = len(sub) // 2
        left = sort(sub[:mid])
        right = sort(sub[mid:])
        return merge(left, right)

    def merge(a: List[int], b: List[int]) -> List[int]:
        i = j = 0
        # 空间复杂度 O(N) 的由来
        merged = []

        while i < len(a) and j < len(b):
            if a[i] <= b[j]:
                merged.append(a[i])
                i += 1
            else:
                merged.append(b[j])
                j += 1
        merged.extend(a[i:])
        merged.extend(b[j:])
        return merged

    return sort(arr)


def quick_sort(nums: List[int]) -> List[int]:
    arr = nums[:]

    def sort(left: int, right: int) -> None:
        if left >= right:
            return

        pivot_idx = random.randint(left, right)
        arr[left], arr[pivot_idx] = arr[pivot_idx], arr[left]
        pivot = arr[left]

        i, j = left, right
        while i < j:
            while i < j and arr[j] >= pivot:
                j -= 1
            while i < j and arr[i] <= pivot:
                i += 1
            if i < j:
                arr[i], arr[j] = arr[j], arr[i]
        # 我们的目标是让 分裂点 == pivot。但是由于 while 循环中并不会将 pivot 往中间移动，所以我们得自己来额外操作
        # 由于我们在 while 循环里面是先移动 j，所以一定是 j 打破循环，等价于说 i 肯定还是符合循环条件的（arr[i]<pivot）
        # 所以我们直接将 arr[i] 和已知的 pivot （也就是最左边的元素）交换，这也就说明为什么一开始我们要将 pivot 移到最左边，是为了有一个确认的 pivot 位置！
        arr[left], arr[i] = arr[i], arr[left]

        sort(left, i - 1)
        sort(i + 1, right)

    sort(0, len(arr) - 1)
    return arr


def quick_sort_3way(nums: List[int]) -> List[int]:
    arr = nums[:]

    def sort(left: int, right: int) -> None:
        if left >= right:
            return

        pivot_idx = random.randint(left, right)
        arr[left], arr[pivot_idx] = arr[pivot_idx], arr[left]
        pivot = arr[left]

        lt = left       # arr[left+1...lt] < pivot
        gt = right      # arr[gt...right] > pivot
        i = left + 1    # arr[lt+1...i-1] == pivot

        while i <= gt:
            if arr[i] < pivot:
                arr[i], arr[lt + 1] = arr[lt + 1], arr[i]
                lt += 1
                i += 1
            elif arr[i] > pivot:
                arr[i], arr[gt] = arr[gt], arr[i]
                gt -= 1
            else:
                i += 1

        arr[left], arr[lt] = arr[lt], arr[left]

        sort(left, lt - 1)
        sort(gt + 1, right)

    sort(0, len(arr) - 1)
    return arr


def heap_sort(nums: List[int]) -> List[int]:
    arr = nums[:]
    n = len(arr)

    def heapify(size: int, root: int) -> None:
        # 假如 root 比其两个子节点小的话，将其和 子节点 交换，并进一步查看 交换后 root 是否还是小了。
        # 总的来说，这个函数就是把 root 这个节点放到合适的位置上去。
        # 如果建堆的话，一定要从下往上建堆，否则无法就算 root 比两个子节点大，也不能保证，root比更下面的子节点大！
        while True:
            largest = root
            left = 2 * root + 1
            right = 2 * root + 2

            if left < size and arr[left] > arr[largest]:
                largest = left
            if right < size and arr[right] > arr[largest]:
                largest = right

            if largest == root:
                break

            arr[root], arr[largest] = arr[largest], arr[root]
            root = largest

    for i in range(n // 2 - 1, -1, -1):
        # 所有有子节点的，从下往上进行堆排序，建成一个堆
        # 对于 i=n//2, 2i+1 >= n-1 +1 = n  由于大于 n-1，所以一定没有子节点了！
        heapify(n, i)

    for end in range(n - 1, 0, -1):
        # 从堆到排序好的数组，每次拿出来，并把root放到合适的位置上。
        arr[0], arr[end] = arr[end], arr[0]
        heapify(end, 0)

    return arr


def counting_sort(nums: List[int]) -> List[int]:
    if not nums:
        return []

    min_val = min(nums)
    max_val = max(nums)
    count = [0] * (max_val - min_val + 1)

    for x in nums:
        count[x - min_val] += 1

    result = []
    for i, c in enumerate(count):
        if c:
            result.extend([i + min_val] * c)
    return result


def bucket_sort(nums: List[int], bucket_size: int = 5) -> List[int]:
    if len(nums) <= 1:
        return nums[:]

    min_val = min(nums)
    max_val = max(nums)
    bucket_count = (max_val - min_val) // bucket_size + 1
    buckets = [[] for _ in range(bucket_count)]

    for x in nums:
        idx = (x - min_val) // bucket_size
        buckets[idx].append(x)

    result = []
    for bucket in buckets:
        if bucket:
            result.extend(insertion_sort(bucket))
    return result


def radix_sort(nums: List[int]) -> List[int]:
    """
    支持负数。
    思路：负数和非负数分开：
    - 负数部分取绝对值做基数排序，再逆序加回负号
    - 非负数部分正常基数排序
    """
    if not nums:
        return []

    negatives = [-x for x in nums if x < 0]
    non_negatives = [x for x in nums if x >= 0]

    def radix_non_negative(arr: List[int]) -> List[int]:
        if not arr:
            return []
        res = arr[:]
        exp = 1
        max_val = max(res)
        while max_val // exp > 0:
            buckets = [[] for _ in range(10)]
            for num in res:
                digit = (num // exp) % 10
                buckets[digit].append(num)
            res = [num for bucket in buckets for num in bucket]
            exp *= 10
        return res

    sorted_neg = radix_non_negative(negatives)
    sorted_non_neg = radix_non_negative(non_negatives)

    sorted_neg = [-x for x in reversed(sorted_neg)]
    return sorted_neg + sorted_non_neg


# =========================
# 2. 排序函数注册表
# =========================

SORT_FUNCS: Dict[str, Callable[[List[int]], List[int]]] = {
    "bubble_sort": bubble_sort,
    "selection_sort": selection_sort,
    "insertion_sort": insertion_sort,
    "shell_sort": shell_sort,
    "merge_sort": merge_sort,
    "quick_sort": quick_sort,
    "quick_sort_3way": quick_sort_3way,
    "heap_sort": heap_sort,
    "counting_sort": counting_sort,
    "bucket_sort": bucket_sort,
    "radix_sort": radix_sort,
}


# =========================
# 3. 正确性测试框架
# =========================

def generate_random_array(
    max_size: int = 50,
    min_value: int = -100,
    max_value: int = 100
) -> List[int]:
    size = random.randint(0, max_size)
    return [random.randint(min_value, max_value) for _ in range(size)]


def test_sort_correctness(
    sort_func: Callable[[List[int]], List[int]],
    test_times: int = 1000,
    max_size: int = 50,
    min_value: int = -100,
    max_value: int = 100,
) -> bool:
    for _ in range(test_times):
        arr = generate_random_array(max_size, min_value, max_value)
        expected = sorted(arr)
        result = sort_func(arr)

        if result != expected:
            print(f"❌ {sort_func.__name__} 测试失败")
            print("原数组:", arr)
            print("你的结果:", result)
            print("正确结果:", expected)
            return False

    print(f"✅ {sort_func.__name__} 正确性测试通过")
    return True


def test_edge_cases(sort_func: Callable[[List[int]], List[int]]) -> bool:
    test_cases = [
        [],
        [1],
        [2, 1],
        [1, 1, 1],
        [5, 4, 3, 2, 1],
        [1, 2, 3, 4, 5],
        [0, -1, 3, -2, 5, 4],
        [10, -10],
        [7, 7, 3, 7, 2, 2, 9],
        list(range(20)),
        list(range(20, 0, -1)),
    ]

    for arr in test_cases:
        expected = sorted(arr)
        result = sort_func(arr)
        if result != expected:
            print(f"❌ {sort_func.__name__} 边界测试失败")
            print("原数组:", arr)
            print("你的结果:", result)
            print("正确结果:", expected)
            return False

    print(f"✅ {sort_func.__name__} 边界测试通过")
    return True


# =========================
# 4. 性能测试框架（时间 + 空间）
# =========================

def benchmark_sort(
    sort_func: Callable[[List[int]], List[int]],
    size: int = 5000,
    min_value: int = -10000,
    max_value: int = 10000,
    rounds: int = 5,
) -> None:
    times = []
    peaks = []

    for _ in range(rounds):
        arr = [random.randint(min_value, max_value) for _ in range(size)]

        tracemalloc.start()
        start = time.perf_counter()

        result = sort_func(arr)

        end = time.perf_counter()
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        if result != sorted(arr):
            print(f"❌ {sort_func.__name__} 性能测试时结果错误")
            return

        times.append(end - start)
        peaks.append(peak)

    avg_time = sum(times) / rounds
    avg_peak_kb = sum(peaks) / rounds / 1024

    print(f"{sort_func.__name__:>16} | 平均时间: {avg_time:.6f}s | 平均峰值内存: {avg_peak_kb:.2f} KB")


# =========================
# 5. 一键运行全部测试
# =========================

def run_all_correctness_tests() -> None:
    print("=" * 60)
    print("开始正确性测试")
    print("=" * 60)
    for name, func in SORT_FUNCS.items():
        ok1 = test_edge_cases(func)
        ok2 = test_sort_correctness(func)
        if not (ok1 and ok2):
            print(f"\n⛔ {name} 未通过测试，停止后续测试")
            return
        print("-" * 60)
    print("🎉 所有排序算法均通过正确性测试")


def run_all_benchmarks(size_small_n2: int = 2000, size_nlogn: int = 20000) -> None:
    """
    O(n^2) 排序别测太大，否则会很慢。
    """
    print("=" * 60)
    print("开始性能测试")
    print("=" * 60)

    slow_sorts = {
        "bubble_sort",
        "selection_sort",
        "insertion_sort",
    }

    for name, func in SORT_FUNCS.items():
        if name in slow_sorts:
            benchmark_sort(func, size=size_small_n2)
        else:
            benchmark_sort(func, size=size_nlogn)
    print("=" * 60)



# =========================
# 6. 主程序示例
# =========================

if __name__ == "__main__":

    # 1) 测全部正确性
    run_all_correctness_tests()

    # 2) 测全部性能
    run_all_benchmarks()