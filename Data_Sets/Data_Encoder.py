def main() -> None:
    import pathlib
    keylength = 10
    symbol_chart = [" ", "+", "-", "=", "?", "/"]
    script_dir = pathlib.Path(__file__).parent.resolve()
    with open(script_dir / "Encoded_INPUT_Dataset.txt", "w") as new_data_file:
                    pass
    with open(script_dir / "Encoded_OUTPUT_Dataset.txt", "w") as new_data_file:
                    pass
    with open(script_dir / "smallNumberDataKey_HumanReadable", "r") as data_file:
        for line in data_file:
            new_data_line = ""
            clean_line = line.strip()
            if len(clean_line) > keylength:
                print(f"Line is too long: {clean_line}")
                pass
            else:
                while len(clean_line) < keylength:
                    clean_line += " "
            for i in range(len(clean_line)):
                found = False
                for j in range(len(symbol_chart)):
                    if clean_line[i] == symbol_chart[j]:
                        found = True
                        new_data_line += str(j+100)
                        if i < len(clean_line)-1:
                            new_data_line += " "
                if not found:
                    new_data_line += str(clean_line[i])
                    if i < len(clean_line)-1:
                        new_data_line += " "
            with open(script_dir / "Encoded_OUTPUT_Dataset.txt", "a") as new_data_file:
                new_data_file.write(new_data_line + "\n")
    with open(script_dir / "smallNumberDataSet_HumanReadable", "r") as data_file:
        for line in data_file:
            new_data_line = ""
            clean_line = line.strip()
            if len(clean_line) > keylength:
                print(f"Line is too long: {clean_line}")
                pass
            else:
                while len(clean_line) < keylength:
                    clean_line += " "
            for i in range(len(clean_line)):
                found = False
                for j in range(len(symbol_chart)):
                    if clean_line[i] == symbol_chart[j]:
                        found = True
                        new_data_line += str(j+100)
                        if i < len(clean_line)-1:
                            new_data_line += " "
                if not found:
                    new_data_line += str(clean_line[i])
                    if i < len(clean_line)-1:
                        new_data_line += " "
            with open(script_dir / "Encoded_INPUT_Dataset.txt", "a") as new_data_file:
                new_data_file.write(new_data_line + "\n")
if __name__ == "__main__":
    main()