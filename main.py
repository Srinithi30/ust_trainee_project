
"""UST Trainee Project -- Sprint 1 production CLI"""


def get_batch_info():
    return {
        "batch_name": "Python Training Batch",
        "trainee_count": 4,
        "start_date": "2026-12-08"
    }


def main():
    batch_info = get_batch_info()
    print(batch_info)


if __name__ == "__main__":
    main()
