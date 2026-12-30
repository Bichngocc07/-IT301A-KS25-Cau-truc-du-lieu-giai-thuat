def merge(arr):
    if len(arr) <=1:
        return arr
    mid = len(arr) // 2
    left = merge(arr[:mid])
    right = merge(arr[:mid])
    print("left", left)
    print("right", right)
    # merge(numbers)
    left =[5,6,9]
    right =[3,8,11,13]
    def merge_soft():
        i= 0
        j= 0
        result = []  
