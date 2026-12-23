def main(start: int, end: int) -> _void:
    from inspect import _void
    import pathlib
    script_dir = pathlib.Path(__file__).parent.resolve()

    #Generates a number from -10 to 10 to add to the given int and create a line of text into the dictionary for it.
    def generate_from_first_number(first: int, dictionary_expressions_and_answers: dict, start: int, end: int) -> _void:
        for second in range(start, end):
                total = first + second
                line_to_add = ""
                line_to_add = f"{first}+{second}=?\n"
                dictionary_expressions_and_answers.update({line_to_add: total})
        return _void

    #Dictionary pairs of lines for the expressions and their answers
    dictionary_expressions_and_answers = {}
    for first in range(start, end):
        generate_from_first_number(first, dictionary_expressions_and_answers, start, end)

    #Write the lines we created to a data set and an answer set file in the same order
    data_file = open(script_dir / "smallNumberDataSet_HumanReadable", "w")
    answer_file = open(script_dir / "smallNumberDataKey_HumanReadable", "w")

    for expression in dictionary_expressions_and_answers:
        data_file.write(expression)
        answer_file.write(str(dictionary_expressions_and_answers[expression]) + "\n")

    #Close the files.
    data_file.close()
    answer_file.close()
if __name__ == "__main__":
    main(0, 10)