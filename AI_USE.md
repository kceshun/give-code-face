Platform used: Claud.ai.

Prompts in order:
1.	Here is my python program. Build a simple, mobile-friendly web page that does exactly the same thing. Keep every rule, number, grading range and condition from my python code the same. Provide an input field where the user can enter their score. Include a "Check Grade" button that allows the user to submit their score. Display the corresponding grade and message based on the conditions in my Python program. Handle invalid scores exactly as my Python program does. Make the interface simple, clean, readable and easy to use on both mobile phones and computers. Use HTTML, CSS and JavaScript to build the web page. Do not add new features or change the original logic of my program. Provide the complete working code in a single HTML file. Here is my python program:
   
```python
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
```
Explanation: Generated the Grade Checker web application.


2.	Remove the duplicate FDE input field so that there are only three input fields, Mathematics, Computing and FDE. Keep all grading rules and conditions unchanged.
Explanation: The app went from containing two FDE input field to only one.

3.	Change the labels of the input fields to "Enter your Mathematics score," "Enter your Computing score" and "Enter your FDE score." Do not change the functionality of the application
Explanation: Changed and improved the wording of the input field labels.

4.	Change the colour scheme of the Grade Checker to navy blue and light blue with a white functionality and grading rules unchanged.
Explanation: Changed the colour scheme of the application.

5.	Make the existing invalid score message more noticeable by displaying it in red below the input fields. Keep the original validation rules unchanged and do not add new features.
Explanation: Improved the visibility of the invalid score warning by displaying it in red below the input fields.

6.	Update the Grade Checker to calculate and display the average score of Mathematics, Computing and FDE by adding the three scores and dividing the total by 3. Display the average score immediately before the  overall verdict, just as my corrected python does. Keep all other rules, validation conditions, colors and layout unchanged.
Explanation: Added the calculation and display of the average score before the overall pass or fail verdict, ensuring that it was consistent with the corrected python program.

7. Updated Python code submitted to Claude
   
```python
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
```

This is the updated python

Explanation: Provided the corrected Python code to Claude to ensure that the web application matched the updated program, including the average calculation and Computing grading logic.
