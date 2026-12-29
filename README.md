# TableHatch

A small, native database client for the Mac. Browse and edit tables, write SQL, and let AI clients such as Claude explore your data. They can propose a change, but only you can commit it.

TableHatch works with SQLite, MySQL, MariaDB and PostgreSQL. It is written in [Blood](https://blood-lang.org) and draws its own native window, with no Electron or web view.

![The orders table in TableHatch, with one edited cell and one row marked for deletion, waiting to be committed](docs/images/editing.png)

[Install](#install) · [Features](#features) · [AI clients](#use-it-from-an-ai-client) · [Limits](#limits) · [Contributing](CONTRIBUTING.md)

## Status

TableHatch is young, and so is the language it is written in. Keep backups, and turn on **Read-only** for connections you can't afford to change by accident.

| Database | State |
| --- | --- |
| SQLite | Tested on every run of the test suite |
| MySQL, MariaDB | Tested against MySQL 8.4 and MariaDB 11.7 |
| PostgreSQL | Tested against PostgreSQL 14, 17 and 18 |

## Install

You need macOS 15 or later on Apple silicon.

With [Homebrew](https://brew.sh):

```bash
brew install --cask whatthehanan/tap/tablehatch
```

Or download the zip from the [latest release](https://github.com/whatthehanan/tablehatch/releases/latest), unzip it and move `TableHatch.app` to your Applications folder.

Either way, macOS blocks TableHatch the first time you open it, because the app isn't notarized by Apple. Go to System Settings → Privacy & Security and choose **Open Anyway**.

You can also [build it yourself](#build-from-source).

Then press ⇧⌘O to open a project folder and let TableHatch find its databases, ⌘O to open a SQLite file, or ⌘N to connect to a server.

## Features

### Browse and edit

- Page, sort and filter tables. Click with ⌘ on a foreign key to open the row it points at.
- See a table's columns, indexes and `CREATE` statement.
- Edits, new rows and deletions are staged and shown in color until you commit. They are applied in one transaction, so if one fails, none are kept.
- Add, change, rename and drop columns, and add and drop indexes, in the Structure view. Changes are staged too, and TableHatch shows the SQL before it runs. If one statement fails, nothing is changed.
- Right-click rows, columns, tabs and tables for what you can do with them.
- Copy or export as CSV, JSON, SQL `INSERT` or Markdown.
- Import CSV into a table, matching columns by name, or as a new table. If a row doesn't fit, TableHatch names its line and keeps none of them.
- Run an SQL file, including dumps from `pg_dump`, `mysqldump`, `mariadb-dump` and `sqlite3`. TableHatch first says how many statements it has, whether any drop something, and whether a failure can be undone.

### Copy rows to another database

Right-click a row and choose **Copy to another database…** to take it from, say, staging to your own Mac, with every row it depends on.

![Three rows about to be copied to a local database, with names, email and phone ticked to be hidden](docs/images/copy.png)

- TableHatch follows foreign keys and shows which rows would be added before it writes anything.
- A row that is already there stays as it is, even when its values differ.
- Ticked columns get made-up values instead of the real ones. TableHatch ticks columns whose name suggests personal data, such as `email` or `phone`. It can't recognise everything, so check the list.
- The copy is one transaction: all of the rows, or none.

Both databases must be of the same kind, and the tables must already exist in the second one. Rows that point *to* the copied row stay behind. One copy holds up to 500 rows.

### Write SQL

![A query in TableHatch's SQL editor, with its results below](docs/images/query.png)

![A query result with one changed cell and one row marked for deletion, waiting to be committed](docs/images/results.png)

- Highlighting, formatting, and autocomplete that knows your tables, columns and aliases, and your database's functions.
- Run one statement, a selection or everything. Each statement gets its own result.
- Edit rows right in a result, as in a table. TableHatch can do that when they come from one table and its primary key is among the columns, even when columns are renamed. Other results have a lock that says why not.
- Stop a slow query without freezing the window.
- TableHatch asks before it runs a `DROP`, a `TRUNCATE`, or a `DELETE` or `UPDATE` without `WHERE`.
- Rehearse an `UPDATE` or `DELETE`: TableHatch runs it in a transaction and shows each row before and after. Nothing is kept until you press **Commit**.
- Saved queries, and a history of what you ran.
- Open queries are kept when you disconnect or quit, and come back when you next connect.

![An UPDATE being rehearsed in TableHatch, with the old and new value of each changed cell and buttons to discard or commit](docs/images/rehearse.png)

### Ask AI

![A question answered in TableHatch, with the steps the model took, its answer, and a query to open in a tab](docs/images/ask.png)

- Press ⌘J and ask about your data in plain words. TableHatch uses your own key from OpenAI, OpenCode, or any service that works like OpenAI's, including one on your Mac.
- It can look at tables and run read-only queries, and shows each step. It can hand you a query to run yourself.
- Where you allow it, it can propose an `UPDATE` or `DELETE`. You rehearse and commit it, as with any proposal.

[The assistant](docs/assistant.md) explains how to set it up and what is sent.

### Open a project

⇧⌘O looks through a project's folder for its databases, so you don't have to copy settings by hand.

![Three databases found in a project's settings, one of them marked production](docs/images/project.png)

- It reads `.env` files, Docker Compose, Rails' `database.yml` and WordPress' `wp-config.php`, and finds SQLite files. It reads them as text and runs nothing.
- A Compose service is reached through the port it opens on your Mac.
- You check each connection before it is saved, and its password only goes to your Keychain if you say so.
- Settings that say production start out read-only, with no access for AI.

It looks three folders deep, and skips examples, tests and folders such as `node_modules`.

### Connections

- Up to eight open at once, each with its own tabs and color.
- Passwords are stored in the macOS Keychain.
- A read-only switch for each connection, and a choice of what AI may do with it.
- **Require TLS** encrypts the connection and checks the server's certificate, against the ones your Mac trusts or a CA file you choose.
- **Use an SSH tunnel** reaches a server through another one. It runs the Mac's own `ssh`, so your keys, agent and `~/.ssh/config` work.

### Shortcuts

| Keys | Action |
| --- | --- |
| ⌘K | Find any table, query or action |
| ⌘T | New query |
| ⌘↩ | Run the statement at the cursor |
| ⇧⌘↩ | Run everything |
| ⌥⌘↩ | Rehearse the change at the cursor |
| ⌘. | Stop |
| ⌘J | Ask AI |
| ⇧⌘O | Open a project folder |
| ⌘F | Filter rows |
| ⌘S | Commit staged changes, or save the query |

⌘/ shows the full list, except in the SQL editor, where it comments out lines.

## Use it from an AI client

TableHatch is also a local [MCP](https://modelcontextprotocol.io) server. An AI client can list your connections, look up tables and run read-only queries. Where you allow it, it can also propose an `UPDATE` or `DELETE`, which you rehearse and commit in TableHatch. To add it to Claude Code:

```bash
claude mcp add --scope user tablehatch -- /Applications/TableHatch.app/Contents/MacOS/tablehatch mcp
```

Before you do, know that the client can read every connection saved in TableHatch unless you set it to **No access**, and that query results are sent to it. Passwords are not.

![A change proposed by an AI client, rehearsed in TableHatch, with the client's reason above the SQL and the changed cells below](docs/images/proposal.png)

[Using TableHatch from an AI client](docs/mcp.md) covers other clients, the tools, and exactly what read-only does and doesn't stop.

## Limits

- Connections are only encrypted if you turn on **Require TLS** or **Use an SSH tunnel**. The TLS code comes from Blood and has not been audited.
- TLS needs version 1.3, and a certificate signed by a CA. A MySQL server that made its own certificate needs a tunnel instead.
- An SSH tunnel can't ask for a password or a passphrase. Use a key, and connect to the server once in Terminal first, so your Mac knows it.
- IPv4 only.
- Only tables with a primary key can be edited.
- Rows of a query with a join, `GROUP BY`, `DISTINCT` or `WITH` can't be edited, and rows can't be added to a result. After a commit, TableHatch runs that query again.
- The Structure view doesn't change primary keys, foreign keys or checks, and doesn't make new tables. Write SQL for those.
- A query shows its first 5,000 rows.
- A rehearsal really runs the statement, so its rows stay locked for others until you answer. TableHatch rolls it back after 10 minutes. Meanwhile you can read but not change anything else on that connection, and on SQLite not read either.
- A rehearsal lists up to 1,000 rows of one table. For joins, `LIMIT`, a changed primary key, or an `UPDATE` of a table without one, it only counts them. MySQL tables without transactions, such as MyISAM, can't be rehearsed.
- Files to import have to be UTF-8 text of at most 1 GB. Make a `mysqldump` of binary data with `--hex-blob`.
- MySQL can't undo everything a dump does, so one that fails halfway leaves its first part behind. TableHatch says so before you run it.
- Text boxes and the Structure and DDL views have no right-click menu yet.

## Build from source

You need the Xcode Command Line Tools (`xcode-select --install`) and Blood 0.0.20. To install Blood:

```bash
curl -fsSLO https://github.com/anomalyco/blood/raw/HEAD/tools/install/install.sh
```

```bash
sh install.sh --version 0.0.20
```

Then build and open TableHatch:

```bash
git clone https://github.com/whatthehanan/tablehatch.git
```

```bash
cd tablehatch
```

```bash
scripts/build.sh
```

```bash
open build/TableHatch.app
```

macOS may ask again about your saved passwords after each build, because the app isn't signed with a developer certificate.

## Your data

TableHatch keeps its connections, saved queries, theme and last 500 queries in `~/Library/Application Support/TableHatch/tablehatch.json`. That file is plain text, so any secret in a query you run ends up in it. The query tabs you have open are kept the same way in `tabs.json` next to it, whether or not you ran them, until you close them. Passwords for connections and the assistant's key go to the Keychain instead. Queries that AI ran are logged in `ai-log.jsonl`, and its proposals wait in `proposals`, in the same folder.

Until version 0.4.0, TableHatch was called Vein. It picks up the connections, queries and passwords you saved in Vein the first time you open it, and leaves Vein's own files as they were.

TableHatch only connects to the databases you add and, if you set up the assistant, to the AI provider you chose. [What is sent](docs/assistant.md#what-is-sent) lists what goes there. It has no telemetry and doesn't check for updates.

## Contributing

Bug reports and pull requests are welcome. [CONTRIBUTING.md](CONTRIBUTING.md) explains the code and the tests, and [SECURITY.md](SECURITY.md) how to report a vulnerability.

## License

[MIT](LICENSE)
