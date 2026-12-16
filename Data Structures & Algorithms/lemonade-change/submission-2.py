class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        # have counts of 5s, 10s, 20s
        # if they give us a 5, store a 5
        # if they give us a 10, store 10 AND give 5
        # if they give us a 20, store 20 AND give 5 and 10
        fives = 0
        tens = 0
        twenties = 0

        for bill in bills:
            if bill == 5:
                fives += 1
            elif bill == 10:
                if fives == 0:
                    return False

                fives -= 1

                tens += 1
            elif bill == 20: # If we don't have 3 or more fives or we dont have 1 five and 1 ten
                if (fives < 3) and (fives < 1 or tens < 1):
                    return False

                if fives >= 3:
                    fives -= 3
                else:
                    fives -= 1
                    tens -= 1

                twenties += 1

            print("fives: ", fives)
            print("tens: ", tens)
            print("twenties: ", twenties)
        return True