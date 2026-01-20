import datetime
from enum import StrEnum

# Custom Exception
class LogParseError(Exception):
    def __init__(self, message : str, line : str | None = None):
        super().__init__(message)
        self.line = line

# Level Enumeration
class Level(StrEnum):
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"

# Main Log Class
class Log():
    def __init__(self, log_str : str = "", datetimeFormat : str = "%Y-%m-%d %H:%M:%S"):
        log = log_str.split(",")
        
        # Parse Input
        try:
            self.timestamp_str = log[0]
            self.timestamp = datetime.datetime.strptime(log[0], datetimeFormat)
            self.level_str = log[1]
            self.level = Level(log[1].upper())
            self.message = ",".join(log[2:])

        # Fail on not enough commas to separate data
        except IndexError:
            raise LogParseError(f"Log \"{log_str}\" failed to be parsed")
        
        # Fail to parse Timestamp
        except ValueError:
            raise LogParseError(f"Log \"{log_str}\" failed due to a bad timestamp")
    
    # Return the initial string when printing 
    def __repr__(self):
        return(f"{self.timestamp_str},{self.level_str},{self.message}")
    
    def toJson(self):
        return {"time" : self.timestamp_str, "level" : self.level_str, "message" : self.message}


if __name__ == "__main__":
    print(Log("2026-01-15 10:32:45,ERROR,Database connection failed"))
