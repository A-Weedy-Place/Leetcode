class Solution(object):
    def maximumUnits(self, boxTypes, truckSize):
        total = 0

        while truckSize > 0 and len(boxTypes) > 0:
            largest = 0
            largest_index = 0

            for i in range(len(boxTypes)):
                if boxTypes[i][1] > largest:
                    largest = boxTypes[i][1]
                    largest_index = i

            boxes = min(boxTypes[largest_index][0], truckSize)

            total += boxes * largest
            truckSize -= boxes

            del boxTypes[largest_index]

        return total
    
    
# I used chatgot to complete my algo since i was running short on time tho it was a stupid On2 algo even tho greedy so pathetic very indeed