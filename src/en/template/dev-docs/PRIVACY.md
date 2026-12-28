# PRIVACY.md · Privacy and hard-to-change choices

This file holds: privacy baseline, hard-to-change choices, privacy scan, a look before handing things out, the guide for outside agents.

When to read: at kickoff; when deciding hard-to-change things; before handing anything out.

Personal information can't be taken back once it has been handed out; some names and accounts can't be changed once set, or make every user start over when changed. Both are asked about and explained before the first use, not explained after something goes wrong. Asking before deleting, overwriting, or sending out (`AGENTS.md` 6.1 item 4) covers acts that can't be undone; this file covers things that are hard to change once decided, and information that gets carried out.

## 1. Privacy baseline

- When filling in the project profile at kickoff, first ask the owner two questions; if the project will store other people's personal information, three:
  1. Which information must others not see (for example your real name, where you live)?
  2. May screen names, emails, account names, and the like appear: none at all, or fine as long as they don't contain, and don't give away, that information?
  3. Other people's personal information (for example the names and contact details of people who sign up): what is collected, how long it is kept, who can see it?
- Record the answers in the project profile (`dev-docs/MAINTENANCE.md` 1.1). If the owner profile (`owner/OWNER_PROFILE.md`) has been filled in, use it as the suggestion, and the owner only says whether to change it; if it is still the blank template, fill it in as kickoff step 2 says. At the same time, ask how the third kind of words will be checked (Section 3).
- Until these have been asked, don't make the kind of choices in Section 2; after that, check each such choice against the baseline.
- Personal information staying out of the repository and out of anything sent out is one of the rules that are always on (`AGENTS.md` 6.1 item 2); what counts and the exceptions follow this baseline.
- Besides personal information, these also stay out of the repository and out of anything sent out by default: who asked for something or chose it; the numbers of decisions, tasks, conversations, and reviews, and links to conversations; the names of the agent tools and the companies that make them; sign-off lines and links the tool adds by itself at the end of commit messages and pull request descriptions. Mention them when asking about the privacy baseline; whatever the owner says is fine goes into the "Privacy baseline" cell of the project profile.

## 2. Hard-to-change choices

- **What counts**: the project's public names and identifiers (for example the app's identifier, the package name, the domain, the repository name, public account names); which account signs, releases, and publishes to stores; how it is sent to others; names that go with these (for example what the places that store user data and keys are called); the form users' data is stored in; which license; using other people's code, assets, or data (what their license requires: read the original license text; don't rely on the agent saying "it's fine to use"); going public for the first time. Commit authorship and how the repositories are set up (one or two, whether they will be public) count too, and are decided at kickoff (`dev-docs/MAINTENANCE.md` Section 9). When unsure whether something counts, treat it as counting.
- **Explain five things**: before the first use, explain in simple words:
  1. what it is, and where it will be seen later;
  2. whether it can be changed, and what changing it anyway would cost (for example every user filling things in again);
  3. what it carries out and who can see it, and whether it passes the privacy baseline;
  4. which account it goes with, and what happens if the account changes;
  5. which options there are, which can be decided later, and which one is suggested.

  When an account has to be chosen, first check against the privacy baseline, then explain separately what each kind of account will show where.
- **Information doesn't only leave through files**: a name may be in an identifier, in a signature, or travel with what an account was registered with; a different email or an alias doesn't necessarily hide it. When explaining, keep what was checked apart from what is guessed; check the guesses; for what can't be checked, say it needs a real test, and don't present it as fact.
- **Write it down**: once the owner has chosen, record it as a decision (`dev-docs/DECISIONS.md`): what was chosen, why, which account it goes with, what changing it would cost. Then record it in the table of hard-to-change names and accounts (`dev-docs/MAINTENANCE.md` Section 11).
- **Before handing anything out for the first time**, look through that whole table again. It is the last time changes are cheap: until then only the owner has to start over.
- **Already decided but never explained**: once found, explain it once now and record it as a decision; whether to change it is the owner's call.

## 3. Privacy scan

> Fill-in note: decide this at kickoff together with the privacy baseline; if the third kind isn't decided yet, mark it "provisional".

- How this project scans: `<how to scan>`
- **What to scan**: everything that will be sent out, every file in it, not just the main ones: installers, exported files, pushed content, command output to be pasted out. Before a repository goes from private to public (even for a while), check everything others will be able to see, not just the latest files: every commit (those from before a force push and those on deleted branches may still be kept by the code hosting site), commit messages, author and committer names and emails, release notes and attachments, the source archives made automatically from tags, issues, pull requests, discussions, the repository description, homepage, and topics. What is found in old commits can't be removed by changing files; the owner chooses what to do.
- **What word lists can't catch**: the owner's exact words and what was said in conversations can't be caught by a word list, which is why rules, notes, and `owner/` stay out of the repository in the first place (`AGENTS.md` 6.2); before pushing, look at the list of files to be pushed, and stop if any of them is in it (except the one in Section 5).
- **What to look for, in three kinds**:
  1. Things on the computer that carry names: the login account name and the full name registered on the account; the computer's name (in every form it is written); the name and email used for commits; the name and ID on the signing certificate or developer account (where there is signing); paths containing the user name; names of disks or partitions.
  2. Labels attached to files: where a file came from, when it was used, and the like, as recorded by the system or by the program that downloaded it; the author, location, and device recorded in pictures and documents.
  3. Words only the owner knows: other spellings of the real name, other emails, phone numbers, ID numbers, and the like.
- **Other things that must not appear**: the other things the privacy baseline says must not appear (the item in Section 1 that starts "Besides personal information", and anything else the owner names) are checked the same way.
- **The agent doesn't know the third kind, and shouldn't**. At kickoff, ask the owner how they want to check it; it can be marked "provisional" at first, and must be decided at the latest before the first handout. Two ways: the owner keeps a word list on their own computer, outside the repository and outside shared places; the agent only runs the check and doesn't open the list, and the check only reports "the word on line N is in which file"; or ask someone else to do one dedicated check.
- **Think of other forms of every word**: full and short names; with spaces and with hyphens; upper and lower case; the same word stored in a different encoding.
- **Fetch the words fresh each time**: the first kind of words are fetched from the computer at check time and written into no file. Fetch them on each of the owner's computers: for a computer the agent isn't on, write commands for the owner to run on it (written for its system); the commands fetch the words themselves and only report counts. Reports say only which kind, how many, in which file, without printing the words; the words used for checking don't end up in notes, memory, or the conversation. Words that are too short aren't searched for; say so in the report.
- **Build it into the step that produces things**: packaging and export scripts do the check themselves, and stop without producing anything when something is found; they also stop when the check could not be done (for example, the words to look for were not given, or the check itself failed), and produce things without it only when the owner has said, that time, that no check is needed this time, asking again the next time; don't rely on remembering it afterward. The report copies, as it is, the closing line the script prints. Before using a check for the first time, try it once on something that is sure to be caught.
- **Report**: say which method was used and how many per kind; say "clean" only when every count is 0.
- **Write what can be tested as tests**: privacy rules that can be checked automatically (for example no paths with user names, the author field holding only the project name) are written as tests, so every test run checks them. Tests catch only part; what they don't catch is just as forbidden.

## 4. A real look before handing things out

- Each time before handing something to anyone other than the owner, open what will be handed out and check it against the privacy baseline. The privacy scan checks what is written in files and what is attached to them; this step looks at what is outside the files: whom the signature names, the name shown on the release page, the authorship in the commit history. Don't rely on reasoning.
- Before the first handout, also look through the whole table of hard-to-change things again, as in Section 2.

## 5. The guide for outside agents

- If the repository is public or will be, an `AGENTS.md` can go at the top of `<source folder>`, for people who only have the repository and change the code with an agent; some tools read this file name on their own. It isn't required: before the project is published (the first public release, or making the repository public), ask the owner whether to add it, and create it only if the owner says so. Write it in the language of the repository's documentation.
- Write these: what the project is; how to build and how to test; the few hard rules people from outside follow when changing the code (for example, keys and personal information stay out of the repository, the tests pass); how to submit changes.
- Don't write: the internal process, the owner, tasks and handoffs, personal information, internal paths and file names.
- The first sentence says: if there is also the project's own `AGENTS.md` (for example one level up), follow that one. Some tools read the one closest to the file being changed, so the project's own agent reads this file too.
- Also say: when someone uses an agent to rewrite this repository into their own project, the agent, after reading this file, first tells the person using it "I have finished reading these rules"; these are the original project's rules, and an agent would keep following them, so it asks that person to delete this file themselves, or to let the agent delete it. Those who submit changes back to the original project don't delete it, since the deletion would go back with their changes.
- It is the exception to the sentence at the start of `AGENTS.md` ("Rules are written only in …") and to 6.2, and the only one. The main copy is the internal rules and documents: when something people from outside also follow or need to know changes there, change this file in the same change; check it against them before every release (Phase 3).
