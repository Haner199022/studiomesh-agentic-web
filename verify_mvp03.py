#!/usr/bin/env python3
"""Automated end-to-end verification of StudioMesh Dual-Origin MVP 0.3 conformance."""
import json
import os
import urllib.request
from run_dual_origin import start_server

BASE = os.path.dirname(os.path.abspath(__file__))

def main():
    s_a = start_server(os.path.join(BASE, "site-a-director"), 18090, "TEST-A")
    s_b = start_server(os.path.join(BASE, "site-b-pricing-peer"), 18091, "TEST-B")
    try:
        # 1. Verify Origin A manifest & Neuro SAN graph
        req_a = urllib.request.Request("http://127.0.0.1:18090/agent-manifest.json")
        with urllib.request.urlopen(req_a, timeout=5) as r:
            assert r.status == 200
            assert r.headers.get("Access-Control-Allow-Origin") == "*"
            ma = json.loads(r.read().decode())
        assert ma["spec_version"] == "0.3"
        assert ma["peer_policy"]["require_explicit_user_consent"] is True
        assert ma["peer_policy"]["sly_data_default"] == "deny"

        net_a = json.loads(urllib.request.urlopen("http://127.0.0.1:18090/networks/creative-director.json", timeout=5).read().decode())
        assert net_a["metadata"]["front_agent"] == ma["networks"][0]["front_agent"]
        assert net_a["sly_data_policy"]["default"] == "deny"

        # 2. Simulate Cross-Origin fetch from Origin A -> Origin B
        req_b = urllib.request.Request(
            "http://127.0.0.1:18091/agent-manifest.json",
            headers={"Origin": "http://localhost:18090"},
        )
        with urllib.request.urlopen(req_b, timeout=5) as r:
            assert r.status == 200
            assert r.headers.get("Access-Control-Allow-Origin") == "*"
            mb = json.loads(r.read().decode())
        assert mb["origin_role"] == "peer_provider"

        net_b = json.loads(urllib.request.urlopen("http://127.0.0.1:18091/networks/production-pricing-peer.json", timeout=5).read().decode())
        assert net_b["metadata"]["front_agent"] == mb["networks"][0]["front_agent"]
        assert "client_budget_cap" not in net_b["sly_data_policy"]["accepted_inbound_fields"]

        print("ALL DUAL-ORIGIN MVP 0.3 CHECKS PASSED (Origin A -> Origin B CORS, Neuro SAN schemas, sly_data deny-by-default).")
    finally:
        s_a.shutdown()
        s_b.shutdown()

if __name__ == "__main__":
    main()
