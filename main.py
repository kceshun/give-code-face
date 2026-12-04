#Grade Checker Program
math_score = int(input("Enter your grade for math: "))
computing_score = int(input("Enter your grade for computing: "))
fde_score = int(input("Enter your grade for FDE: "))

# Check for invalid scores
if math_score < 0 or math_score > 100 or computing_score < 0 or computing_score > 100 or fde_score < 0 or fde_score > 100:

    print("Invalid score. Scores must be between 0 and 100.")
    exit()
    
#Determine Mathematics grade

if   math_score >= 80:
    print ("Mathematics: A - Pass")
    
elif  math_score >= 70:
        print("Mathematics: B - Pass")
elif  math_score >= 60:
        print("Mathematics: C - Pass")
elif  math_score >= 50:
        print("Mathematics: D - Pass")
else:
    print ("Mathematics: F - Fail")
    
 #Determine Computing grade

if computing_score >= 80:
              print ("Computing: A - Pass")
elif  computing_score >= 70:
                 print("Computing : B - Pass")
                
       
elif    computing_score >= 60:
                print("Computing : C - Pass")
                
elif    computing_score >= 50:
        print("Computing : D - Pass")  
            

else:
    print ("Computing: F - Fail")

#Determine FDE grade


if  fde_score >= 80:
              print ("FDE: A - Pass")
            
elif fde_score >= 70:
              print ("FDE: B - Pass")
elif fde_score >= 60:
              print ("FDE: C - Pass")
elif fde_score >= 50:
              print ("FDE: D - Pass")
else:
    print ("FDE: F - Fail")

#Calculate the average score
average =(math_score + computing_score + fde_score) / 3
print("Average score:", average)

#Determine the overall verdict
if math_score >= 50 and computing_score >= 50 and fde_score >= 50:
    print("Overall verdict: Pass")
else:
    print("Overall verdict: Fail")
