# Watch-Tower

This is the monitoring setup I use for bug bounty. It keeps track of programs, enumerates subdomains, checks which hosts are alive, and runs follow-up checks on the ones that are. Most of it is small Python scripts that each do one step, wired together with cron and shell aliases.

It is a personal workflow more than a polished product. Expect to adjust paths and config for your own machine.

## Layout

- `programs/` — syncing and tracking bug bounty programs
- `enum/` — subdomain enumeration (subfinder, crt.sh, wayback, DNSDumpster, AbuseIPDB, VirusTotal)
- `ns/` — DNS resolution, brute forcing, wordlists
- `http/` — probing live hosts with httpx
- `nuclei/` — running nuclei against collected targets
- `database/` — storage layer

## Setup

```bash
git clone https://github.com/NavidSec/Watch-Tower.git
cd Watch-Tower
pip install -r requirements.txt
```

Configuration lives in `config.py`. Set the working directory and wordlist paths for your machine, and provide secrets through environment variables — never commit them:

```bash
export TELEGRAM_BOT_TOKEN="..."   # optional, for notifications
export VIRUSTOTAL_API_KEYS="key1,key2"  # optional
```

I run the individual scripts through shell aliases, for example:

```bash
alias watch_subfinder="python3 $HOME/watch_tower/enum/watch_subfinder.py"
alias watch_httpx="python3 $HOME/watch_tower/http/watch_httpx.py"
alias watch_nuclei_all="python3 $HOME/watch_tower/nuclei/watch_nuclei_all.py"
```

Only scan targets that are in scope for a program you participate in, or that you own.

## License

Apache-2.0. See [LICENSE](LICENSE).
