
"""UST Trainee Project -- Sprint 1 production CLI"""


def get_batch_info():
    return {
        "batch_name": "Python Training Batch",
        "trainee_count": 4,
        "start_date": "2026-12-08"
    }


def get_batch_summary():
    batch_info = get_batch_info()
    summary = (
        f"Batch: {batch_info['batch_name']}, "
        f"Trainees: {batch_info['trainee_count']}, "
        f"Start date: {batch_info['start_date']}"
    )
    return summary


def main():
    batch_info = get_batch_info()
    print(batch_info)
    print(get_batch_summary())


if __name__ == "__main__":
    main()
