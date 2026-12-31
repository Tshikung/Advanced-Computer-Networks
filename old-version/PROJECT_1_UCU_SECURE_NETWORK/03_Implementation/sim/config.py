"""Starter parameters: replace with YOUR design and justify in the report."""
ZONES = {
    "ADMIN":    {"vlan": 10, "subnet": "10.{c}.10.0/24"},
    "STAFF":    {"vlan": 20, "subnet": "10.{c}.20.0/24"},
    "STUDENT":  {"vlan": 30, "subnet": "10.{c}.30.0/23"},
    "RESEARCH": {"vlan": 40, "subnet": "10.{c}.40.0/24"},
    "SERVERS":  {"vlan": 50, "subnet": "10.{c}.50.0/24"},
    "GUEST":    {"vlan": 60, "subnet": "10.{c}.60.0/23"},
    "QUARANTINE": {"vlan": 99, "subnet": "10.{c}.99.0/24"},
    "MGMT":     {"vlan": 100, "subnet": "10.{c}.100.0/24"},
}
CAMPUSES = {"Kampala": 1, "Mbale": 2, "Gulu": 3}
