# CS-100-Roadmap-Project

CPG College Fndr helps high school students self-assess their chance of getting into colleges based on GPA, SAT/ACT. They can tailor the college list based on their preferred location. The program will label Safety, Target and Reach schools for students so that they can strategically prepare their application. 
  
This program takes the user’s inputs, including their name, SAT/ACT score, GPA, and college location preferences. The program then gets the data from a csv file of different colleges’ location, their SAT and ACT scores, and acceptance rate. A function will calculate the chance of getting in for the students based on their input. If the SAT and/ or ACT score is greater than the 75th percentile the test score variable will be 100, 75 if its over average, 50 if its over 25th percentile and below 25th percentile is 25.
  
The GPA score is determined by the following formula:
 
 	 GPAScore = 100(studentGPA/4)**2(selectivity/100)
  
First it normalizes the GPA to a scale of 0 to 100. The exponent represents the fact that as the school gets more selective (acceptance rate approaches 0), the variable GPAScore will decrease. 2-selectivity 100 = 1 +(1-selectivity 100) (we add 1 because we want the exponent to range from 1-2 so that GPAScore will decrease as the exponent increases). The final score is determined 40% by the test score, 40% by the gpa, and 20% by the school's selectivity.
  
The output will print 2 reach schools (will be difficult for the user to get into, but maybe possible), 4 safety schools (near guaranteed for the user to be accepted if they apply), and 4 target schools (schools that are “just right” for the user based on their inputs). The aim of the program is to predict the chance of a student (the user) getting accepted to different colleges with relative accuracy, to be used as a tool for the student to find and later apply to the colleges in the program output. Our program is now currently based only on academic performance. 
  
In order to run the program, simply execute the code in python. The program will automatically ask for your user inputs. Give your inputs according to the prompts on screen, and the program will output a list of colleges as explained above. You may do with this list what you wish, with the idea of the program being that you can then further research the schools recommended to you and then apply to them independently.

The main features of this program are calculating the user’s percentile based on GPA and test scores in relation to the student body average at each university, and then filtering the universities in the list based on the user’s relative percentile and the location of the college in relation to the user’s preferred range. The program then returns a list of the most relevant/applicable colleges to the user based on these inputs.
		
We tested this program ourselves by running our code in python, then entering different inputs and running the program to see what results we would get to make sure there were no problems running the code.
  
We divided up the work evenly amongst the group. Wren did the code for collecting the user inputs for name, user GPA, user SAT and/or ACT scores, and debugged it/tested it. Evelyn did the code for our stretch goal, taking the user’s region preference and adding valid colleges that match the preference to the new list, and also assisted with the debugging process. Ha did the code for calculating percentile, ranking the schools based on the user’s percentile, and then outputting the final list of recommended schools to apply to.
  
We used AI to help design a mathematical model (equation) to calculate relative GPA score from user inputted score and the selectivity of the school being evaluated. We did not use AI for any of the coding or other brainstorming, just the math equation.
