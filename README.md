## Log Analyzer
This Repository was made with the sole purpose of showing off my ability to create efficient, and clean code. 


-----
## Problem: Log File Analyzer 

You’re given a list of log entries in the format:

```
"2026-01-15 10:32:45,ERROR,Database connection failed"
```


Each entry has:
- a timestamp
- a log level (INFO, WARNING, ERROR)
- a message

### Task

Write a function that:

1. Parses the logs

2. Returns a summary dictionary with:

    1. count of each log level

    2. the log history

3. Ignores malformed log entries gracefully

Function Signature

``` python
def FormatLogs(logs: list[str]) -> dict:
    ...
```

Example Input

``` python
logs = [
    "2026-01-15 10:32:45,ERROR,Database connection failed",
    "2026-01-15 10:33:10,INFO,User logged in",
    "2026-01-15 10:35:02,WARNING,Disk space low",
    "bad log entry"
]

Example Output
{
    "levels": {
        "ERROR": 1, 
        "WARNING": 1, 
        "INFO": 1
    }, 
    "error logs": [
        {
            "time": "2026-01-15 10:32:45", 
            "level": "ERROR", 
            "message": "Database connection failed"
        }, 
        {
            "time": "2026-01-15 10:33:10", 
            "level": "INFO", 
            "message": "User logged in"
        }, 
        {
            "time": "2026-01-15 10:32:45", 
            "level": "WARNING", 
            "message": "Disk space low"
        }
    ]
}
```