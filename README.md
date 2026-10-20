# Credit-Based Flow Control Mechanisms in bmv2 P4 Switches

A research project implementing and evaluating credit-based flow control in programmable network switches using the behavioral model v2 (bmv2) simulator and P4 programming language.

## Overview

This project addresses network congestion and buffer management challenges in Software-Defined Networks (SDN) through dynamic credit-based flow control mechanisms. By leveraging P4's programmability, [...]

![Project topology](image1)

The topology diagram above shows the experimental setup with:
- **Clients (h1, h3)**: Source endpoints generating network traffic
- **P4 Switches (S1, S2)**: Programmable switches implementing credit-based flow control with 10ms propagation delay and 1G bandwidth per link
- **Server (h2)**: Destination endpoint receiving traffic
- **Multiple Flows**: Flow 1 and Flow 2 traverse through the switch network with different paths and characteristics
- **RTT**: Round-trip time of 60ms is measured for performance evaluation

## Key Features

- **Credit-Based Flow Control**: Dynamic buffer management system that prevents congestion through credit distribution
- **P4 Implementation**: Programmable forwarding behavior using P4 language for SDN switches
- **bmv2 Simulation**: Comprehensive evaluation using the behavioral model v2 simulator
- **Performance Optimization**: Enhanced network performance through intelligent congestion management
- **Fair Bandwidth Distribution**: Equitable resource allocation across network flows

## Network Topology

![Network Topology](topology/topology.png)

The evaluation uses a two-switch, three-host topology:

| Element | Role | Address |
|---------|------|---------|
| **h1** | Client 1 | `10.0.1.2/24` |
| **h3** | Client 3 | `10.0.3.2/24` |
| **h2** | Server   | `10.0.2.2/24` |
| **S1** | Ingress switch | — |
| **S2** | Egress switch  | — |

**Flows:**
- **Flow 1**: h1 → S1 → S2 → h2
- **Flow 2**: h3 → S1 → S2 → h2

The S1–S2 link is the bottleneck, configured with 30 ms one-way delay giving a **round-trip time (RTT) of 60 ms**.

The Mininet topology script is located at [`topology/topology.py`](topology/topology.py) and can be run with:

```bash
sudo python3 topology/topology.py
```

## Project Structure

```
├── topology/            # Topology scripts, rules, and diagram
│   ├── topology.py      # Mininet topology (h1, h3, h2, S1, S2; RTT 60 ms)
│   ├── topology.png     # Topology diagram
│   ├── start.sh         # Start bmv2 switches via Vagrant
│   ├── rebuild.sh       # Rebuild and restart switches
│   └── s*-rules.txt     # Per-switch forwarding/queueing rules
├── basic.p4             # Basic P4 forwarding program
├── clone.p4             # P4 program with packet cloning for credit messages
├── build/               # Compiled P4 JSON output
├── benchmark_pcaps/     # Captured traffic and analysis plots
├── compile.sh           # P4 compilation script
├── forwarding_rules.sh  # Install forwarding rules (credit-based)
├── control.sh           # Control plane management
└── README.md
```

## Technologies & Tools

- **P4**: Network programming language for packet processing
- **bmv2**: Behavioral model v2 - software switch implementation
- **Python**: Control plane logic and traffic simulation
- **Network Simulation**: Custom evaluation framework

## Prerequisites

- P4 compiler and runtime
- bmv2 software switch
- Python 3.x
- Network simulation environment
- Linux/Unix operating system

## Installation

### Setup Environment

```bash
# Clone the repository
git clone https://github.com/ibrahimssd/Credit-Based-Flow-Control-Mechanisms-in-bmv2-P4-Switches.git
cd Credit-Based-Flow-Control-Mechanisms-in-bmv2-P4-Switches

# Install dependencies
pip install -r requirements.txt
```

### Configure bmv2 and P4

Ensure P4 development tools are installed:
- P4 compiler
- bmv2 runtime
- Network simulation framework

## Usage

### Running Simulations

```bash
# Deploy the P4 switch program
python3 setup.py --deploy

# Execute traffic generation and flow control evaluation
python3 run_simulation.py --topology <topology-file> --traffic-pattern <pattern>

# Analyze results
python3 analyze_results.py --output <results-directory>
```

### Configuration

Modify configuration files to customize:
- Buffer sizes and credit distribution policies
- Traffic patterns and network topology
- Performance metrics and evaluation parameters

## Evaluation & Results

The project evaluates credit-based flow control across multiple dimensions:

- **Congestion Mitigation**: Reduction in packet loss and queue overflow
- **Fairness**: Bandwidth distribution equity among flows
- **Latency**: End-to-end packet delay under various loads
- **Resource Efficiency**: Optimal utilization of buffer and link capacity

Results are documented in the evaluation reports within the HTML documentation directory.

## How It Works

1. **Credit Distribution**: Switches issue credits to connected devices based on available buffer capacity
2. **Credit-Based Transmission**: Devices only send packets when they possess sufficient credits
3. **Dynamic Adjustment**: Credits are dynamically adjusted based on network conditions
4. **Congestion Prevention**: Proactive buffer management prevents packet loss and network bottlenecks

## Project Status

🔄 **In Development** - Core functionality implemented, ongoing optimization and evaluation

## Contributing

Contributions are welcome! Please ensure your changes:
- Follow P4 and Python coding standards
- Include documentation for new features
- Pass existing test suites
- Update relevant documentation

## Authors & Acknowledgment

**Lead Developer**: Ibrahim Siddig

## License

[Specify your license here - e.g., MIT, Apache 2.0, etc.]

## References & Further Reading

- [P4 Language Specification](https://p4.org/)
- [bmv2 Documentation](https://github.com/p4lang/behavioral-model)
- [SDN Flow Control Research](https://en.wikipedia.org/wiki/Software-defined_networking)

## Contact & Support

For questions, issues, or collaboration inquiries, please open an issue on GitHub or contact the project maintainer.

---

**Last Updated**: August 2026
