#a college wants to automate scholarship eligibility or not 
def check_scholarship(student):
   if student['marks']>=85 and student ['attendance']>=90 and student['family_income']<=500000:
    return f" {student['name']} is eligible for scholarship"
   else:
     return f" {student['name']} is not eligible for scholarship"
   student1=[
     {"name":"leela","marks":90,"attendance":95,"family_income":400000},
     {"name":"ram","marks":80,"attendance":85,"family_income":600000}
   ]
   for student in student1:
    print(check_scholarship(student))