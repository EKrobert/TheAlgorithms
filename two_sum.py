#Trouver deux nombres dans un tableau qui donnent une somme cible. 
# EXEMPLE: nums = [2,7,11,15] target = 9  Sortie attendue : [0,1]
numbers = [1,8,10,21,5,3,7]
target = 13
def two_sum(numbers, target):
    for i in range(len(numbers)):
        for j in range(i+1, len(numbers)):
            if numbers[i] + numbers[j] == target:
                return [i, j]
print(two_sum(numbers, target))