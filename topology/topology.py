#!/usr/bin/env python3
"""
Mininet topology script for Credit-Based Flow Control evaluation.

Topology diagram: topology/topology.png

Layout:
  h1 (Client 1, 10.0.1.2) ──────┐
                                 S1 ── S2 ── h2 (Server, 10.0.2.2)
  h3 (Client 3, 10.0.3.2) ──────┘

Flows:
  Flow 1: h1 → S1 → S2 → h2
  Flow 2: h3 → S1 → S2 → h2

The S1-S2 link is configured with 30 ms delay each direction to produce
a round-trip time (RTT) of 60 ms.

Usage:
    sudo python3 topology/topology.py
"""

from mininet.net import Mininet
from mininet.topo import Topo
from mininet.node import OVSSwitch
from mininet.link import TCLink
from mininet.log import setLogLevel, info
from mininet.cli import CLI


class CreditFlowTopo(Topo):
    """Two-switch, three-host topology for credit-based flow control experiments."""

    def build(self):
        # Hosts
        h1 = self.addHost('h1', ip='10.0.1.2/24', defaultRoute='via 10.0.1.1')
        h3 = self.addHost('h3', ip='10.0.3.2/24', defaultRoute='via 10.0.3.1')
        h2 = self.addHost('h2', ip='10.0.2.2/24', defaultRoute='via 10.0.2.1')

        # Switches
        s1 = self.addSwitch('s1')
        s2 = self.addSwitch('s2')

        # Access links (h1/h3 → S1, S2 → h2) – no artificial delay
        self.addLink(h1, s1, intfName1='h1-eth0', intfName2='s1-eth1')
        self.addLink(h3, s1, intfName1='h3-eth0', intfName2='s1-eth2')
        self.addLink(s2, h2, intfName1='s2-eth2', intfName2='h2-eth0')

        # Bottleneck link: S1 – S2 with 30 ms one-way delay (RTT = 60 ms)
        self.addLink(
            s1, s2,
            intfName1='s1-eth3', intfName2='s2-eth1',
            cls=TCLink, delay='30ms',
        )


def run():
    setLogLevel('info')
    topo = CreditFlowTopo()
    net = Mininet(topo=topo, switch=OVSSwitch)
    net.start()

    info('\n*** Network topology\n')
    info('  h1 (10.0.1.2) -- s1 -- s2 -- h2 (10.0.2.2)   [Flow 1]\n')
    info('  h3 (10.0.3.2) -- s1 -- s2 -- h2 (10.0.2.2)   [Flow 2]\n')
    info('  S1-S2 link delay: 30ms each way  (RTT ≈ 60ms)\n\n')

    info('*** Pinging to verify connectivity\n')
    net.pingAll()

    info('\n*** Starting Mininet CLI (type "exit" to quit)\n')
    CLI(net)

    net.stop()


if __name__ == '__main__':
    run()
