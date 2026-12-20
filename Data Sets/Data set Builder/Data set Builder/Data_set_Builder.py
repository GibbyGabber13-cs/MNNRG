from inspect import _void

#Generates a number from -10 to 10 to add to the given int and create a line of text into the dictionary for it.
def generate_from_first_number(first: int, dictionary_expressions_and_answers: dict) -> _void:
    for second in range(-10, 10):
            total = first + second
            line_to_add = ""
            line_to_add = f"{first}+{second}=?\n"
            dictionary_expressions_and_answers.update({line_to_add: total})
    return _void

#Dictionary pairs of lines for the expressions and their answers
dictionary_expressions_and_answers = {}
for first in range(-10, 10):
    generate_from_first_number(first, dictionary_expressions_and_answers)

#Write the lines we created to a data set and an answer set file in the same order
data_file = open("smallNumberDataSet_HumanReadable", "w")
answer_file = open("smallNumberDataKey_HumanReadable", "w")

for expression in dictionary_expressions_and_answers:
    data_file.write(expression)
    answer_file.write(str(dictionary_expressions_and_answers[expression]) + "\n")

#Close the files.
data_file.close()
answer_file.close()
