student_data = {'id1':{'name':'Fred', 'grade':6, 'subjects': ["math","Science","history"]},
                'id2':{'name':'Jason', 'grade':6, 'subjects': ["math","Science","history"]},
                'id3':{'name':'Mark', 'grade':6, 'subjects': ["math","Science","history"]},
                'id4':{'name':'Mark', 'grade':6, 'subjects': ["math","Science","history"]}}

dict = {}

for i,j in student_data.items():
    if j not in dict.values():
        dict[i] = j
print(dict)
