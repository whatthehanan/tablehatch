# The assistant

Press ⌘J with a connection open, and ask about your data. The answer comes from an AI model that you choose and pay for with your own key.

## Set it up

1. Press ⌘J. The first time, this opens the settings.
2. Choose **OpenAI** or **OpenCode Zen**, or **Other** for any service with OpenAI's Chat Completions API. The address must start with `https://`, or be on your own Mac, such as `http://localhost:11434/v1`.
3. Paste your key. TableHatch keeps it in the macOS Keychain, separately for each provider, and never shows it again.
4. Press **List models** and pick one, or type its name. The model must support tools.
5. Press **Save**.

## What it can do

The model can list tables, look at their structure, and run one read-only statement at a time for up to 50 rows. Each step shows above the answer. It can also write a query for you to open in a tab. Nothing in that tab runs until you run it.

What it may do depends on **AI access** in Edit connection:

| Setting | The assistant |
| --- | --- |
| **No access** | Can't be asked about this connection |
| **Read** | Reads and answers |
| **Propose** | Can also propose one `UPDATE` or `DELETE`, which you [review, rehearse and commit](mcp.md#review-a-proposed-change) |

Connections start at **Read**. A connection marked **Read-only** never takes proposals.

## What is sent

Your question, your earlier questions in the same conversation, the database's structure, and the rows the model reads go to the provider. How long they keep it is up to them. Your database password and user name are not sent.

The queries it ran are listed under the sparkles button at the bottom left. The conversation itself isn't saved, and ends when you quit or ask about another connection.

## Limits

- One question at a time. **Stop** ends it.
- On MySQL and PostgreSQL a query is stopped after 30 seconds. On SQLite it runs until it is done or you press **Stop**.
- A model can be wrong. Check a query before you rely on it.
