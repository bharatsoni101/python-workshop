#WAP to Store word and its meaning in dictionary and display them
# table = "a piece of furniture with a flat top and one or more legs", "providing a level surface on which objects may be placed."
# cat = "a small domesticated carnivorous mammal with soft fur, a short snout, and retractile claws."

dictionary = {
    "table": "a piece of furniture with a flat top and one or more legs, providing a level surface on which objects may be placed.",
    "cat": "a small domesticated carnivorous mammal with soft fur, a short snout, and retractile claws."
}
print("Dictionary:", dictionary)

#WAP for give a list of subject for students. assume one class is for one subject. How manny classes are need to complete all subjects
subjects = ["python", "java", "C++", "python", "javascript", "java", "C++", "C", "java"]
unique_subjects = set(subjects)
print("Unique subjects:", unique_subjects)
num_classes = len(unique_subjects)
print("Number of classes needed to complete all subjects:", num_classes)


#WAP to enter marks of 2 subject in a dictionary and display them, start with empty dictionary
marks = {}
for i in range(2):
    subject = input("Enter subject name: ")
    score = int(input(f"Enter marks for {subject}: "))
    marks[subject] = score
print("Marks dictionary:", marks)


#WAP for finding out the way to store 9 and 9.0 in a set
num_set = {9, 9.0}
print("Set with 9 and 9.0:", num_set)
print("Length of the set:", len(num_set))  # Should be 1 because 9 and 9.0 are considered the same in a set

set2 = {"9", 9.0}
print("Set with '9' and 9.0:", set2)
print("Length of the set:", len(set2))  # Should be 2 because '9' (string) and 9.0 (float) are different

#by giving data type
set3 = {int(9), float(9.0)}
print("Set with int(9) and float(9.0):", set3)
print("Length of the set:", len(set3))  # Should be 2 because int(9) and float(9.0) are different types