# Systemd user service for LOL

Use `lol-controller@.service` to run a LOL controller as a systemd user service.
Each template instance manages one repository path.

## Prerequisites

- Install `lol` at `~/.local/bin/lol`.
- Place `java` and `git` on the `PATH` configured in the unit file.
- Initialize `lol.yaml` and `lol.plugins.lock.yaml` in the target repository.
- Run `lol doctor --check` in the target repository to verify host readiness.

## Install the unit template

1. Create the user unit directory if it does not exist:

   ```bash
   mkdir -p ~/.config/systemd/user
   ```

2. Copy `lol-controller@.service` into the user unit directory:

   ```bash
   cp contrib/systemd/lol-controller@.service ~/.config/systemd/user/
   ```

3. Reload the systemd user manager:

   ```bash
   systemctl --user daemon-reload
   ```

## Manage a repository controller

Systemd expands `/%I` from an escaped path without a leading slash.
Generate the unit name with `systemd-escape`:

```bash
UNIT="$(systemd-escape --template=lol-controller@.service --path /path/to/repo)"
```

Use that unit name to control the service:

```bash
systemctl --user start "$UNIT"
systemctl --user status "$UNIT"
systemctl --user stop "$UNIT"
```

Enable the unit to start the controller when your user session starts:

```bash
systemctl --user enable --now "$UNIT"
```

Disable the unit to stop automatic startup:

```bash
systemctl --user disable --now "$UNIT"
```

## Notes

- Stopping the service runs `lol down --yes`.
- This stops Jenkins even when a pipeline is active.
- Run `lol stop` first if you want a clean pipeline cancellation.
- Edit `ExecStart`, `ExecStop`, or `Environment=PATH=...` if `lol` or `java` lives outside `~/.local/bin`.
