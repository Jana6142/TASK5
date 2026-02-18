class Member:
    def _init_(self, name, membership_id):
        self.name = name
        self.__membership_id = membership_id # Private 
    def get_membership_id(self):
        return self.__membership_id
