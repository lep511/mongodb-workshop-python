## Environment
- Linux EC2 instance. Use `yum`/`dnf`, not `apt-get`.
- `mongosh` and Atlas CLI (`atlas`) are installed.
- The connection string is in `.env` as `MONGODB_URI`.

## Connecting with mongosh
Run from the directory that contains `.env`:

```bash
set -a; source .env; set +a
mongosh "$MONGODB_URI"
```

- `set -a` exports every variable defined afterwards.
- `source .env` loads the file into the current shell.
- `set +a` turns automatic export off.

Agents should avoid the interactive shell and use `--eval`. Load `.env` in the same command, because a new shell does not keep variables:

```bash
set -a; source .env; set +a
mongosh "$MONGODB_URI" --quiet --eval 'db.runCommand({ ping: 1 })'
mongosh "$MONGODB_URI" --quiet --eval 'db.adminCommand({ listDatabases: 1 })'
mongosh "$MONGODB_URI" --quiet --eval 'db.getSiblingDB("<db>").getCollectionNames()'
```

## Atlas CLI
`mongosh` works with the **data** inside a cluster. `atlas` manages Atlas **resources** (projects, clusters, database users, network access). It uses its own Atlas account login, not `MONGODB_URI`.

### Authentication
A human must complete this step:

```bash
atlas auth login     # shows a URL and a one-time code
atlas auth whoami    # shows the logged-in account
atlas auth logout
```

### Read-only commands
```bash
atlas projects list
atlas clusters list --projectId <projectId>
atlas clusters describe <clusterName> --projectId <projectId>
atlas dbusers list --projectId <projectId>
atlas accessLists list --projectId <projectId>
```

Add `--output json` for machine-readable output. Use `atlas <command> --help` to check syntax.

### Pause and resume
Only for M10 or higher clusters:

```bash
atlas clusters pause <clusterName> --projectId <projectId>
atlas clusters start <clusterName> --projectId <projectId>
```

Free (M0) clusters cannot be paused manually or started with `atlas clusters start`. If one is paused, ask the user to click **Resume** in the Atlas web UI.

## Troubleshooting
| Error | Check |
|---|---|
| `ECONNREFUSED 127.0.0.1:27017` | `MONGODB_URI` is empty or was not loaded |
| `Authentication failed` | Database user, password, URL encoding |
| Timeout / server selection error | Cluster paused, or EC2 IP missing from the access list |

## Rules
- Never print, log, or commit `.env`, `MONGODB_URI`, or credentials. Keep `.env` in `.gitignore`.
- Only source a `.env` file you trust, since its contents run as shell code.
- Ask for confirmation before any command that writes, deletes, or drops data.
- Ask for confirmation before creating, changing, pausing, or deleting Atlas resources.