def merge(a, b):
    ai = 0
    bi = 0
    result = [None] * (len(a) + len(b))
    while ai < len(a) or bi < len(b):
        # print("ai: " + str(ai))
        # print("bi: " + str(bi))
        if bi >= len(b):
            result[ai + bi] = a[ai]
            ai += 1
        elif ai >= len(a):
            result[ai + bi] = b[bi]
            bi += 1
        elif a[ai] < b[bi]:
            result[ai + bi] = a[ai]
            ai += 1
        else:
            result[ai + bi] = b[bi]
            bi += 1
    return result

def merge_sort(lis):
    if len(lis) == 1:
        return lis
    a = [None] * (int(len(lis) / 2))
    b = [None] * (len(lis) - int(len(lis) / 2))
    ai = 0
    bi = 0
    for value in lis:
        if ai == len(a):
            b[bi] = value
            bi += 1
        else:
            a[ai] = value
            ai += 1
    return merge(merge_sort(a), merge_sort(b))

def merge_size(a, b):
    ai = 0
    bi = 0
    result = [None] * (len(a) + len(b))
    while ai < len(a) or bi < len(b):
        # print("ai: " + str(ai))
        # print("bi: " + str(bi))
        if bi >= len(b):
            result[ai + bi] = a[ai]
            ai += 1
        elif ai >= len(a):
            result[ai + bi] = b[bi]
            bi += 1
        elif a[ai][3] < b[bi][3]:
            result[ai + bi] = a[ai]
            ai += 1
        else:
            result[ai + bi] = b[bi]
            bi += 1
    return result

def merge_sort_size(lis):
    if len(lis) == 1:
        return lis
    a = [None] * (int(len(lis) / 2))
    b = [None] * (len(lis) - int(len(lis) / 2))
    ai = 0
    bi = 0
    for value in lis:
        if ai == len(a):
            b[bi] = value
            bi += 1
        else:
            a[ai] = value
            ai += 1
    return merge_size(merge_sort_size(a), merge_sort_size(b))

def merge_complex(a, b, refi):
    ai = 0
    bi = 0
    result = [None] * (len(a) + len(b))
    while ai < len(a) or bi < len(b):
        # print("ai: " + str(ai))
        # print("bi: " + str(bi))
        if bi >= len(b):
            result[ai + bi] = a[ai]
            ai += 1
        elif ai >= len(a):
            result[ai + bi] = b[bi]
            bi += 1
        elif a[ai][refi] < b[bi][refi]:
            result[ai + bi] = a[ai]
            ai += 1
        else:
            result[ai + bi] = b[bi]
            bi += 1
    return result

def merge_sort_complex(lis, refi = 0):
    if len(lis) == 1:
        return lis
    a = [None] * (int(len(lis) / 2))
    b = [None] * (len(lis) - int(len(lis) / 2))
    ai = 0
    bi = 0
    for value in lis:
        if ai == len(a):
            b[bi] = value
            bi += 1
        else:
            a[ai] = value
            ai += 1
    return merge_complex(merge_sort_complex(a, refi), merge_sort_complex(b, refi), refi)
# print(merge_sort([3,1,2,2,4,5,6,12,84,39]))