from heapq import heappush, heappop


class RecentCounter:
    def __init__(self):
        self.hp = []
        return

    def ping(self, t: int) -> int:
        heappush(self.hp, t)
        while t - self.hp[0] > 3000:
            heappop(self.hp)
        return len(self.hp)


def test_recent_counter():
    obj = RecentCounter()
    assert obj.ping(1) == 1, 'wrong result'
    assert obj.ping(100) == 2, 'wrong result'
    assert obj.ping(3001) == 3, 'wrong result'
    assert obj.ping(3002) == 3, 'wrong result'


if '__main__' == __name__:
    test_recent_counter()
