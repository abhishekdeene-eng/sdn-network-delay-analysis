# Delay Measurement and RTT Analysis in Software Defined Networks using Mininet and POX

---

## 📌 Overview

This project demonstrates how network delay behaves in a Software Defined Network (SDN).
A custom topology is created using Mininet, and the POX controller is used to manage packet forwarding.
Round Trip Time (RTT) is measured using ICMP ping to analyze how delay varies with path length.

---

## 🎯 Objective

To measure and analyze RTT in an SDN environment and observe how network delay increases with the number of hops.

---

## 🧠 Key Concept

> RTT (Round Trip Time) increases as the number of switches (hops) in the path increases.

---

## 🧩 Network Topology

```text
        h2          h3
         |           |
h1 ---- s1 ---- s2 ---- s3 ---- h4
```

---

### 🔗 Link Configuration

* Host ↔ Switch links → **5 ms delay**
* Switch ↔ Switch links → **10 ms delay**

---

## ⚙️ Tools & Technologies

* Mininet (Network Emulator)
* POX Controller (SDN Controller)
* Python

---

## 🚀 How to Run

### 1️⃣ Start POX Controller

```bash
cd ~/pox
python pox.py openflow.of_01 --port=6633 forwarding.l2_learning
```

---

### 2️⃣ Run Custom Topology

```bash
cd ~
sudo python3 topology.py
```

---

### 3️⃣ Run Tests in Mininet CLI

```bash
pingall
h1 ping -c 5 h2
h1 ping -c 10 h4
h3 ping -c 5 h4
```

---

## 📊 Results and Observations

### 🔹 Connectivity Test

```bash
pingall
```

**Output:**

```text
*** Results: 0% dropped (12/12 received)
```

---

### 🔹 RTT Measurements

#### ✅ h1 → h2 (Same Switch)

| Metric  | Value  |
| ------- | ------ |
| Min RTT | ~24 ms |
| Avg RTT | ~27 ms |
| Max RTT | ~31 ms |

👉 Observation: Low delay (single switch)

---

#### ✅ h1 → h4 (Multi-Hop)

| Metric  | Value  |
| ------- | ------ |
| Min RTT | ~62 ms |
| Avg RTT | ~80 ms |
| Max RTT | ~97 ms |

👉 Observation: High delay (multiple switches)

---

#### ✅ h3 → h4 (Same Switch)

| Metric  | Value  |
| ------- | ------ |
| Min RTT | ~26 ms |
| Avg RTT | ~31 ms |
| Max RTT | ~38 ms |

👉 Observation: Low delay (single switch)

---

## 📌 Final Comparison

| Communication | Path Type     | Average RTT | Conclusion |
| ------------- | ------------- | ----------- | ---------- |
| h1 → h2       | Single switch | ~27 ms      | Low delay  |
| h3 → h4       | Single switch | ~31 ms      | Low delay  |
| h1 → h4       | Multi-hop     | ~80 ms      | High delay |

---

## 🔄 Flow Table Verification

After traffic is generated, the controller installs flow rules in switches.

### 🔹 Command

```bash
sudo ovs-ofctl -O OpenFlow10 dump-flows s1
```

---

### 🔹 Sample Output

```text
cookie=0x0, duration=8s, table=0, arp, actions=output:s1-eth1
cookie=0x0, duration=8s, table=0, icmp, actions=output:s1-eth2
```

---

### 📌 Observation

* Flow entries are dynamically installed by the controller
* ARP and ICMP rules appear after ping
* Switch forwards packets based on flow rules

---

### 🎯 Explanation

> Initially, packets are sent to the controller.
> The controller installs flow rules.
> After that, switches forward packets directly.

---

## 📈 Result

* RTT is lowest for single-switch communication
* RTT increases for multi-hop communication
* Delay accumulates across links

---

## ✅ Conclusion

This experiment proves that:

* Network delay depends on path length (number of hops)
* Link delays contribute to total RTT
* SDN enables dynamic control and observation of network behavior

---

## 📸 Screenshots

Include:

* pingall output
* h1 → h2 ping
* h1 → h4 ping
* h3 → h4 ping
* Flow table (`dump-flows`)

---

## 💡 Notes

* First ping may be slower due to flow setup
* Minor RTT variations occur due to system overhead

---

## 👤 Author

**Abhishek Deene**

