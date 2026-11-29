import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from yinshuigongcheng.core import channel


def test_seeds_flow_to_reservoir():
    flows = {"irrigate": lambda s: dict(s, grown=True)}
    r = channel([{"id": 1, "channel": "irrigate"}, {"id": 2, "channel": "other"}], flows)
    assert len(r["routed"]) == 1 and r["routed"][0]["grown"]
    assert r["stranded"][0]["reason"] == "no_channel"


def test_broken_channel_strands_not_crashes():
    def boom(s): raise ValueError("渠塌")
    r = channel([{"id": 1, "channel": "bad"}], {"bad": boom})
    assert r["stranded"][0]["reason"] == "渠塌"
