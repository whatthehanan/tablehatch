# Using TableHatch from an AI client

TableHatch is an [MCP](https://modelcontextprotocol.io) server. Claude and other AI clients can use it to explore the databases you saved in TableHatch and answer questions about them. Where you allow it, they can also propose a change, which you review and commit in TableHatch. The client starts TableHatch in the background when it needs it, so the window doesn't have to be open.

## Before you start

1. [Install TableHatch](../README.md#install) in `/Applications`. If you keep it elsewhere, change the path in the steps below. It must be a full path.
2. Open TableHatch and save at least one connection, with its password.
3. Choose what clients may do with each connection, under **AI access** in Edit connection: **No access**, **Read**, or **Propose**, which includes reading. Connections start at **Read**.

## Add it to a client

The Claude Code steps have been tried. The Claude Desktop and Cursor steps haven't been yet, so please [open an issue](https://github.com/whatthehanan/tablehatch/issues) if one is wrong.

### Claude Code

```bash
claude mcp add --scope user tablehatch -- /Applications/TableHatch.app/Contents/MacOS/tablehatch mcp
```

`--scope user` makes it available in all your projects. Check that it connects:

```bash
claude mcp get tablehatch
```

Sessions that were already open need a restart. To remove it again:

```bash
claude mcp remove tablehatch -s user
```

### Claude Desktop

Open Settings, then Developer, then Edit Config. This opens `~/Library/Application Support/Claude/claude_desktop_config.json`. Add `tablehatch` to `mcpServers`, next to any servers already there:

```json
{
  "mcpServers": {
    "tablehatch": {
      "command": "/Applications/TableHatch.app/Contents/MacOS/tablehatch",
      "args": ["mcp"]
    }
  }
}
```

Then quit Claude Desktop and open it again.

### Cursor

Put the same JSON in `~/.cursor/mcp.json`, or in `.cursor/mcp.json` inside one project.

### Other clients

Any client that can run a local (stdio) MCP server works. Give it this command:

```
/Applications/TableHatch.app/Contents/MacOS/tablehatch mcp
```

## Try it

- "Which databases do I have in TableHatch?"
- "What tables are in my shop database, and how are they related?"
- "Which ten customers spent the most last month?"
- "Customers 1 and 2 moved to Oslo. Propose that change." (needs **Propose**)

## Tools

| Tool | What it does | Arguments |
| --- | --- | --- |
| `list_connections` | Lists the connections clients may use, and whether each takes proposals | none |
| `list_tables` | Lists tables, views and other schemas | `connection`, optional `schema`, `search` |
| `describe_table` | Shows columns, keys, foreign keys, indexes and the `CREATE` statement | `connection`, `table`, optional `schema` |
| `run_query` | Runs one read-only statement | `connection`, `sql`, optional `schema`, `max_rows` |
| `propose_change` | Hands one `UPDATE` or `DELETE` to you, and changes nothing itself | `connection`, `sql`, `reason`, optional `schema` |
| `check_proposal` | Says whether you committed or discarded it | `proposal_id` |

`connection` is a name or id from `list_connections`. `schema` is a PostgreSQL schema or a MySQL database.

## Review a proposed change

A dot on the sparkles button at the bottom left means a change is waiting. The window must be open for you to see it, but not for the client to propose it.

1. Click the button, then **Review**. The statement opens in a tab, with the client's reason above it. Nothing has run yet, and you can edit it.
2. Press **Rehearse**. TableHatch runs it in a transaction and shows each row before and after.
3. Press **Commit** to keep it, or **Discard** to undo the rehearsal. **Decline** turns the proposal down.

The same button shows the latest queries that clients ran. TableHatch keeps them in `ai-log.jsonl`, next to its settings in `~/Library/Application Support/TableHatch`. The log holds the SQL, not the results. If TableHatch can't write the log, it doesn't run the query.

## What a client can and can't do

- **It can't write.** Only you can commit a change it proposes. `run_query` only accepts statements that start with `SELECT`, `WITH`, `VALUES` or `EXPLAIN`, plus `PRAGMA` on SQLite, `SHOW`, `DESCRIBE` and `TABLE` on MySQL, and `SHOW` and `TABLE` on PostgreSQL. SQLite files are opened read-only. On MySQL and PostgreSQL, queries run in a read-only transaction that is rolled back.
- **Functions are the exception.** A function your database user may call can have effects a read-only transaction doesn't stop, such as ending another session. A database user with few rights is the safest choice.
- **It sees the connections you let it see.** One set to **No access** isn't listed and can't be used. What a query returns goes to the AI client.
- **It can propose only where you allow it**, and never on a connection marked **Read-only**. At most 20 proposals can wait for each connection.
- **It never gets your passwords** or database user names from `list_connections`. Passwords stay in the macOS Keychain.
- **It leaves TableHatch's settings alone.** Its queries appear under **AI proposals and activity**, not in TableHatch's history.

## Limits

- One statement at a time, without a `;` inside text or a comment in front.
- 100 rows unless more are asked for, and 1,000 at most. Long answers and long values are cut, and the answer says so.
- A query is stopped after 30 seconds, or when the client cancels it. Calls run one after another.
- Local clients only: there is no HTTP server.

## If something goes wrong

- **A window opens, or the client can't connect.** The installed TableHatch is older than 0.2.0, the first version with MCP support. Install the [latest release](https://github.com/whatthehanan/tablehatch/releases/latest).
- **macOS asks about the Keychain.** Choose Always Allow. It may ask again after an update or a rebuild, because the app isn't signed with a developer certificate.
- **"TableHatch found no password for this connection."** Open the connection in TableHatch and save its password.
- **"The SSH tunnel didn't open."** The server runs `ssh` the way TableHatch does. If the key has a passphrase, add it with `ssh-add` first.
- **"No database selected."** Pass `schema`, or set a database on the connection.

## Protocol

TableHatch supports MCP 2026-07-28, and the older 2025-11-25, 2025-06-18 and 2024-11-05. The messages are in [`src/mcp.blood`](../src/mcp.blood) and the server is in [`src/mcp_server.blood`](../src/mcp_server.blood).
