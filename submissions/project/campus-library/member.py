class Member:
    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id

    def describe(self):
        return f"{self.name} ({self.member_id})"