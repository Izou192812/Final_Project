from process import read_csv, normalize_processes


def main():
    processes = read_csv("input_sample.csv")
    processes = normalize_processes(processes)

    for p in processes:
        print(p)


if __name__ == "__main__":
    main()
