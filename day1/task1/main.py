class Lock:
    position: int
    hit_0 = 0
    def __init__(self, start: int):
        self.position = start

    def rotate(self,distance: int):
        newPos = (self.position + distance) % 100
        wrapCount = abs((self.position + distance) // 100)
        if wrapCount != 0:
            self.hit_0 += wrapCount
        # if newPos == 0:
        #     self.hit_0 += 1
        self.position = newPos

def main():
    lock = Lock(50)
    with open("../input.txt") as file:
        for line in file:
            direction = line[0]
            distance = line[1:]
            match (direction):
                case "R":
                    lock.rotate(int(distance))
                case "L":
                    lock.rotate(-int(distance))
    print(lock.position)
    print(lock.hit_0)


if __name__ == "__main__":
    main()
