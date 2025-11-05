class Vacancy:
    def __init__(self, name: str, url: str, salary: dict, requirement: str):
        self.name = name
        self.url = url
        if salary is None:
            salary = "не указана"
        else:
            if salary["from"] is None:
                salary["from"] = 0
            if salary["to"] is None:
                salary["to"] = 0
        self.salary = salary
        self.requirement = requirement

    def __str__(self):
        return f"{self.name} - {self.salary}"

    def __eq__(self, other):
        if self.__cmp__(other) == 0:
            return True
        return False

    def __ne__(self, other):
        return not self.__eq__(other)

    def __lt__(self, other):
        if self.__cmp__(other) < 0:
            return True
        return False

    def __le__(self, other):
        if self.__cmp__(other) <= 0:
            return True
        return False

    def __gt__(self, other):
        if self.__cmp__(other) > 0:
            return True
        return False

    def __ge__(self, other):
        if self.__cmp__(other) >= 0:
            return True
        return False

    def __cmp__(self, other):
        if type(self.salary) is str and type(other.salary) is str:
            return 0
        elif type(self.salary) is str and type(other.salary) is not str:
            return -1
        elif type(self.salary) is not str and type(other.salary) is str:
            return 1
        elif self.salary["to"] == other.salary["to"]:
            if self.salary["from"] == other.salary["from"]:
                return 0
            elif self.salary["from"] > other.salary["from"]:
                return 1
            else:
                return -1
        elif self.salary["to"] > other.salary["to"]:
            return 1
        else:
            return -1
