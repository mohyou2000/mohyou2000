<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg">
  <img src="assets/banner-light.svg" alt="Mohammed Majid, NOC analyst: Zabbix, Grafana, Ansible, Linux" width="100%">
</picture>

<p align="center">
  <a href="#-cat-aboutmd"><img src="https://img.shields.io/badge/open%20to-NOC%20analyst%20%C2%B7%20sysadmin-238636?style=flat-square&labelColor=0d1117" alt="open to NOC analyst and sysadmin roles"></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Zabbix-161b22?style=flat-square&logo=zabbix&logoColor=D40000&labelColor=0d1117" alt="Zabbix">
  <img src="https://img.shields.io/badge/Grafana-161b22?style=flat-square&logo=grafana&logoColor=F46800&labelColor=0d1117" alt="Grafana">
  <img src="https://img.shields.io/badge/Ansible-161b22?style=flat-square&logo=ansible&logoColor=EE0000&labelColor=0d1117" alt="Ansible">
  <img src="https://img.shields.io/badge/Linux-161b22?style=flat-square&logo=linux&logoColor=FCC624&labelColor=0d1117" alt="Linux">
  <img src="https://img.shields.io/badge/Docker-161b22?style=flat-square&logo=docker&logoColor=2496ED&labelColor=0d1117" alt="Docker">
  <img src="https://img.shields.io/badge/Python-161b22?style=flat-square&logo=python&logoColor=3776AB&labelColor=0d1117" alt="Python">
  <img src="https://img.shields.io/badge/Bash-161b22?style=flat-square&logo=gnubash&logoColor=4EAA25&labelColor=0d1117" alt="Bash">
  <img src="https://img.shields.io/badge/Fluentd-161b22?style=flat-square&logo=fluentd&logoColor=0E83C8&labelColor=0d1117" alt="Fluentd">
  <img src="https://img.shields.io/badge/OpenSearch-161b22?style=flat-square&logo=opensearch&logoColor=005EB8&labelColor=0d1117" alt="OpenSearch">
  <img src="https://img.shields.io/badge/Prometheus-161b22?style=flat-square&logo=prometheus&logoColor=E6522C&labelColor=0d1117" alt="Prometheus">
</p>

### `$ cat about.md`

NOC analyst: monitoring, alerting, log pipelines, Linux hosts, and the automation around them. Zabbix Certified Specialist in progress.

The repos below are lab and learning projects on a personal test environment. They are not employer work.

### `$ ls labs/`

- **[zabbix-monitoring-lab](https://github.com/mohyou2000/zabbix-monitoring-lab)** — Zabbix 7.0 in Docker Compose, with an 8.0 exam-practice variant beside it: custom templates for HAProxy, Fluentd, OpenSearch and NOC checks, a Python API toolkit, userparameter collectors, a trapper sender, and one command that brings the whole stack up with a provisioned Grafana dashboard.
- **[grafana-prometheus-lab](https://github.com/mohyou2000/grafana-prometheus-lab)** — Grafana and Prometheus with the datasource and dashboards provisioned from files, host alert rules, and an audit tool that reports the rules likely to be noisy or silent.
- **[ansible-zabbix-agent](https://github.com/mohyou2000/ansible-zabbix-agent)** — Ansible role that deploys Zabbix Agent 2, renders plugin configuration and registers the host through the API, exercised against a mock API.
- **[log-pipeline-lab](https://github.com/mohyou2000/log-pipeline-lab)** — Fluentd to OpenSearch pipeline with the dashboards defined as saved objects and a validator that checks them against the pipeline config.
- **[windows-server-virtualization-lab](https://github.com/mohyou2000/windows-server-virtualization-lab)** — Hyper-V, VMware PowerCLI and Windows Server / Active Directory scripts, with Python reviews that read the saved exports and flag what needs attention.

### `$ cat now.md`

- The one-command Zabbix demo: server, agent and Grafana up together, dashboard already provisioned, and a problem open on purpose so there is something to look at.
- Adding something useful to one of the labs most days, with the checks that go with it.
- Zabbix Certified Specialist: in progress.
- Open to NOC analyst and sysadmin roles.

### `$ open demo/`

The Zabbix lab runs with one command:

```bash
git clone https://github.com/mohyou2000/zabbix-monitoring-lab.git
cd zabbix-monitoring-lab && make demo
```

Zabbix on http://localhost:8080, Grafana on http://localhost:3000 with the dashboard already loaded. What comes up and what the seed pushes: [docs/demo.md](https://github.com/mohyou2000/zabbix-monitoring-lab/blob/main/docs/demo.md).

<!-- Screenshots from the demo go here once they exist:
<p align="center">
  <img src="assets/demo-grafana.png" alt="Grafana dashboard with live Zabbix problems" width="49%">
  <img src="assets/demo-problems.png" alt="Zabbix problems screen with an open trigger" width="49%">
</p>
-->

### `$ tail -f contact`

Open to NOC analyst and sysadmin roles.
