"""Check the lab design offline. No connection to live devices is made."""
from pathlib import Path


def check(device, *blocks):
    config = (Path(__file__).parent / (device + ".txt")).read_text()
    for block in blocks:
        if block + "\n" not in config:
            raise SystemExit(f"Missing block in {device}.txt\n{block}")
    print(device, "passed the configuration checks")


for switch, vlans in [("SW1", [10, 10, 20]), ("SW2", [10, 20, 20])]:
    for port, vlan in enumerate(vlans, 1):
        check(switch, f"interface fa0/{port}\nswitchport mode access\nswitchport access vlan {vlan}")
    for port in ([1, 2] if switch == "SW1" else [1]):
        check(switch, f"interface g0/{port}\nswitchport mode trunk\nswitchport trunk allowed vlan 10,20")
check("Office", "interface g0/0\nno shutdown")
for vlan in (10, 20):
    check("Office", f"interface g0/0.{vlan}\nencapsulation dot1Q {vlan}\nip address 192.168.{vlan}.1 255.255.255.0")
