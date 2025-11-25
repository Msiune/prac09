"""
CP1404/CP5632 Practical
band class
"""


class Band:

    def __init__(self, name=''):
        """initialize band class"""
        self.name = name
        self.members = []

    def __str__(self):
        return f"{self.name} members {self.members}"

    def __repr__(self):
        return str(vars(self))

    def add(self,member):
        """Add a member to the band"""
        self.members.append(member)

    def play(self):
        format_members = []
        for member in self.members:
            format_members.append(member.play())
        return "\n".join(format_members)
