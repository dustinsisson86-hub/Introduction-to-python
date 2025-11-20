report_card = {
    'grades': [90,88,85],
    'subject': 'Mathematics',
    'name':'Ben Rule',

}
# Print student's name and subject
print(f"Student: {report_card['name']}")
print(f"Subject: {report_card['subject']}")

#calculates the average of three grades
average=sum(report_card['grades'])/len(report_card['grades'])

#adds new key with calculated result
report_card['average']=average

#prints the average
print(f'Average Grade:{average}')

#determines the performance level on average
if average >= 90:
    print('Excellent')
elif average >= 70:
    print('Good Job')
else:
    print('Needs Improvement')
    
# Remove the "subject" key and print the updated dictionary
report_card.pop('subject')
print(report_card)

