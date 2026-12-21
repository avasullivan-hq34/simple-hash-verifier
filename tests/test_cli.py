from hash_verifier.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_f7370c():
    raw = [" cache ", "nord\n", "  ", "relay"]
    assert process_data(raw) == ["cache", "nord", "relay"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ","
    assert run_diagnostic(verbose=False) == 0
