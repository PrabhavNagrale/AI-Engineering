# class Solution:
#     def pattern2(self , n):
#         for i in range( n ):
#             for j in range( n - i ):   
#                    print(j + 1, end ="")
#             print()
           
# Solution().pattern2(5)

class Solution:
    def pattern2(self , n):
        for i in range( n ):
            #for space
              for j in range( n - i - 1):   
                   print(" ")
            #star
              for j in range(2 * i + 1):
                   print ("*")
              print("\n")
              

            #space
              #  for j in range(n - i + 1):   
              #      print(" ",)
              # print()

           
Solution().pattern2(5)