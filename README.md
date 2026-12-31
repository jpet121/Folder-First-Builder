# Folder-First Builder

**Build the tool out of folders and files first. Add software only when you can explain what the folders and files can’t do.**

Imagine you want a tool that checks invoices against purchase orders. What if you could drop the invoices into a folder, open it with your AI assistant and say “Check this month’s invoices”?

That’s the idea behind Folder-First Builder. It gives your AI assistant instructions and templates for building a reusable tool around the way you work.

You decide where the files go, what rules to follow and what a good result looks like. Your assistant writes those decisions into the folder and tests them on real examples. The next time you need the tool, open the folder and follow the same steps.

## How a folder becomes a tool

Say you run a small business. Every month you check supplier invoices before paying them. You want to know which ones match your orders and which ones need a second look.

Here’s one way your assistant could build your invoice checker:

```text
Invoice Checker/
├── TASKER.md
├── Rules/
│   └── Invoice checks.md
├── Templates/
│   └── Monthly report.md
├── inputs/
│   └── April/
│       ├── Purchase orders.csv
│       └── Invoices/
└── outputs/
    └── April/
        ├── Monthly report.md
        └── Needs review.csv
```

Each part of the folder does a job.

- **`TASKER.md`** tells the assistant which files to read, what to do with them and where to save the results.
- **`Rules/`** holds your decisions. For example, flag a missing order number, a duplicate invoice from the same supplier or a total that differs from the purchase order.
- **`Templates/`** shows how you want the report laid out each month.
- **`inputs/`** is where you put the records for each month.
- **`outputs/`** is where you find the report and the list of invoices to review.

### What you do in April

Put the invoices and purchase order list in `inputs/April/`. Open the Invoice Checker folder with your AI assistant and say:

> Read TASKER.md and check April’s invoices. Keep the originals intact. Put anything you can’t read or match on the review list.

Open `outputs/April/Needs review.csv`. A row might look like this:

| Supplier | Invoice | What needs checking |
| --- | --- | --- |
| Westside Supply | 1048 | Invoice shows $540. Purchase order 317 shows $450. |

You can go straight to the two records and decide what to do. The assistant leaves payment decisions to you.

### What you do in May

Create `inputs/May/`, add the new files and ask the assistant to run the same check for May. It reads the rules and template from the folder and saves a separate May report. You can do this in a new chat.

### What happens when your rules change?

Suppose you now need a job number on every invoice. Open `Rules/Invoice checks.md` and add one line:

> If the job number is missing, put the invoice on the review list.

Try it with one invoice that has a job number and one that doesn’t. Check that the assistant flags the right one. You’ve just changed how your tool works by editing a text file.

**The folder is the tool. The files describe how it works. Your AI assistant runs it when you ask.** Dropping files into the folder alone doesn’t start anything.

## What else could you build this way?

### A weekly report writer

Put your team’s updates in a folder for the week. Keep a report template with three headings — completed work, problems and next steps. Add a rule that every completed item must point to an update that confirms it.

On Friday, ask the assistant to prepare the report. If someone wrote “We plan to ship Tuesday,” the assistant should leave that item out of completed work. Open the draft, check the references and send it when you’re ready.

### A quote comparison tool

Save three contractors’ quotes in one folder. In a checklist, write down what each quote should cover, such as materials, labour, delivery and cleanup. Ask the assistant to fill in a comparison table and list questions for each contractor.

If one quote leaves out cleanup, the table should say “Not stated.” You can see what to ask before you choose a contractor. For the next job, reuse the checklist and table with a fresh set of quotes.

These are examples of tools you can build. This repository includes a [weekly handoff template](examples/document-only/outputs/handoff.md) and a [working script that combines text files](examples/repeated-text/BRIEF.md).

## When should you add software?

Start by trying the folder on a small, familiar job. If it does everything you need and you’re comfortable running it that way, you’re done.

If something is missing, name the problem before choosing what to add.

| What you still need | What might solve it |
| --- | --- |
| Change a quantity and see a quote total update immediately | A spreadsheet with formulas |
| Combine hundreds of text files in exactly the same order every time | A small script |
| Let several people approve invoices with different access rights and a record of each decision | An application with individual accounts and approval history |

Keep the parts of the folder that still work. A script might handle one repetitive step while the rules, templates and reports stay where they are.

## Build your first folder tool

1. Download and extract Folder-First Builder. Open it with an AI assistant such as Codex that can read and write files.
2. Pick a task you know well. Give the assistant access to a few sample files, including one with a problem you already know about.
3. Choose a new folder for your tool, separate from Folder-First Builder. Paste this request and fill in the brackets.

> Read TASKER.md. I want to [describe the task]. I start with [input files] and need [result]. I do this [how often]. Build my tool in [new folder].
>
> Start with folders, plain-English instructions and templates. Show me where I’ll put my files, what I’ll ask the assistant to do and what I’ll open afterward. If you recommend extra software, explain which requirement needs it. Wait for my approval before building.

When the proposal looks right, say:

> Build the folder and try it on my samples. Preserve the originals. Show me what passed, what failed and what I need to check myself. Save the instructions so I can run it again in a new chat.

**Try it yourself in a fresh chat.** Open the new tool folder, give the assistant access and ask it to follow that folder’s `TASKER.md` on another sample. If you have to explain a rule again, put that rule in the folder.

## Pick up unfinished work

If you stop halfway through a build, the project folder also keeps a record of the work. `BRIEF.md` records what you asked for and how it was checked. `STATE.md` records what’s finished and what to do next.

Open the project folder and say:

> Read TASKER.md, BRIEF.md and STATE.md. Check the current files, preserve my edits and continue from the first unfinished step.

You can use the instructions and templates without Python. The [optional Python helper](scripts/README.md) can create a project folder and show which files changed after a checkpoint. It can’t restore old files, so keep a separate backup.

## Explore the repository

- [Start a project or resume an interrupted one](START_HERE.md)
- [See how to choose the simplest solution](guides/PROCESS.md)
- [Browse the examples](examples/README.md)
- [Read the instructions your assistant follows](TASKER.md)

[Release notes](RELEASE_NOTES.md) · [File inventory](FILE_HASHES.json) · [Credits](CREDITS.md) · [License](LICENSE)
