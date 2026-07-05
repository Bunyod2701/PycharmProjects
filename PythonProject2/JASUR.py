
s1={
    "Ism":"Axror",
    "Yosh":"19",
    "Baho":"4.7"
};
s2={
    "Ism":"Abror",
    "Yosh":"19",
    "Baho":"4.7"
};
s3={
    "Ism":"Akmal",
    "Yosh":"19",
    "Baho":"3.2"
};
s4={
    "Ism":"Ozod",
    "Yosh":"19",
    "Baho":"2.9"
};
s5={
    "Ism":"Ali",
    "Yosh":"19",
    "Baho":"4.6"
};
students=[]
students.append(s1)
students.append(s2)
students.append(s3)
students.append(s4)
students.append(s5)

sorted_students = sorted(students, key=lambda s: s["Baho"])
for x in sorted_students:
    print(x["Ism"] ,x["Baho"])

