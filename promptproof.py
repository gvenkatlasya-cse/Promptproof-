test_cases=[{"QUESTION": "Can i get a refund?","EXPECTED":"Yes","AI_ANSWER":"Yes"},
            
            {"QUESTION":"Is delivery available?","EXPECTED":"YES","AI_ANSWER":"No"},
            
            {"QUESTION":"Can i return this item?","EXPECTED":"YES","AI_ANSWER":"Yes"},
            
            {"QUESTION":"Is cash on delivery available?","EXPECTED":"YES","AI_ANSWER":"No"},
            
            {"QUESTION":"Can i cancel after shipping?","EXPECTED":"YES","AI_ANSWER":"Yes"}]
passed=0
failed=0
for test in test_cases:
    question=test["QUESTION"]
    expected=test["EXPECTED"]
    actual=test["AI_ANSWER"]

    print("\nQUESTION:",question)
    print("\nEXPECTED:",expected)
    print("\nAI ANSWER:",actual)
    if expected==actual:
        print("result:pass")
        passed+=1
    else:
        print("result:fail")
        failed+=1
print("---------PROMPTPROOF REPORT-----------")
print("Total test cases:",len(test_cases))
print("PASSED:",passed)
print("FAILED:",failed)

if len(test_cases)>0:
    accuracy=(passed / len(test_cases))*100
    print("pass percentage/rate:",accuracy)
