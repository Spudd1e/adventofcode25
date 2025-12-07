

from time import sleep


def main():
    with open("input.txt") as file:
        file_input = file.readline()
        pairs = file_input.split(",")
        task1_total = 0
        task2_total = 0
        for pair in pairs:
            start, end = pair.split("-")[0], pair.split("-")[1]
            for id in range(int(start), int(end) + 1):
                string_id = str(id)
                digit_length = len(string_id)
                if digit_length % 2 == 0:
                    first_half = string_id[:int((len(string_id)/2))]
                    second_half = string_id[int((len(string_id)/2)):]
                    if first_half == second_half:
                        task1_total += id
                for idx in range(1, digit_length):
                    count = digit_length//idx
                    if digit_length % idx == 0 and (string_id[:idx] * count) == string_id and count >= 2:
                        task2_total += id
                        break

        print(task1_total)
        print(task2_total)


if __name__ == "__main__":
    main()
