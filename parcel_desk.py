"""STUDENT-DESIGNED CLASS: Campus Parcel Pickup Desk.

Design and implement the class ParcelDesk completely on your own.
No class, attribute or method skeleton is supplied in this file.

Required public interface (see exam handout and test_system.py):

    ParcelDesk()
    register(tracking_id: str, owner: str) -> Parcel
    find(tracking_id: str) -> Parcel
    pending_for(owner: str) -> list[str]
    pickup(tracking_id: str, owner: str) -> str
    history() -> list[str]
    __len__() -> int

Receipts are strings such as "Receipt #1: PK-10 (Mali)".
No PickupRecord class exists in this revised two-class exam.

You may import Parcel from parcel.py and choose your own private data
structures, validation, and helper methods.  Do not edit test_system.py.
"""

# Write the entire ParcelDesk class below.
class ParcelDesk:
    def __init__(self):
        self.desk = []

    def register(self, id, owner):
        self.desk.append[id, owner]

    def find(self, id):
        for i in self.desk:
            if id == self.desk[i][0]:
                return self.desk[i]
            raise KeyError

    def peding_for(self, owner):
        ls = []
        for i in self.desk:
            ls.append(i[0])
        return ls

    def pickup(self, id, owner):
        pass

    def history(self):
        history = []
        for j in len(self.desk):
            history.append(f"Receipt #{j+1}: {self.id} ({self.owner})")
        return history

    def __len__(self, desk):
        return desk