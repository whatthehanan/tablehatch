# Security

## Report a vulnerability

Please don't open a public issue. Use [Report a vulnerability](https://github.com/whatthehanan/tablehatch/security/advisories/new) on GitHub, which only the maintainer can see. Include the version, the steps to reproduce it, and what an attacker could do. Leave out real passwords and data.

Fixes go into the next release. Older versions aren't patched.

## What to expect from TableHatch

- **Passwords** are stored in the macOS Keychain, not in TableHatch's settings file.
- **The settings file is plain text.** It holds your connections, saved queries and last 500 queries, including any secret typed into one.
- **Connections are not encrypted by default.** Without Require TLS or an SSH tunnel, anyone on the network path can read or change the traffic.
- **Require TLS** always checks the server's certificate and host name, and never falls back to an unencrypted connection. The TLS code comes from Blood and has not been audited.
- **An SSH tunnel** runs the Mac's `/usr/bin/ssh`, which refuses a server it doesn't know. It encrypts the way to the SSH server, not from there to the database. The tunnel ends in a socket under `/tmp` that only your user can open, and closes with the connection.
- **The app isn't notarized** or signed with a developer certificate.

## Project folders

Opening a project reads its settings files as text. Nothing in them is run, and TableHatch connects to nothing until you press Open, Test or Connect. A project you got from someone else can name any server, so check the address first. A password found there stays in memory unless you choose to keep it in your Keychain.

## Copying rows

Hiding personal data in a copy goes by column names, so it misses personal data in columns with other names, in free text and in JSON. Columns that link rows together are copied as they are, and TableHatch says so when their name suggests personal data. Look over the ticked columns before you copy.

## The assistant

Your question, table structure and the rows the model reads go to the provider you chose, over HTTPS unless it runs on your Mac. The model has the same limits as an MCP client: it reads through the same checks, and a change waits for you. Its key is in the Keychain, one per provider, and is only sent to that provider. TableHatch calls the Mac's `/usr/bin/curl` and passes it the key through a pipe, so it doesn't show in the list of processes.

## The MCP server

An AI client can read the saved connections that aren't set to **No access**, but isn't meant to be able to write. Where a connection allows it, a client can propose a change, which runs only when a person rehearses it in the window and is kept only when they commit it. A way around any of that is a vulnerability, and so is a way to get a password out of it.

These are known limits:

- A database function can have effects that a read-only transaction doesn't stop. Connect with a database user that has few rights.
- Text in a database can try to give instructions to the AI client that reads it. A proposal can come from such text, so read the statement and its rows, not only the reason.
- Any program running as your user can write a proposal file. It is checked like any other, and still waits for you.
- The log of AI queries is a plain file that your user can read and change.
- Query results go to the AI client, and from there to whoever runs its model.

[Using TableHatch from an AI client](docs/mcp.md#what-a-client-can-and-cant-do) has the details.
