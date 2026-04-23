#!/usr/bin/env python3

from mininet.net import Mininet
from mininet.node import RemoteController, OVSKernelSwitch
from mininet.topo import Topo
from mininet.link import TCLink
from mininet.cli import CLI
from mininet.log import setLogLevel
import time


class DelayMeasurementTopo(Topo):
    def build(self):

        # Switches
        s1 = self.addSwitch('s1')
        s2 = self.addSwitch('s2')
        s3 = self.addSwitch('s3')

        # Hosts
        h1 = self.addHost('h1', ip='10.0.0.1/24')
        h2 = self.addHost('h2', ip='10.0.0.2/24')
        h3 = self.addHost('h3', ip='10.0.0.3/24')
        h4 = self.addHost('h4', ip='10.0.0.4/24')

        # Host to switch (5ms)
        self.addLink(h1, s1, delay='5ms')
        self.addLink(h2, s1, delay='5ms')

        # Switch to switch (10ms)
        self.addLink(s1, s2, delay='10ms')
        self.addLink(s2, s3, delay='10ms')

        # Host to switch (5ms)
        self.addLink(h3, s3, delay='5ms')
        self.addLink(h4, s3, delay='5ms')


def run():
    topo = DelayMeasurementTopo()

    net = Mininet(
        topo=topo,
        controller=None,
        switch=OVSKernelSwitch,
        link=TCLink,
        autoSetMacs=True
    )

    # Remote controller (POX)
    c0 = RemoteController('c0', ip='127.0.0.1', port=6633)
    net.addController(c0)

    net.start()

    print("\n*** Network started ***\n")
    time.sleep(2)

    print("Try commands like:")
    print("pingall")
    print("h1 ping -c 5 h2")
    print("h1 ping -c 10 h4")
    print("h3 ping -c 5 h4\n")

    CLI(net)

    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    run()
