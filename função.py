def estatistica(nums):
    total = sum(nums)
    media = total / len(nums)
    return total.media
t,m = estatistica ([8,9,7])
print(f'total:{t}, média:{m}')
t1,m1 = estatistica([1])
print(f"total:{t1},media:{m1}")