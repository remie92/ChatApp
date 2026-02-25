class Message:
    def __init__(self,person="Missing_Name",text="Missing_message"):
        self.person=person
        self.message=text

    def get_person(self):
        return self.person
    def get_message(self):
        return self.message