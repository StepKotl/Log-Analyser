from __future__ import annotations
from log_analyzer.logObject import *
import json


# A custom list to track logs
class LogList():
    def __init__(self, log_list : list = []):
        self.level_count = {Level("ERROR") : 0, Level("WARNING") : 0, Level("INFO") : 0}
        self.list = []
        self.merge(log_list)
    
    # Add a new entry, and add it sorted
    def add(self, log):
        self.level_count[log.level] += 1
        self._addHelper(log, 0)

    # Binary insertion
    def _addHelper(self, log : Log, left : int, right : int | None = None):
        
        
        if right is None:
            right = len(self.list)

        # Base case: insertion position found
        if left >= right:
            self.list.insert(left, log)
            return

        mid = (left + right) // 2

        if log.timestamp < self.list[mid].timestamp:
            self._addHelper(log, left, mid)
        else:
            self._addHelper(log, mid + 1, right)

    # Merge a list of logs and a log_list together
    def merge(self, log_list : list | LogList):
        if type(log_list) == list:

            for log in log_list:
                self.add(log)
        else:
            for log in log_list.list:
                self.add(log)

    
    # Print the list
    def __repr__(self):
        return self.list
    
    # Converts the function to a JSON string
    def toJson(self):

        jsonDict = {
            "levels" : self.level_count,
            "error logs" : [i.toJson() for i in self.list]
        }
        return json.dumps(jsonDict)


if __name__ == "__main__":
    lst = LogList([Log("2026-01-01 10:32:46,ERROR,Database connection failed1"),
    Log("2026-01-15 10:32:44,ERROR,Database connection failed2"),
    Log("2026-01-15 10:32:45,ERROR,Database connection failed3")])


    print(lst.toJson())