from modules.log_analyzer import analyze_logs

def test_log_analysis():
    errors = analyze_logs("logs/system.log")
    assert isinstance(errors, list) 