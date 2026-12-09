<<<<<<< HEAD
"""UST Trainee Project -- Sprint 1 build"""
=======
"""UST Trainee Project -- production-ready CLI"""
>>>>>>> feature/update-docstring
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
