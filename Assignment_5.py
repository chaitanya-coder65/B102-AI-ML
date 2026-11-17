# 1] Find the second-largest unique element in an array without using sort() or max().

def second_largest(arr):
    largest = None
    second = None

    for num in arr:
        if largest is None or num > largest:
            second = largest
            largest = num

        elif num != largest and (second is None or num > second):
            second = num

    if second is None:
        return "Second largest element not found"

    return second


arr = [10, 20, 30, 40, 40, 30]

print(second_largest(arr))


# 2] Find all pairs in an array whose sum equals a given target.

def find_pairs(arr, target):
    pairs = []
    seen = set()

    for num in arr:
        diff = target - num

        if diff in seen:
            pairs.append((diff, num))

        seen.add(num)

    return pairs


arr = [2, 4, 3, 5, 7, 8, 1]
target = 9

print(find_pairs(arr, target))


# 3] Move all zeros to the end of an array without changing the order of other elements.

def move_zeros(arr):
    result = []

    for num in arr:
        if num != 0:
            result.append(num)

    zeros = len(arr) - len(result)

    for i in range(zeros):
        result.append(0)

    return result


arr = [0, 1, 0, 3, 12]

print(move_zeros(arr))


# 4]  Find the missing number from an array containing numbers from 1 to N.

def missing_number(arr, n):
    result = 0

    for i in range(1, n + 1):
        result = result ^ i

    for num in arr:
        result = result ^ num

    return result


arr = [1, 2, 3, 5, 6]
n = 6

print(missing_number(arr, n))


# 5] . Find all duplicate elements in a list without using nested loops.

def find_duplicates(arr):
    count = {}
    duplt = []

    for num in arr:
        if num in count:
            count[num] = count[num] + 1
        else:
            count[num] = 1

    for num in count:
        if count[num] > 1:
            duplt.append(num)

    return duplt


arr = [1, 2, 3, 2, 4, 5, 3, 6]

print(find_duplicates(arr))


# 6]  Find the first non-repeating character in a string.

def first_non_repeating(s):
    count = {}

    for ch in s:
        if ch in count:
            count[ch] = count[ch] + 1
        else:
            count[ch] = 1

    for ch in s:
        if count[ch] == 1:
            return ch

    return "No non-repeating character"


s = "aabbcde"

print(first_non_repeating(s))


# 7] Check whether two strings are anagrams without using sorted().

def check_anagram(s1, s2):
    if len(s1) != len(s2):
        return False

    count = {}

    for ch in s1:
        if ch in count:
            count[ch] = count[ch] + 1
        else:
            count[ch] = 1

    for ch in s2:
        if ch in count:
            count[ch] = count[ch] - 1
        else:
            return False

    for value in count.values():
        if value != 0:
            return False

    return True


s1 = "listen"
s2 = "silent"

print(check_anagram(s1, s2))


# 8]  Merge two sorted arrays without using sort().

def merge_arrays(arr1, arr2):
    result = []

    i = 0
    j = 0

    while i < len(arr1) and j < len(arr2):

        if arr1[i] < arr2[j]:
            result.append(arr1[i])
            i = i + 1
        else:
            result.append(arr2[j])
            j = j + 1

    while i < len(arr1):
        result.append(arr1[i])
        i = i + 1

    while j < len(arr2):
        result.append(arr2[j])
        j = j + 1

    return result


arr1 = [1, 3, 5, 7]
arr2 = [2, 4, 6, 8]

print(merge_arrays(arr1, arr2))


# 9] Rotate an array to the right by K positions.

def rotate_array(arr, k):
    for i in range(k):
        num = arr.pop()
        arr.insert(0, num)

    return arr


arr = [1, 2, 3, 4, 5]
k = 2

print(rotate_array(arr, k))


# 10] Find the intersection of two arrays, including duplicate occurrences.

def intersection(arr1, arr2):
    count = {}
    result = []

    for num in arr1:
        if num in count:
            count[num] = count[num] + 1
        else:
            count[num] = 1

    for num in arr2:
        if num in count and count[num] > 0:
            result.append(num)
            count[num] = count[num] - 1

    return result


arr1 = [1, 2, 2, 3, 4]
arr2 = [2, 2, 3, 5]

print(intersection(arr1, arr2))


# 11]  Find the maximum sum of a contiguous subarray.

def max_subarray(arr):
    current_sum = arr[0]
    max_sum = arr[0]

    for i in range(1, len(arr)):
        current_sum = max(arr[i], current_sum + arr[i])

        if current_sum > max_sum:
            max_sum = current_sum

    return max_sum


arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

print(max_subarray(arr))


# 12] Find the longest substring without repeating characters.

def longest_substring(s):
    seen = set()
    start = 0
    max_length = 0

    for i in range(len(s)):
        while s[i] in seen:
            seen.remove(s[start])
            start = start + 1

        seen.add(s[i])

        length = i - start + 1

        if length > max_length:
            max_length = length

    return max_length


s = "abcabcbb"

print(longest_substring(s))


# 13] Find the longest common prefix among multiple strings.

def common_prefix(arr):
    prefix = arr[0]

    for word in arr:
        while not word.startswith(prefix):
            prefix = prefix[:-1]

    return prefix


arr = ["flower", "flow", "flight"]

print(common_prefix(arr))


# 14] Group a list of strings into anagram groups.

def group_anagrams(arr):
    groups = {}

    for word in arr:
        sorted_word = ''.join(sorted(word))

        if sorted_word in groups:
            groups[sorted_word] = groups[sorted_word] + [word]
        else:
            groups[sorted_word] = [word]

    result = []

    for key in groups:
        result.append(groups[key])

    return result


arr = ["eat", "tea", "tan", "ate", "nat", "bat"]

print(group_anagrams(arr))

# 15]  Find the Kth largest element in an unsorted array.

def kth_largest(arr, k):
    arr.sort(reverse=True)

    if k > 0 and k <= len(arr):
        return arr[k - 1]

    


arr = [3, 2, 1, 5, 6, 4]
k = 2

print(kth_largest(arr, k))


# 16] Check whether a given string contains balanced parentheses using a stack.

def balanced_parentheses(s):
    stack = []

    for ch in s:

        if ch == '(' or ch == '{' or ch == '[':
            stack.append(ch)

        elif ch == ')' or ch == '}' or ch == ']':

            if len(stack) == 0:
                return False

            top = stack.pop()

            if ch == ')' and top != '(':
                return False

            if ch == '}' and top != '{':
                return False

            if ch == ']' and top != '[':
                return False

    return len(stack) == 0


s = "{[()]}"

print(balanced_parentheses(s))


# 17] Find all subarrays whose sum equals a given target.

def find_subarrays(arr, target):
    result = []

    for i in range(len(arr)):
        current_sum = 0

        for j in range(i, len(arr)):
            current_sum = current_sum + arr[j]

            if current_sum == target:
                result.append(arr[i:j+1])

    return result


arr = [1, 2, 3, 2, 1]
target = 3

print(find_subarrays(arr, target))


# 18] Merge overlapping intervals in a list.

def merge_intervals(intervals):
    intervals.sort()

    result = []

    for i in intervals:

        if result == []:
            result.append(i)

        elif i[0] <= result[-1][1]:
            result[-1][1] = max(i[1], result[-1][1])

        else:
            result.append(i)

    return result


intervals = [[1, 3], [2, 6], [8, 10], [9, 12]]

print(merge_intervals(intervals))


# 19] Search for an element in a rotated sorted array.

def search_rotated(arr, target):
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid

        if arr[left] <= arr[mid]:
            if target >= arr[left] and target < arr[mid]:
                right = mid - 1
            else:
                left = mid + 1

        else:
            if target > arr[mid] and target <= arr[right]:
                left = mid + 1
            else:
                right = mid - 1

    return -1


arr = [4, 5, 6, 7, 0, 1, 2]
target = 0

print(search_rotated(arr, target))
