import json_extraction
from datetime import datetime



def cleaning_data(traindata):
        
    rejected_train = list()
    clean_train = list()
    
    for train in traindata:
    
        trainNumber = train.get("train_number")
        depature_date = train.get("departure_date")
        train_type = train.get("train_type")
        commuter_line = train.get("commuterLine")
        train_category = train.get('train_category')
        cancelled = train.get('cancelled')

        try:
            trainNumber = int(trainNumber)
        
        except (TypeError, ValueError) as e:
            rejected_train.append(train)
            continue

        try:
            datetime.strptime(depature_date, '%Y-%m-%d')
        
        except (ValueError,TypeError) as e:
            rejected_train.append(train)
            continue


        train_type = train_type.strip().upper()
        if not train_type:
            rejected_train.append(train)
            continue

        
        if commuter_line== None or commuter_line.strip() == "" :
            commuter_line = None


        try:
            cancelled = int(cancelled)
            if cancelled not in (0,1):
                rejected_train.append(train)
                continue
        except (TypeError, ValueError) as e:
            rejected_train.append(train)
            continue

        if isinstance(train_category, str):
            train_category= train_category.strip()
        else:
            rejected_train.append(train)
            continue

        train = {"train_number": trainNumber,
                "departure_date": depature_date, "train_type" : train_type, 
                "commuter_line" : commuter_line, "train_category" : train_category, "cancelled":cancelled}

        clean_train.append(train)
        
    return clean_train, rejected_train

def get_clean_train():
    train_data = json_extraction.cleaned_trains
    clean_train, rejected_train = cleaning_data(train_data)

    return clean_train, rejected_train



if __name__== "__main__":

    clean_train, rejected_train = get_clean_train()
    
    print("------ Data quality report ------")
    print("Cleaned records:", len(clean_train))
    print("Rejected records:", len(rejected_train))
