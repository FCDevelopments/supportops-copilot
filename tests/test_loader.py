from pathlib import Path
from src.loader import load_tickets


def test_load_tickets_reads_sample_file() -> None:
    sample = Path("supportops-copilot/sample_data/tickets_sample.csv")
    df = load_tickets(str(sample))
    assert len(df) > 0
    assert "ticket_id" in df[0]
