class Money:
    def __init__(self, rub: int, kop: int) -> None  :
        self.rub = rub+kop
        self.kop = kop % 100
    def get_rub(self):
        return self.rub
    def get_kop(self):
        return self.kop



