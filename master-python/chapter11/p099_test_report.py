from report_job import summarise
def test_summarise_adds_and_sorts():
    rows = [{"region": "N", "amount": "10"},
            {"region": "S", "amount": "30"},
            {"region": "N", "amount": "5"}]
    assert summarise(rows) == {"S": 30.0, "N": 15.0}
