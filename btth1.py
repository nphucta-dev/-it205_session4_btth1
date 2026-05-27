"""
Input: tổng số tiền ban đầu của hóa đơn
Output: số tiền thực tế khách phải trả print(totalCost - disCount)
P: totalCost = int(input())
disCount = 0
if totalCost > 500000
    disCount = totalCost * 0.1
"""


disCount = 0
totalCost = int(input("Nhập vào tổng cost: "))

if totalCost >= 500000:
    disCount = totalCost * 0.1

print("số tiền khách phải trả là: ",totalCost - disCount )

