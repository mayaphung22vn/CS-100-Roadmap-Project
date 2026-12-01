def getUserInput():
    '''
    Get user information (name, GPA, SAT/ACT, college location preference)
    '''
    userInfo = {}   # Get user information into a dictionary

    userInfo["Name"] = input("Please enter your name: ") # Get user name

    userGPA = input("Please enter your high school GPA (0-4): ") # Get user's GPA

    while userGPA.isdecimal() == False or float(userGPA)>4.0 or float(userGPA)<0: # Check validity
        if userGPA.isdecimal() == False:
            if '.' in userGPA:
                gpaFloat = userGPA.split('.')
                if gpaFloat[0].isdecimal() == True and gpaFloat[1].isdecimal() == True:
                    userGPA = str(gpaFloat[0]) + '.' + str(gpaFloat[1])
                    userGPA = float(userGPA)
                    if userGPA < 4.0 and userGPA > 0.0:
                        break
        userGPA = input("Please enter a valid GPA (0-4): ")

    userGPA = float(userGPA)

    userInfo["GPA"] = userGPA #store in dictionary

    scorePref = input("Would you like to enter your SAT score, ACT score, or both?: ").strip().upper() # Input SAT/ACT or both
    
    while scorePref not in ["SAT","ACT","BOTH"]:
        scorePref = input("Invalid choice. Please enter SAT, ACT, or both: ").strip().upper()
    
    if scorePref == "ACT":
        userInfo["SAT"] = "None"
        userACT = input("Please enter your highest ACT score: ") # Get user's ACT
        while userACT.isnumeric() == False or int(userACT) < 1 or int(userACT) > 36:
            userACT = input("Invalid score. Please enter a valid ACT score (1-36): ")
        userInfo["ACT"] = int(userACT)

    elif scorePref == "SAT":
        userInfo["ACT"] = "None"
        userSAT = input("Please enter your highest SAT score: ") # Get user's SAT
        while userSAT.isnumeric() == False or int(userSAT) > 1600 or int(userSAT) < 400:
            userSAT = input("Invalid score. Please enter a valid SAT score (400-1600): ")
        userInfo["SAT"] = int(userSAT)

    elif scorePref == "BOTH":
        userACT = input("Please enter your highest ACT score: ")
        while userACT.isnumeric() == False or int(userACT) < 1 or int(userACT) > 36:
            userACT = input("Invalid score. Please enter a valid ACT score (1-36): ")
        userInfo["ACT"] = int(userACT) 
        userSAT = input("Please enter your highest SAT score: ")
        while userSAT.isnumeric() == False or int(userSAT) > 1600 or int(userSAT) < 400:
            userSAT = input("Invalid score. Please enter a valid SAT score (400-1600): ")
        userInfo["SAT"] = int(userSAT)
    return userInfo

def locationSorter(data):
    ''' 
    Only get schools in the region students want
    '''
    sheetLines = data

    #Sort states into four main regions
    westRegion = ['WA', 'OR', 'ID', 'WY', 'MT', 'NV', 'UT', 'CO', 'CA', 'AZ', 'NM', 'AK', 'HI']
    midwestRegion = ['ND', 'SD', 'MN', 'IA', 'MO', 'NE', 'KS', 'WI', 'IL', 'IN', 'OH', 'MI']
    northRegion = ['PA', 'NY', 'NJ', 'CT', 'ME', 'MA', 'RI', 'VT', 'NH']
    southRegion = ['DE', 'MD', 'VA', 'WV', 'NC', 'SC', 'GA', 'FL', 'AL', 'TN', 'KY', 'MS', 'LA', 'AR', 'OK', 'TX']
    collegeLst = []

    while True:
        regionGet = input('Please region that you wish to attend college in (West, Midwest, Northeast, South, or No preference): ') # Get student's preferred region
        validRegions = ['west', 'midwest', 'northeast', 'south', 'no preference']
        if regionGet.lower() in validRegions:
            break
        else:
            print('Please enter a valid region (West, Midwest, Northeast, South, or No preference: ')

    # Add colleges in the preferred region into a new list       
    if regionGet.lower() == 'west':
        for college in sheetLines[1:]:
            collegeSplitter = college.split(',')
            if collegeSplitter[1] in westRegion:
                collegeLst.append(collegeSplitter[0])

    elif regionGet.lower() == 'midwest':
         for college in sheetLines[1:]:
            collegeSplitter = college.split(',')
            if collegeSplitter[1] in midwestRegion:
                collegeLst.append(collegeSplitter[0])

    elif regionGet.lower() == 'northeast':
         for college in sheetLines[1:]:
            collegeSplitter = college.split(',')
            if collegeSplitter[1] in northRegion:
                collegeLst.append(collegeSplitter[0])

    elif regionGet.lower() == 'south':
         for college in sheetLines[1:]:
            collegeSplitter = college.split(',')
            if collegeSplitter[1] in southRegion:
                collegeLst.append(collegeSplitter[0])
    else:
        for college in sheetLines[1:]:
            collegeSplitter = college.split(',')
            collegeLst.append(collegeSplitter[0])
    return collegeLst


def calculation(userInfo,data,collegeLst):
    '''Calculate the chance of getting in'''

    userSAT = userInfo["SAT"]
    userACT = userInfo["ACT"]
    userGPA = userInfo["GPA"]
    result = []

    for row in data[1:]:
        SAT_score = 0
        ACT_score = 0
        testScore = 0

        elements = row.strip().split(",") #Separate the data in the csv file

        name = elements[0]

        if name not in collegeLst: #Check if the school name is in the sorted list based on location
            continue

        selectivity = float(elements[2]) 

        sat_25 = int(elements[3])
        sat_75 = int(elements[4])

        act_25 = int(elements[5])
        act_75 = int(elements[6])

        act_average = int(elements[7])
        sat_average = int(elements[8])

        if userSAT != "None": #Check if the user enters SAT score
            if userSAT >= sat_75:
                SAT_score = 100
            elif userSAT >= sat_average:
                SAT_score = 75
            elif userSAT >= sat_25:
                SAT_score = 50
            else:
                SAT_score = 25

        if userACT != "None": #Check if the user enters ACT score
                    if userACT >= act_75:
                        ACT_score = 100
                    elif userACT >= act_average:
                        ACT_score = 75
                    elif userACT >= act_25:
                        ACT_score = 50
                    else:
                        ACT_score = 25

        if SAT_score != 0 and ACT_score !=0:
            testScore = max(SAT_score,ACT_score)
        elif ACT_score == 0:
            testScore = SAT_score
        elif SAT_score == 0:
            testScore = ACT_score
            
        GPAScore = ((userGPA / 4.0) ** (2 - selectivity/100)) * 100 # Model to calculate the relative GPAscore based on student score and school's selectivity

        recommendation_score = round(testScore*0.4 + GPAScore*0.4 + selectivity*0.2,2) #Final percentage

        result.append([name, recommendation_score,selectivity])

    return result


def rank(result):
    #Sort schools from the highest to the lowest score
    result.sort(key=lambda info:info[1], reverse=True)

    reach = []
    target = []
    safety = []
    #Label schools as Safety, Target or Reach
    for school in result:
        score = school[1]
        selectivity = school[2]

        if selectivity < 20 or score < 65:
            status = "Reach"
            school.append(status)
            reach.append(school)
        elif selectivity >= 60 and score >= 80:
            status = "Safety"
            school.append(status)
            safety.append(school)
        else:
            status = "Target"
            school.append(status)
            target.append(school)

    finalResult = safety[:4] + target[:4] + reach[:2] # 4 safety, 4 target, and 2 reach schools

    if len(finalResult) < 10: #If it doesnt output 10 schools, add more school
        for school in result:
            if school not in finalResult:
                finalResult.append(school)
            if len(finalResult) == 10:
                break
    return finalResult

def collegeFinder():
    '''runs the full program using all of the previously established functions'''
    file_name = "data.txt"
    inF = open(file_name)
    data = inF.readlines()
    inF.close()
    userInfo = getUserInput()
    collegeLst = locationSorter(data)
    result = calculation(userInfo, data, collegeLst)
    topColleges = rank(result)
    print("----- Hi, " + userInfo["Name"] + "! Here are your top 10 recommended colleges: -----")
    for i in range(len(topColleges)):
        school = topColleges[i]
        print(f"{i+1}. {school[0]}")
        print(f"   Recommendation Score: {school[1]}")
        print(f"   Selectivity: {school[2]}")
        print(f"   Category: {school[3]}")

collegeFinder()
    
        
    


