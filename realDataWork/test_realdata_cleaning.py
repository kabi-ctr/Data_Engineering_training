import json_extraction
from datetime import datetime


def cleaning_data(traindata):

    rejected_train = []
    clean_train = []

    for train in traindata:

        trainNumber = train.get("train_number")
        departure_date = train.get("departure_date")
        train_type = train.get("train_type")
        commuter_line = train.get("commuterLine")
        train_category = train.get("train_category")
        cancelled = train.get("cancelled")

        # Validate train number
        try:
            trainNumber = int(trainNumber)
        except (TypeError, ValueError):
            rejected_train.append(train)
            continue

        if trainNumber <= 0:
            rejected_train.append(train)
            continue

        # Validate departure date
        try:
            datetime.strptime(departure_date, "%Y-%m-%d")
        except (ValueError, TypeError):
            rejected_train.append(train)
            continue

        # Validate train type
        if not isinstance(train_type, str):
            rejected_train.append(train)
            continue

        train_type = train_type.strip().upper()

        if not train_type:
            rejected_train.append(train)
            continue

        # Clean commuter line
        if isinstance(commuter_line, str):
            commuter_line = commuter_line.strip()

            if commuter_line == "":
                commuter_line = None

        # Validate cancellation status
        if isinstance(cancelled, bool):
            cancelled = int(cancelled)

        elif isinstance(cancelled, int) and cancelled in (0, 1):
            pass

        else:
            rejected_train.append(train)
            continue

        # Validate train category
        if isinstance(train_category, str):
            train_category = train_category.strip()
        else:
            rejected_train.append(train)
            continue

        if not train_category:
            rejected_train.append(train)
            continue

        # Create cleaned record
        cleaned_record = {
            "train_number": trainNumber,
            "departure_date": departure_date,
            "train_type": train_type,
            "commuter_line": commuter_line,
            "train_category": train_category,
            "cancelled": cancelled
        }

        clean_train.append(cleaned_record)

    return clean_train, rejected_train


if __name__ == "__main__":

    train_data = json_extraction.cleaned_trains

    clean_train, rejected_train = cleaning_data(train_data)

    print("------ Data quality report ------")
    print("Raw records:", len(train_data))
    print("Cleaned records:", len(clean_train))
    print("Rejected records:", len(rejected_train))