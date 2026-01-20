from log_analyzer.logObject import *
from log_analyzer.logListObject import *

def FormatLogs(inputText : str):
    lst = LogList()
    for line in inputText.split("\n"):
        try:
            lst.add(Log(line))
        except LogParseError:
            pass

    return lst.toJson()

if __name__ == "__main__":
    with open("./tests/badEntry/in.txt", "r") as f: 
        print(FormatLogs(f.read()))
    