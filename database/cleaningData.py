
from datetime import datetime



def clean_train_data(raw_trains):
    
    clean_trains= set()
    seen = set()
    rejected_trains = set()

    duplicate_count=0

    for train in raw_trains:

        train_number = train[0]
        depature_date = train[1]
        train_type = train[2]
        commuterline = train[3]
        cancelled = train[4]


        if train_number is None:
            rejected_trains.add(train)
            continue
        train_number = int(train_number)

        try:
            datetime.strptime(depature_date, '%Y-%m-%d')

        except ValueError:
            rejected_trains.add(train)
            continue

        if commuterline == "":
            commuterline = None
        
        train_type= train_type.strip().upper()
        if not train_type:
            rejected_trains.add(train)
            continue
        

        try:
            cancelled = int(cancelled)
        except (ValueError, TypeError) as e:
            rejected_trains.add(train)
            continue

        if cancelled not in (0,1):
            rejected_trains.add(train)
            continue
        

        trainclean=(train_number, depature_date,train_type,commuterline,cancelled)
        
        key = (train_number, depature_date)


        if key in seen:
            duplicate_count += 1
            continue

        seen.add(key)
        clean_trains.add(trainclean)

    return clean_trains, rejected_trains, seen, duplicate_count


if __name__ == '__main__':
    
    raw_trains = [
    (70, "2026-11-20", " IC ", "", 0),
    (70, "2026-11-20", "IC", None, 0),
    (71, "2026-11-20", " s ", "S", "0"),
    (None, "2026-11-20", "IC", None, 0),
    (72, "20-11-2026", "IC", None, 0),
    (73, "2026-11-20", "", None, 0),
    (74, "2026-11-20", "IC", "", 2)
]

    clean_trains, rejected_trains, seen, duplicate_count= clean_train_data(raw_trains)

    print("the number of duplicate trains:", duplicate_count)
    print("-------Accepted trains--------")
    print(clean_trains)
    print("--------Rejected trains--------")
    print(rejected_trains)
    print('--------duplicate------------')
    print(seen)