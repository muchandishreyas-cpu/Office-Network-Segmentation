# Office Network Segmentation

**Status** — Configuration files prepared. Packet Tracer testing pending. Record actual observations in [results.md](results.md).

![Topology](map.png)

## 1. Wire six PCs, two switches and one router

Connect SW1 G0/1 to SW2 G0/1. Connect SW1 G0/2 to Office G0/0. Leave the router unconfigured for the first test.

| PC | Switch port | IP address | Gateway |
|---|---|---|---|
| HR1 | SW1 Fa0/1 | 192.168.10.11 | 192.168.10.1 |
| HR2 | SW1 Fa0/2 | 192.168.10.12 | 192.168.10.1 |
| FIN1 | SW1 Fa0/3 | 192.168.20.11 | 192.168.20.1 |
| HR3 | SW2 Fa0/1 | 192.168.10.13 | 192.168.10.1 |
| FIN2 | SW2 Fa0/2 | 192.168.20.12 | 192.168.20.1 |
| FIN3 | SW2 Fa0/3 | 192.168.20.13 | 192.168.20.1 |

## 2. Configure SW1.txt and SW2.txt only

An access port connects one PC to one VLAN. A trunk carries both VLANs between devices. On both switches run **show vlan brief** to check access ports and **show interfaces trunk** to check G0/1. SW1 G0/2 may stay down until the router is enabled.

From HR1 run **ping 192.168.10.13** (HR3 should reply across switches), then **ping 192.168.20.11** (FIN1 should fail even on the same switch). From FIN1 ping 192.168.20.13 to check Finance. Save before.png and office-before.pkt.

## 3. Apply Office.txt on the router

Each subinterface handles a VLAN tag and serves as that VLAN's gateway. Run **show ip interface brief**. Both subinterfaces should be up/up. Check SW1 G0/2 is now trunking. Repeat both HR1 pings. Both should succeed. Save after.png and office.pkt.

If HR3 fails, check the inter-switch trunk and VLAN 10 access ports. If only Finance fails from HR1, ping both gateways and check the return gateway on FIN1. Routing permits communication between departments. VLAN separation alone does not enforce an access policy.



## Packet Tracer setup

1. Install [Cisco Packet Tracer](https://www.netacad.com/resources/lab-downloads) and sign in if prompted. Start a new file for each project. Use the Logical workspace and Realtime mode.
2. From Network Devices drag **2911** routers and **2960** switches. From End Devices drag PC-PT or Server-PT. Click a device and use Config → Display Name to match the diagram. The display name and CLI hostname are separate.
3. Click the lightning bolt for Connections. Use straight-through copper for PC/server to switch and router to switch. Use crossover copper for switch to switch, router to router or PC to router. Click each end and select the exact port. G means GigabitEthernet, Fa means FastEthernet. PCs use FastEthernet0.
4. For a static address open the PC → Desktop → IP Configuration → Static. Enter IP, mask, gateway and DNS if specified. All PC networks here use **255.255.255.0**. Never give two devices the same IP.
5. On each router or switch open CLI. Answer **no** if asked about the setup dialog, then press Enter. From the > prompt use the CLI Paste button for the matching text file, one device at a time. If already at #, skip enable. Check for errors and press Enter after the last line. At # run **copy running-config startup-config** and press Enter to accept the filename. Also save the entire simulation using File → Save As.
6. Let links turn green. On a PC open Desktop → Command Prompt. Run one test at a time. Repeat a ping after the first attempt while devices learn addresses. On routers and switches run show commands at #. Press Space for more lines.
7. Save each .pkt and screenshots in its lab folder. In results.md record actual observations, including any unexpected failures. Reopen each file and repeat the final test before sharing. Use only the fictional lab data.

## Optional offline checks

Run `python verify.py` with Python 3.9 or later from the extracted folder. This checks selected configuration lines against the design. It cannot confirm live connectivity or simulator behavior.
