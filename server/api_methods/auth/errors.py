class WrongPasswordException(BaseException):
    def __init__(self, *args):
        super().__init__(*args) # custom Exception (just for semantics)

class JWTException(BaseException):
    def __init__(self, *args):
        super().__init__(*args) 

class UserNotFoundException(BaseException):
    def __init__(self, *args):
        super().__init__(*args) 
