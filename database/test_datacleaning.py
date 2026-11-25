from cleaningData import clean_train_data

def test_valid_train():

    raw_trains = [ (70, "2026-11-20", " IC ", "", 0),(70, "2026-11-20", " IC ", "", 0),
        (70, "2026-11-20", "IC", None, 0),
        (71, "2026-11-20", " s ", "S", "0"),
        (None, "2026-11-20", "IC", None, 0),
        (72, "20-11-2026", "IC", None, 0)
                  ]
    clean_trains, rejected_trains, seen, duplicate_count= clean_train_data(raw_trains)

    assert len(clean_trains) == 2
    assert len(rejected_trains) == 2
    assert duplicate_count == 2
    assert (70, "2026-11-20") in seen
    assert  (70, "2026-11-20", "IC", None, 0) in clean_trains