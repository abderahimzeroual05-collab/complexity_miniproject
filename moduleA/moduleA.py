def dist(p1, p2):
    return ((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)**0.5

def insertionsort(arr,key):

    for i in range(1,len(arr)):
        pos = 0
        for j in range(0,i):
            if arr[j][key] <= arr[i][key]:
                pos +=1

        temp = arr[i]
        for i in range(i,pos,-1):
            arr[i] = arr[i-1]
        arr[pos] = temp

    return arr

def mergesort(arr,key, threshold=1):
    if len(arr) <=  threshold:
        return insertionsort(arr,key)

    mid = len(arr) //2
    left = mergesort(arr[:mid],key)
    right = mergesort(arr[mid:],key)

    i = j = 0
    res = []
    while i<len(left) and j<len(right):
        if left[i][key] < right[j][key]:
            res.append(left[i])
            i += 1
        else:
            res.append(right[j])
            j += 1
    res.extend(left[i:])
    res.extend(right[j:])

    return res

def quicksort(arr, key, threshold=1):
    if len(arr) <=  threshold:
        return insertionsort(arr,key)

    pivot = arr[-1][key]
    i = 0
    j = len(arr) - 2

    while i <= j:
        if arr[i][key] <= pivot:
            i += 1
        else:
            arr[i], arr[j] = arr[j], arr[i]
            j -= 1

    arr[i], arr[-1] = arr[-1], arr[i]

    return quicksort(arr[:i],key)+[arr[i]]+quicksort(arr[i+1:],key)

def count_inversions(arr, key):
    if len(arr) <=  1:
        return arr,0

    mid = len(arr) //2
    left,countL = count_inversions(arr[:mid],key)
    right,countR = count_inversions(arr[mid:],key)

    i = j = count = 0
    res = []
    while i<len(left) and j<len(right):
        if left[i][key] <= right[j][key]:
            res.append(left[i])
            i += 1
        else:
            res.append(right[j])
            j += 1
            count += len(left) - i
    res.extend(left[i:])
    res.extend(right[j:])

    count = count+countL+countR
    return res,count

def ClosestPair(points):

    points = mergesort(points,0)

    def help(points):

        n = len(points)

        if n <= 3:
            best = float("inf")
            pair = None

            for i in range(n):
                for j in range(i + 1, n):
                    d = dist(points[i], points[j])

                    if d < best:
                        best = d
                        pair = (points[i], points[j])

            return best, pair


        mid = n // 2

        Ld, Lpair = help(points[:mid])
        Rd, Rpair = help(points[mid:])

        if Ld < Rd:
            d = Ld
            pair = Lpair
        else:
            d = Rd
            pair = Rpair


        strip = []
        center = (points[mid - 1][0] + points[mid][0]) / 2
        # center = (points[0][0] + points[-1][0]) / 2
        for p in points:
            if center - d < p[0] < center + d:
                strip.append(p)

        # Sort strip by y
        strip = quicksort(strip,1)

        # Check at most 7 neighbours
        for i in range(len(strip)):
            for j in range(i + 1, min(i + 8, len(strip))):

                if strip[j][1] - strip[i][1] >= d:
                    break

                new_d = dist(strip[i], strip[j])

                if new_d < d:
                    d = new_d
                    pair = (strip[i], strip[j])

        return d, pair

    return help(points)

def bruteforce(points):
    best = float('inf')
    pair = None

    for i in range(len(points)):
        for j in range(i+1,len(points)):
            d = dist(points[i],points[j])
            if d<best:
                best = d
                pair = (points[i],points[j])

    return best, pair