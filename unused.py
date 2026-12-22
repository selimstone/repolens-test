def unused_function():
    message = "This file should be detected as unused."
    return message

class UnusedService:
    def run(self):
        return unused_function()
