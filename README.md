# SDN Packet Drop Simulator

## Objective
To simulate packet loss using SDN flow rules in Mininet using POX controller.

## Setup
- Mininet
- POX Controller
- OpenFlow

## Execution
1. Run POX:
   ./pox.py packet_drop

2. Start Mininet:
   sudo mn --topo single,3 --controller remote

3. Test:
   h1 ping h2  (blocked)
   h3 ping h2  (allowed)
   h3 iperf -c h2

## Results
- h1 → h2 blocked (100% packet loss)
- h3 → h2 allowed
- iperf shows successful throughput

## Conclusion
SDN controller successfully applied flow rules to control traffic dynamically.
