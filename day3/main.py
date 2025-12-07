def main():
    with open("test_input.txt") as file:
        sum = 0
        for line in file:
            cleanLine = line.strip()
            sum += get_largest(cleanLine)
    print(sum)

def get_largest(bank: str) -> int:
    batteries = list(bank)
    print(batteries)
    highest = 0
    for battery in batteries:
      for x in range(batteries.index(battery), len(batteries)):
          result = battery + batteries[x]

          int_result = int(result)
          if int_result > highest:
              print(result, highest)
              highest = int(result)
    print(int_result, result)
    return int(result)
        


if __name__ == "__main__":
    main()
