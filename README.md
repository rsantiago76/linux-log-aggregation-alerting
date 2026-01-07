# linux-log-aggregation-alerting

Centralize Linux logs via rsyslog and trigger alerts from rules (keywords/thresholds) with notifications.

## Quick start
```bash
sudo bash scripts/setup-server.sh
sudo bash scripts/setup-client.sh --server-ip <LOG_SERVER_IP>
python alerting/alert.py --rules alerting/rules.yml --logdir /var/log/remote
```

## Repo layout
```text
linux-log-aggregation-alerting/
  server/
    01-listener.conf
    50-store-by-host.conf
  client/
    90-forward.conf
  alerting/
    alert.py
    rules.yml
    notifiers/
      webhook.py
  systemd/
    log-alert.service
    log-alert.timer
  scripts/
    setup-server.sh
    setup-client.sh

```

## Next steps (cloning the pattern from linux-hardening-toolkit)
- Add config-driven checks/rules (YAML)
- Generate evidence reports (`reports/latest.json` + `reports/latest.md`)
- Add safe remediation/automation scripts
- Add GitHub Actions CI (lint/test)
